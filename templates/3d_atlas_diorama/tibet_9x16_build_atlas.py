import os, json, math, time, urllib.request
from concurrent.futures import ThreadPoolExecutor
import numpy as np
from PIL import Image, ImageDraw, ImageFilter

PROJ = r"e:\SKILL\projects\tibet_nofly_9x16"
DEM_DIR = os.path.join(PROJ, "dem_tiles_z5")
SAT_DIR = os.path.join(PROJ, "sat_tiles_z5")
os.makedirs(DEM_DIR, exist_ok=True)
os.makedirs(SAT_DIR, exist_ok=True)

# Zoom 5 covers lon 60E..135E (x=21..27), lat 5N..56N (y=9..15) -> 7x7 = 49 tiles (~1792x1792 raw, super fast & crisp!)
Z = 5
XS = list(range(21, 28))  # 7 tiles (lon 56.25E .. 135E)
YS = list(range(9, 16))   # 7 tiles (lat 55.77N .. 0N)

def is_valid_img(path):
    if not (os.path.exists(path) and os.path.getsize(path) > 400):
        return False
    try:
        with Image.open(path) as im:
            im.load()
        return True
    except Exception:
        return False

def fetch_pair(xy):
    x, y = xy
    p_dem = os.path.join(DEM_DIR, f"{Z}_{x}_{y}.png")
    p_sat = os.path.join(SAT_DIR, f"{Z}_{x}_{y}.jpg")
    ok_d = is_valid_img(p_dem)
    ok_s = is_valid_img(p_sat)
    if not ok_d:
        url = f"https://s3.amazonaws.com/elevation-tiles-prod/terrarium/{Z}/{x}/{y}.png"
        for a in range(4):
            try:
                req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
                with urllib.request.urlopen(req, timeout=18) as r:
                    data = r.read()
                if len(data) > 400:
                    tmp = p_dem + ".tmp"
                    with open(tmp, "wb") as f:
                        f.write(data)
                    if is_valid_img(tmp):
                        os.replace(tmp, p_dem)
                        ok_d = True
                        break
            except Exception:
                time.sleep(0.4 * (a + 1))
    if not ok_s:
        url = f"https://server.arcgisonline.com/ArcGIS/rest/services/World_Imagery/MapServer/tile/{Z}/{y}/{x}"
        for a in range(4):
            try:
                req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
                with urllib.request.urlopen(req, timeout=18) as r:
                    data = r.read()
                if len(data) > 400:
                    tmp = p_sat + ".tmp"
                    with open(tmp, "wb") as f:
                        f.write(data)
                    if is_valid_img(tmp):
                        os.replace(tmp, p_sat)
                        ok_s = True
                        break
            except Exception:
                time.sleep(0.4 * (a + 1))
    return ok_d and ok_s

pairs = [(x, y) for y in YS for x in XS]
print(f"Fetching {len(pairs)} AWS DEM + Esri Satellite z={Z} tiles for Asia / Himalayas / Tibet...")
t0 = time.time()
with ThreadPoolExecutor(max_workers=8) as ex:
    oks = list(ex.map(fetch_pair, pairs))
print(f"Fetched {sum(oks)}/{len(pairs)} tile pairs in {time.time()-t0:.2f}s")
assert all(oks), f"Missing {len(pairs)-sum(oks)} tile pairs"

W_FULL = len(XS) * 256
H_FULL = len(YS) * 256
elev_full = np.zeros((H_FULL, W_FULL), dtype=np.float32)
sat_full = np.zeros((H_FULL, W_FULL, 3), dtype=np.float32)

for iy, y in enumerate(YS):
    for ix, x in enumerate(XS):
        d = np.asarray(Image.open(os.path.join(DEM_DIR, f"{Z}_{x}_{y}.png")).convert("RGB"), dtype=np.float32)
        elev_full[iy*256:(iy+1)*256, ix*256:(ix+1)*256] = (d[:, :, 0]*256.0 + d[:, :, 1] + d[:, :, 2]/256.0) - 32768.0
        s = np.asarray(Image.open(os.path.join(SAT_DIR, f"{Z}_{x}_{y}.jpg")).convert("RGB"), dtype=np.float32)
        sat_full[iy*256:(iy+1)*256, ix*256:(ix+1)*256, :] = s

def lonlat_to_tilepx(lon, lat):
    n = 2 ** Z
    fx = (lon + 180.0) / 360.0 * n
    lat_r = math.radians(lat)
    fy = (1.0 - math.log(math.tan(lat_r) + 1.0 / math.cos(lat_r)) / math.pi) / 2.0 * n
    return (fx - XS[0]) * 256.0, (fy - YS[0]) * 256.0

# Generous square-ish Asia canvas (2048x2048) covering lon 64E..126E, lat 7N..54N
# Square 1:1 world canvas gives HUGE freedom for 9:16 vertical camera pans/tilts with ZERO edge seams!
LON_MIN, LON_MAX = 64.0, 126.0
LAT_MAX, LAT_MIN = 53.5, 8.5
x0, y0 = lonlat_to_tilepx(LON_MIN, LAT_MAX)
x1, y1 = lonlat_to_tilepx(LON_MAX, LAT_MIN)
OUT_W, OUT_H = 1792, 1792

cw, ch = x1 - x0, y1 - y0
if cw < ch:
    cx = (x0 + x1) * 0.5
    x0, x1 = cx - ch * 0.5, cx + ch * 0.5
else:
    cy = (y0 + y1) * 0.5
    y0, y1 = cy - cw * 0.5, cy + cw * 0.5
x0 = max(0.0, x0); x1 = min(W_FULL - 1.001, x1)
y0 = max(0.0, y0); y1 = min(H_FULL - 1.001, y1)

def resample_2d(arr):
    gx = np.clip(np.linspace(x0, x1, OUT_W, dtype=np.float32), 0, W_FULL - 1.001)
    gy = np.clip(np.linspace(y0, y1, OUT_H, dtype=np.float32), 0, H_FULL - 1.001)
    ix0 = np.floor(gx).astype(np.int32)
    iy0 = np.floor(gy).astype(np.int32)
    fx = (gx - ix0)[None, :]
    fy = (gy - iy0)[:, None]
    return (
        arr[iy0[:, None], ix0[None, :]] * (1 - fx) * (1 - fy) +
        arr[iy0[:, None], ix0[None, :] + 1] * fx * (1 - fy) +
        arr[iy0[:, None] + 1, ix0[None, :]] * (1 - fx) * fy +
        arr[iy0[:, None] + 1, ix0[None, :] + 1] * fx * fy
    )

elev = resample_2d(elev_full)
sat = np.stack([resample_2d(sat_full[:, :, c]) for c in range(3)], axis=-1)

# Load countries_50m.json (already downloaded in map_sample_1997_nj_la!)
world_topo_path = r"e:\SKILL\projects\map_sample_1997_nj_la\countries_50m.json"
with open(world_topo_path, "r", encoding="utf-8") as f:
    w_topo = json.load(f)

def decode_topo_arc(topo, arc_idx):
    rev = arc_idx < 0
    idx = ~arc_idx if rev else arc_idx
    raw = topo["arcs"][idx]
    sc = topo["transform"]["scale"]
    tr = topo["transform"]["translate"]
    pts = []
    ax = ay = 0
    for dx, dy in raw:
        ax += dx; ay += dy
        pts.append((ax * sc[0] + tr[0], ay * sc[1] + tr[1]))
    if rev:
        pts.reverse()
    return pts

def lonlat_to_outpx(lon, lat):
    px, py = lonlat_to_tilepx(lon, lat)
    return (px - x0) / (x1 - x0) * (OUT_W - 1), (py - y0) / (y1 - y0) * (OUT_H - 1)

def lonlat_to_uv(lon, lat):
    ox, oy = lonlat_to_outpx(lon, lat)
    return ox / (OUT_W - 1), 1.0 - oy / (OUT_H - 1)

mask_land = Image.new("L", (OUT_W, OUT_H), 0)
draw_land = ImageDraw.Draw(mask_land)
for geom in w_topo["objects"]["countries"]["geometries"]:
    polys = [geom["arcs"]] if geom["type"] == "Polygon" else (geom["arcs"] if geom["type"] == "MultiPolygon" else [])
    for poly in polys:
        for r_i, ring in enumerate(poly):
            pts = []
            for a in ring:
                pts.extend(decode_topo_arc(w_topo, a))
            pxs = [lonlat_to_outpx(lon, lat) for lon, lat in pts]
            if len(pxs) >= 3:
                draw_land.polygon(pxs, fill=255 if r_i == 0 else 0)

land_mask = np.asarray(mask_land, dtype=np.float32) / 255.0
land_soft = np.asarray(mask_land.filter(ImageFilter.GaussianBlur(1.4)), dtype=np.float32) / 255.0

# Shallow turquoise coastal shelf
b12 = np.asarray(mask_land.filter(ImageFilter.GaussianBlur(14)), dtype=np.float32) / 255.0
b36 = np.asarray(mask_land.filter(ImageFilter.GaussianBlur(38)), dtype=np.float32) / 255.0
coastal_shelf = np.clip((b12 * 0.72 + b36 * 0.42) * (1.0 - land_mask), 0.0, 1.0)

# Real Continuous 3D Himalayan Displacement (LINEAR in real meters above sea level so the 10,000 FT = 3,048m glass ceiling is 100% PHYSICALLY ACCURATE!)
# Wait: using 0.04 base + 0.96 * (elev / 8200m) means:
# - Sea level = 0.04
# - 10,000 FT (3,048m) = 0.04 + 0.96 * (3048/8200) = 0.397
# - Tibetan Plateau avg (15,000 FT = 4,572m) = 0.575 (CLEARLY piercing ABOVE 0.397!)
# - Mount Everest / Himalayan peaks (7,500–8,200m) = 0.92..1.00 (TOWERING far above the 10,000 FT glass plane!)
MAX_M = 7600.0
elev_clamped = np.clip(elev, 0.0, MAX_M)
disp_raw = land_soft * (0.04 + 0.96 * (elev_clamped / MAX_M))
# Gentle 2.2px Gaussian smoothing on displacement ONLY so close-up 3D Himalayan peaks look sculpted & alpine (ZERO sawtooth spikes!) while normal map keeps 100% razor canyon micro-detail!
disp = np.asarray(Image.fromarray(np.clip(disp_raw * 255.0, 0, 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(2.2)), dtype=np.float32) / 255.0
Image.fromarray(np.clip(disp * 255.0, 0, 255).astype(np.uint8)).save(os.path.join(PROJ, "asia_disp.png"))

# True High-Elevation Tibetan Plateau Mask (elev > 3,400m inside Tibet region lon 74..104, lat 26..40)
yy_px, xx_px = np.mgrid[0:OUT_H, 0:OUT_W].astype(np.float32)
# Compute lon/lat bounding mask for Tibetan Plateau region
tx0, ty0 = lonlat_to_outpx(74.5, 40.2)
tx1, ty1 = lonlat_to_outpx(104.5, 26.5)
in_tibet_box = (xx_px >= tx0) & (xx_px <= tx1) & (yy_px >= ty0) & (yy_px <= ty1)
# Smooth high-altitude plateau mask (> 3,500m)
raw_plat = ((elev > 3450.0) & in_tibet_box).astype(np.uint8) * 255
plat_img = Image.fromarray(raw_plat).filter(ImageFilter.GaussianBlur(10))
plat_bin = (np.asarray(plat_img, dtype=np.float32) > 105.0).astype(np.float32)
plat_soft = np.asarray(Image.fromarray((plat_bin * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(8)), dtype=np.float32) / 255.0
# Save Tibetan plateau glow mask for Three.js shader / emissive pulsing!
Image.fromarray(np.clip(plat_soft * 255.0, 0, 255).astype(np.uint8)).save(os.path.join(PROJ, "tibet_zone_mask.png"))

# Crisp Sculptural Normal Map (dramatic Himalayan ridges + subtle organic wind ripples on ocean!)
rng = np.random.default_rng(2026)
micro_n = rng.normal(0.0, 0.0038, (OUT_H, OUT_W)).astype(np.float32) * land_mask
h_norm = land_soft * (0.04 + 1.55 * np.power(elev_clamped / MAX_M, 0.85)) + micro_n
gy_g, gx_g = np.gradient(h_norm)
nx = -gx_g * 36.0
ny = gy_g * 36.0
nz = np.ones_like(nx)
inv_l = 1.0 / np.sqrt(nx*nx + ny*ny + nz*nz + 1e-8)
nx *= inv_l; ny *= inv_l; nz *= inv_l

# Organic multi-scale ocean ripples (ZERO repeating stripes!)
nf = np.asarray(Image.fromarray(rng.integers(0, 255, (OUT_H//2, OUT_W//2), dtype=np.uint8)).filter(ImageFilter.GaussianBlur(1.2)).resize((OUT_W, OUT_H), Image.Resampling.BILINEAR), dtype=np.float32) / 255.0
nm = np.asarray(Image.fromarray(rng.integers(0, 255, (OUT_H//6, OUT_W//6), dtype=np.uint8)).filter(ImageFilter.GaussianBlur(2.2)).resize((OUT_W, OUT_H), Image.Resampling.BILINEAR), dtype=np.float32) / 255.0
oh = (nf * 0.55 + nm * 0.45) * (1.0 - land_soft)
wy, wx = np.gradient(oh)
nx_f = nx * land_soft - wx * 1.4 * (1.0 - land_soft)
ny_f = ny * land_soft + wy * 1.4 * (1.0 - land_soft)
nz_f = np.sqrt(np.clip(1.0 - nx_f*nx_f - ny_f*ny_f, 0.01, 1.0))
Image.fromarray(np.clip(np.stack([nx_f*0.5+0.5, ny_f*0.5+0.5, nz_f*0.5+0.5], axis=-1) * 255.0, 0, 255).astype(np.uint8)).save(os.path.join(PROJ, "asia_normal.png"))

# Multi-Directional Studio AO + Golden-Hour Raking Hillshade
disp_im = Image.fromarray(np.clip(disp * 255.0, 0, 255).astype(np.uint8))
b_sm = np.asarray(disp_im.filter(ImageFilter.GaussianBlur(4)), dtype=np.float32) / 255.0
b_md = np.asarray(disp_im.filter(ImageFilter.GaussianBlur(16)), dtype=np.float32) / 255.0
cavity = np.clip(0.76 + (disp - b_sm) * 3.1 + (disp - b_md) * 1.9, 0.34, 1.24)
lx, ly, lz = -0.60, 0.56, 0.57
ln = math.sqrt(lx*lx + ly*ly + lz*lz)
hill = np.clip(nx*(lx/ln) + ny*(ly/ln) + nz*(lz/ln), 0.0, 1.0)
land_shade = (0.48 + 0.74 * np.power(hill, 1.12)) * cavity

# Grade Esri Satellite into Atlas Documentary Cinema Palette (lush India/SE Asia emerald, golden Taklamakan desert, snow-capped Himalayas!)
sat_f = sat / 255.0
luma = sat_f[:, :, 0]*0.299 + sat_f[:, :, 1]*0.587 + sat_f[:, :, 2]*0.114
sat_v = np.clip(luma[:, :, None] + (sat_f - luma[:, :, None]) * 1.50, 0.0, 1.0)
sat_g = np.empty_like(sat_v)
sat_g[:, :, 0] = np.power(sat_v[:, :, 0], 1.20) * 0.90
sat_g[:, :, 1] = np.power(sat_v[:, :, 1], 1.12) * 0.99
sat_g[:, :, 2] = np.power(sat_v[:, :, 2], 1.32) * 0.78

land_col = sat_g * land_shade[:, :, None]

# Crisp alpine snow glint on genuine Himalayan peaks (> 4,800m!) so Everest & Tibet look breathtaking!
snow = np.clip((elev - 4800.0) / 1400.0, 0.0, 1.0) * land_mask * (0.5 + 0.5 * hill)
snow_col = np.array([0.84, 0.89, 0.95], dtype=np.float32)[None, None, :]
land_col = land_col * (1.0 - snow[:, :, None] * 0.65) + snow_col * (snow[:, :, None] * 0.65)

# Deep Royal-Sapphire Ocean + Turquoise Coastal Shelves
bathy = np.clip(-elev, 0.0, 4800.0) / 4800.0
deep_ocean = np.stack([
    0.014 + (1.0 - bathy) * 0.016,
    0.058 + (1.0 - bathy) * 0.054,
    0.150 + (1.0 - bathy) * 0.098,
], axis=-1)
shallow_t = np.array([0.045, 0.29, 0.40], dtype=np.float32)[None, None, :]
ocean_col = deep_ocean * (1.0 - coastal_shelf[:, :, None] * 0.54) + shallow_t * (coastal_shelf[:, :, None] * 0.54)

albedo = ocean_col * (1.0 - land_soft[:, :, None]) + land_col * land_soft[:, :, None]

# Seamless outer edge feathering into deep cinema midnight (ZERO visible plane border!)
ux = np.linspace(0.0, 1.0, OUT_W, dtype=np.float32)[None, :]
vy = np.linspace(0.0, 1.0, OUT_H, dtype=np.float32)[:, None]
edge_all = np.power(
    np.clip(np.minimum(ux / 0.07, (1.0 - ux) / 0.07), 0.0, 1.0) *
    np.clip(np.minimum(vy / 0.07, (1.0 - vy) / 0.07), 0.0, 1.0),
    0.85
)[:, :, None]
bg_col = np.array([0.008, 0.016, 0.032], dtype=np.float32)[None, None, :]
albedo = bg_col * (1.0 - edge_all) + albedo * edge_all

Image.fromarray(np.clip(albedo * 255.0, 0, 255).astype(np.uint8)).save(os.path.join(PROJ, "asia_albedo.png"))
rough = 0.35 * (1.0 - land_soft) + (0.88 - 0.12 * (elev_clamped / MAX_M)) * land_soft
Image.fromarray(np.clip(rough * 255.0, 0, 255).astype(np.uint8)).save(os.path.join(PROJ, "asia_roughness.png"))

# Export Crisp 3D Vector Borders (Asian countries + Accurate Tibetan Plateau No-Fly Perimeter!)
def sample_disp_uv(u, v):
    px = int(np.clip(round(u * (OUT_W - 1)), 0, OUT_W - 1))
    py = int(np.clip(round((1.0 - v) * (OUT_H - 1)), 0, OUT_H - 1))
    return float(disp[py, px])

all_country_arcs = set()
for geom in w_topo["objects"]["countries"]["geometries"]:
    polys = [geom["arcs"]] if geom["type"] == "Polygon" else (geom["arcs"] if geom["type"] == "MultiPolygon" else [])
    for poly in polys:
        for ring in poly:
            for a in ring:
                all_country_arcs.add(~a if a < 0 else a)

country_lines = []
for arc_idx in all_country_arcs:
    pts = decode_topo_arc(w_topo, arc_idx)
    line = []
    for i in range(0, len(pts), 2):
        lon, lat = pts[i]
        u, v = lonlat_to_uv(lon, lat)
        if 0.01 <= u <= 0.99 and 0.01 <= v <= 0.99:
            line.append([round(u, 5), round(v, 5), round(sample_disp_uv(u, v), 4)])
    if len(line) >= 2:
        country_lines.append(line)

# Real Geographically-Accurate Tibetan Plateau Perimeter (smooth curated ring following Kunlun, Qilian, Hengduan & Himalayan ranges!)
tibet_geo = [
    (75.5, 36.2), (77.5, 37.2), (80.2, 36.8), (83.5, 37.4), (87.5, 38.2),
    (91.5, 38.6), (95.5, 38.4), (99.2, 37.8), (102.2, 36.2), (103.4, 33.8),
    (102.8, 31.0), (101.2, 28.8), (98.8, 27.6), (95.5, 28.4), (92.2, 27.6),
    (88.8, 27.4), (85.5, 28.1), (82.2, 29.4), (79.2, 30.8), (76.8, 32.8),
    (75.2, 34.6), (75.5, 36.2),
]
tibet_ring = []
for lon, lat in tibet_geo:
    u, v = lonlat_to_uv(lon, lat)
    tibet_ring.append([round(u, 5), round(v, 5), round(sample_disp_uv(u, v), 4)])

with open(os.path.join(PROJ, "asia_vectors.json"), "w", encoding="utf-8") as f:
    json.dump({"country_borders": country_lines, "tibet_ring": tibet_ring}, f)

# Exact coordinates for every key city & landmark in our 30s script!
def pt_info(lon, lat):
    u, v = lonlat_to_uv(lon, lat)
    return {"lon": lon, "lat": lat, "uv": [round(u, 5), round(v, 5)], "disp": round(sample_disp_uv(u, v), 4)}

meta = {
    "out_w": OUT_W, "out_h": OUT_H,
    "max_m": MAX_M,
    "ceiling_10k_disp": round(0.04 + 0.96 * (3048.0 / MAX_M), 4),
    "plateau_15k_disp": round(0.04 + 0.96 * (4572.0 / MAX_M), 4),
    "cities": {
        "delhi":     pt_info(77.2090, 28.6139),
        "beijing":   pt_info(116.4074, 39.9042),
        "everest":   pt_info(86.9250, 27.9881),
        "lhasa":     pt_info(91.1721, 29.6525),
        "tibet_ctr": pt_info(88.5000, 33.2000),
        "mumbai":    pt_info(72.8777, 19.0760),
        "bangkok":   pt_info(100.5018, 13.7563),
        "shanghai":  pt_info(121.4737, 31.2304),
        "almaty":    pt_info(76.8512, 43.2220),
        "urumqi":    pt_info(87.6168, 43.8256),
        "chengdu":   pt_info(104.0668, 30.5728),
        "kunming":   pt_info(102.8329, 24.8801),
        "kolkata":   pt_info(88.3639, 22.5726),
        "hongkong":  pt_info(114.1694, 22.3193),
        "tashkent":  pt_info(69.2401, 41.2995),
        "karachi":   pt_info(67.0011, 24.8607),
    }
}
with open(os.path.join(PROJ, "asia_meta.json"), "w", encoding="utf-8") as f:
    json.dump(meta, f, indent=2)

# Compact preview JPG
Image.fromarray(np.clip(albedo * 255.0, 0, 255).astype(np.uint8)).resize((960, 960), Image.Resampling.LANCZOS).save(
    os.path.join(PROJ, "preview_asia_albedo.jpg"), quality=82
)
print("SUCCESS! Built Asia/Himalayas/Tibet V3 Atlas maps!")
print("Ceiling 10k ft disp:", meta["ceiling_10k_disp"], "| Plateau 15k ft disp:", meta["plateau_15k_disp"], "| Everest disp:", meta["cities"]["everest"]["disp"])
