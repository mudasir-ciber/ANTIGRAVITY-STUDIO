import os, json, math, time, urllib.request
from concurrent.futures import ThreadPoolExecutor
import numpy as np
from PIL import Image, ImageDraw, ImageFilter

BASE_DIR = r"e:\SKILL\projects\map_sample_1997_nj_la"
DEM_DIR = os.path.join(BASE_DIR, "dem_tiles_z6")
SAT_DIR = os.path.join(BASE_DIR, "sat_tiles_z6")
os.makedirs(SAT_DIR, exist_ok=True)

Z = 6
XS = list(range(9, 21))   # 12 tiles
YS = list(range(21, 28))  # 7 tiles

def is_valid_img(path):
    if not (os.path.exists(path) and os.path.getsize(path) > 400):
        return False
    try:
        with Image.open(path) as im:
            im.load()
        return True
    except Exception:
        return False

def fetch_sat_tile(xy):
    x, y = xy
    out = os.path.join(SAT_DIR, f"{Z}_{x}_{y}.jpg")
    if is_valid_img(out):
        return True
    # Esri World Imagery uses /{z}/{y}/{x}
    url = f"https://server.arcgisonline.com/ArcGIS/rest/services/World_Imagery/MapServer/tile/{Z}/{y}/{x}"
    for attempt in range(4):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
            with urllib.request.urlopen(req, timeout=15) as resp:
                data = resp.read()
                if len(data) > 400:
                    tmp = out + ".tmp"
                    with open(tmp, "wb") as f:
                        f.write(data)
                    if is_valid_img(tmp):
                        os.replace(tmp, out)
                        return True
        except Exception:
            time.sleep(0.35 * (attempt + 1))
    return False

print(f"Fetching {len(XS)*len(YS)} Esri World Imagery z={Z} satellite tiles...")
t0 = time.time()
pairs = [(x, y) for y in YS for x in XS]
with ThreadPoolExecutor(max_workers=10) as ex:
    oks = list(ex.map(fetch_sat_tile, pairs))
print(f"Fetched {sum(oks)}/{len(pairs)} satellite tiles in {time.time()-t0:.2f}s")
assert all(oks), f"Missing {len(pairs)-sum(oks)} satellite tiles"

# Also download clean world countries 50m TopoJSON (for Canada/Mexico/US coastline vector splines)
world_topo_path = os.path.join(BASE_DIR, "countries_50m.json")
if not os.path.exists(world_topo_path):
    url = "https://cdn.jsdelivr.net/npm/world-atlas@2/countries-50m.json"
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    with urllib.request.urlopen(req, timeout=20) as resp:
        with open(world_topo_path, "wb") as f:
            f.write(resp.read())
    print("Downloaded countries-50m.json")

W_FULL = len(XS) * 256
H_FULL = len(YS) * 256
elev_full = np.zeros((H_FULL, W_FULL), dtype=np.float32)
sat_full = np.zeros((H_FULL, W_FULL, 3), dtype=np.float32)

for iy, y in enumerate(YS):
    for ix, x in enumerate(XS):
        p_dem = os.path.join(DEM_DIR, f"{Z}_{x}_{y}.png")
        d_img = np.asarray(Image.open(p_dem).convert("RGB"), dtype=np.float32)
        h_m = (d_img[:, :, 0] * 256.0 + d_img[:, :, 1] + d_img[:, :, 2] / 256.0) - 32768.0
        elev_full[iy*256:(iy+1)*256, ix*256:(ix+1)*256] = h_m

        p_sat = os.path.join(SAT_DIR, f"{Z}_{x}_{y}.jpg")
        s_img = np.asarray(Image.open(p_sat).convert("RGB"), dtype=np.float32)
        sat_full[iy*256:(iy+1)*256, ix*256:(ix+1)*256, :] = s_img

def lonlat_to_tilepx(lon, lat):
    n = 2 ** Z
    fx = (lon + 180.0) / 360.0 * n
    lat_r = math.radians(lat)
    fy = (1.0 - math.log(math.tan(lat_r) + 1.0 / math.cos(lat_r)) / math.pi) / 2.0 * n
    return (fx - XS[0]) * 256.0, (fy - YS[0]) * 256.0

# Expanded continental framing so Canada, Mexico, Atlantic & Pacific fill 100% of frame edge-to-edge!
LON_MIN, LON_MAX = -132.0, -61.0
LAT_MAX, LAT_MIN = 53.0, 20.5
x0, y0 = lonlat_to_tilepx(LON_MIN, LAT_MAX)
x1, y1 = lonlat_to_tilepx(LON_MAX, LAT_MIN)

OUT_W, OUT_H = 2048, 1152
cw, ch = x1 - x0, y1 - y0
target_ar = OUT_W / OUT_H
if cw / ch < target_ar:
    new_cw = ch * target_ar
    cx = (x0 + x1) * 0.5
    x0, x1 = cx - new_cw * 0.5, cx + new_cw * 0.5
else:
    new_ch = cw / target_ar
    cy = (y0 + y1) * 0.5
    y0, y1 = cy - new_ch * 0.5, cy + new_ch * 0.5

# Clamp to tile bounds safely
x0 = max(0.0, x0); x1 = min(W_FULL - 1.001, x1)
y0 = max(0.0, y0); y1 = min(H_FULL - 1.001, y1)

def resample_2d(arr2d):
    gx = np.clip(np.linspace(x0, x1, OUT_W, dtype=np.float32), 0, W_FULL - 1.001)
    gy = np.clip(np.linspace(y0, y1, OUT_H, dtype=np.float32), 0, H_FULL - 1.001)
    ix0 = np.floor(gx).astype(np.int32)
    iy0 = np.floor(gy).astype(np.int32)
    fx = (gx - ix0)[None, :]
    fy = (gy - iy0)[:, None]
    return (
        arr2d[iy0[:, None], ix0[None, :]] * (1 - fx) * (1 - fy) +
        arr2d[iy0[:, None], ix0[None, :] + 1] * fx * (1 - fy) +
        arr2d[iy0[:, None] + 1, ix0[None, :]] * (1 - fx) * fy +
        arr2d[iy0[:, None] + 1, ix0[None, :] + 1] * fx * fy
    )

elev = resample_2d(elev_full)
sat = np.stack([resample_2d(sat_full[:, :, c]) for c in range(3)], axis=-1)

# Decode US states + World countries for clean masks AND 3D Vector Border Polyline export!
with open(os.path.join(BASE_DIR, "us_states_topo.json"), "r", encoding="utf-8") as f:
    us_topo = json.load(f)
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

EXCLUDE_US = {"02", "15", "60", "66", "69", "72", "78"}
mask_usa = Image.new("L", (OUT_W, OUT_H), 0)
mask_all_land = Image.new("L", (OUT_W, OUT_H), 0)
mask_nj = Image.new("L", (OUT_W, OUT_H), 0)
mask_ca = Image.new("L", (OUT_W, OUT_H), 0)
draw_usa = ImageDraw.Draw(mask_usa)
draw_land = ImageDraw.Draw(mask_all_land)
draw_nj = ImageDraw.Draw(mask_nj)
draw_ca = ImageDraw.Draw(mask_ca)

def raster_geom(topo, geom, dfill):
    polys = [geom["arcs"]] if geom["type"] == "Polygon" else (geom["arcs"] if geom["type"] == "MultiPolygon" else [])
    for poly in polys:
        for r_i, ring in enumerate(poly):
            pts = []
            for a in ring:
                pts.extend(decode_topo_arc(topo, a))
            pxs = [lonlat_to_outpx(lon, lat) for lon, lat in pts]
            if len(pxs) >= 3:
                dfill.polygon(pxs, fill=255 if r_i == 0 else 0)

# Rasterize ALL North America land (USA + Canada + Mexico + Caribbean) so ocean vs land is razor-accurate!
for geom in w_topo["objects"]["countries"]["geometries"]:
    raster_geom(w_topo, geom, draw_land)

# Rasterize continental USA + NJ + CA
for geom in us_topo["objects"]["states"]["geometries"]:
    sid = str(geom.get("id", "")).zfill(2)
    if sid in EXCLUDE_US:
        continue
    raster_geom(us_topo, geom, draw_usa)
    raster_geom(us_topo, geom, draw_land)
    if sid == "34":
        raster_geom(us_topo, geom, draw_nj)
    elif sid == "06":
        raster_geom(us_topo, geom, draw_ca)

land_mask = np.asarray(mask_all_land, dtype=np.float32) / 255.0
land_soft = np.asarray(mask_all_land.filter(ImageFilter.GaussianBlur(1.2)), dtype=np.float32) / 255.0
usa_mask = np.asarray(mask_usa, dtype=np.float32) / 255.0
usa_soft = np.asarray(mask_usa.filter(ImageFilter.GaussianBlur(2.0)), dtype=np.float32) / 255.0
nj_mask = np.asarray(mask_nj.filter(ImageFilter.GaussianBlur(1.0)), dtype=np.float32) / 255.0
ca_mask = np.asarray(mask_ca.filter(ImageFilter.GaussianBlur(1.0)), dtype=np.float32) / 255.0

# Shallow coastal turquoise shelf mask (exact atlas_compact.jpg Mediterranean glow around coastlines!)
land_blur_12 = np.asarray(mask_all_land.filter(ImageFilter.GaussianBlur(14)), dtype=np.float32) / 255.0
land_blur_36 = np.asarray(mask_all_land.filter(ImageFilter.GaussianBlur(38)), dtype=np.float32) / 255.0
coastal_shelf = np.clip((land_blur_12 * 0.7 + land_blur_36 * 0.45) * (1.0 - land_mask), 0.0, 1.0)

# Real Continuous North America 3D Displacement (ZERO cliff edges! Smooth landmass + sculpted Rockies/Appalachians/Sierra!)
elev_pos = np.clip(elev, 0.0, 4400.0) / 4400.0
relief = np.power(elev_pos, 0.65)
# USA sits slightly proud (+0.035) above muted Canada/Mexico context; ocean at 0.0
disp = land_soft * (0.045 + 0.035 * usa_soft + 0.92 * relief)
Image.fromarray(np.clip(disp * 255.0, 0, 255).astype(np.uint8)).save(os.path.join(BASE_DIR, "v3_disp.png"))

# High-Frequency Sculptural Normal Map (captures every canyon, ridge, and valley!)
# Add subtle organic miniature-diorama moss/stone micro-grain to land normals!
rng = np.random.default_rng(1997)
micro_noise = rng.normal(0.0, 0.0045, (OUT_H, OUT_W)).astype(np.float32) * land_mask
h_norm = land_soft * (0.05 + 1.45 * relief) + micro_noise
gy_g, gx_g = np.gradient(h_norm)
STRENGTH = 38.0
nx = -gx_g * STRENGTH
ny = gy_g * STRENGTH
nz = np.ones_like(nx)
inv_l = 1.0 / np.sqrt(nx*nx + ny*ny + nz*nz + 1e-8)
nx *= inv_l; ny *= inv_l; nz *= inv_l

# Organic multi-scale wind-rippled ocean micro-normals (ZERO repeating sine-wave stripes!)
noise_fine = np.asarray(
    Image.fromarray(rng.integers(0, 255, (OUT_H // 2, OUT_W // 2), dtype=np.uint8))
    .filter(ImageFilter.GaussianBlur(1.2))
    .resize((OUT_W, OUT_H), Image.Resampling.BILINEAR),
    dtype=np.float32
) / 255.0
noise_med = np.asarray(
    Image.fromarray(rng.integers(0, 255, (OUT_H // 6, OUT_W // 6), dtype=np.uint8))
    .filter(ImageFilter.GaussianBlur(2.2))
    .resize((OUT_W, OUT_H), Image.Resampling.BILINEAR),
    dtype=np.float32
) / 255.0
ocean_h = (noise_fine * 0.55 + noise_med * 0.45) * (1.0 - land_soft)
wy, wx = np.gradient(ocean_h)
wave_x = -wx * 1.45 * (1.0 - land_soft)
wave_y = wy * 1.45 * (1.0 - land_soft)
nx_f = nx * land_soft + wave_x
ny_f = ny * land_soft + wave_y
nz_f = np.sqrt(np.clip(1.0 - nx_f*nx_f - ny_f*ny_f, 0.01, 1.0))
normal_rgb = np.stack([nx_f * 0.5 + 0.5, ny_f * 0.5 + 0.5, nz_f * 0.5 + 0.5], axis=-1)
Image.fromarray(np.clip(normal_rgb * 255.0, 0, 255).astype(np.uint8)).save(os.path.join(BASE_DIR, "v3_normal.png"))

# Multi-Directional Studio AO + Golden-Hour Raking Hillshade (baked lightly to deepen miniature-model valleys!)
disp_im = Image.fromarray(np.clip(disp * 255.0, 0, 255).astype(np.uint8))
b_sm = np.asarray(disp_im.filter(ImageFilter.GaussianBlur(4)), dtype=np.float32) / 255.0
b_md = np.asarray(disp_im.filter(ImageFilter.GaussianBlur(16)), dtype=np.float32) / 255.0
cavity = np.clip(0.76 + (disp - b_sm) * 2.9 + (disp - b_md) * 1.8, 0.35, 1.24)

# Warm low NW sun hillshade
lx, ly, lz = -0.60, 0.56, 0.57
ln = math.sqrt(lx*lx + ly*ly + lz*lz)
lx, ly, lz = lx/ln, ly/ln, lz/ln
hill = np.clip(nx * lx + ny * ly + nz * lz, 0.0, 1.0)
land_shade = (0.48 + 0.72 * np.power(hill, 1.15)) * cavity

# Grade Esri Real Satellite Imagery into Deep Cinema Atlas Palette (rich velvety shadows, vivid moss/pine & dry ochre!)
sat_f = sat / 255.0
luma = sat_f[:, :, 0] * 0.299 + sat_f[:, :, 1] * 0.587 + sat_f[:, :, 2] * 0.114
sat_vivid = np.clip(luma[:, :, None] + (sat_f - luma[:, :, None]) * 1.56, 0.0, 1.0)
sat_graded = np.empty_like(sat_vivid)
sat_graded[:, :, 0] = np.power(sat_vivid[:, :, 0], 1.24) * 0.86
sat_graded[:, :, 1] = np.power(sat_vivid[:, :, 1], 1.14) * 0.98
sat_graded[:, :, 2] = np.power(sat_vivid[:, :, 2], 1.38) * 0.72

# Highlight Continental USA (1.05x deep crisp clarity) vs dramatic moody Canada/Mexico (0.36x!)
context_mult = 0.36 + 0.69 * usa_soft
land_col = sat_graded * land_shade[:, :, None] * context_mult[:, :, None]

# Detect inland Great Lakes & dark water bodies so they gleam deep royal sapphire instead of black!
inland_water = ((sat_f[:, :, 0] < 0.08) & (sat_f[:, :, 1] < 0.13) & (sat_f[:, :, 2] < 0.18) & (elev < 260.0)).astype(np.float32)
inland_water_soft = np.asarray(Image.fromarray((inland_water * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(1.5)), dtype=np.float32) / 255.0
water_mix = np.clip((1.0 - land_soft) + inland_water_soft * 0.92, 0.0, 1.0)

# Deep Rich Royal-Navy Ocean + Subtle Turquoise Coastal Shelves (exact atlas_compact.jpg Mediterranean richness!)
bathy = np.clip(-elev, 0.0, 4800.0) / 4800.0
deep_ocean = np.stack([
    0.014 + (1.0 - bathy) * 0.016,
    0.056 + (1.0 - bathy) * 0.052,
    0.145 + (1.0 - bathy) * 0.095,
], axis=-1)
shallow_turq = np.array([0.042, 0.28, 0.39], dtype=np.float32)[None, None, :]
ocean_col = deep_ocean * (1.0 - coastal_shelf[:, :, None] * 0.52) + shallow_turq * (coastal_shelf[:, :, None] * 0.52)

albedo = ocean_col * water_mix[:, :, None] + land_col * (1.0 - water_mix[:, :, None])

# Seamless outer edge feathering into deep cinema midnight (ZERO visible map rectangle seam anywhere!)
ux = np.linspace(0.0, 1.0, OUT_W, dtype=np.float32)[None, :]
vy = np.linspace(0.0, 1.0, OUT_H, dtype=np.float32)[:, None]
edge_top = np.clip(vy / 0.16, 0.0, 1.0)
edge_bot = np.clip((1.0 - vy) / 0.06, 0.0, 1.0)
edge_lr = np.clip(np.minimum(ux / 0.08, (1.0 - ux) / 0.08), 0.0, 1.0)
edge_all = np.power(edge_top * edge_bot * edge_lr, 0.85)[:, :, None]
bg_col = np.array([0.008, 0.016, 0.032], dtype=np.float32)[None, None, :]
albedo = bg_col * (1.0 - edge_all) + albedo * edge_all

Image.fromarray(np.clip(albedo * 255.0, 0, 255).astype(np.uint8)).save(os.path.join(BASE_DIR, "v3_albedo.png"))

# Roughness Map: Ocean is silky satin deep water (0.36 — soft reflections, zero grey glare); Land is tactile matte diorama (0.90)
rough = 0.36 * water_mix + (0.90 - 0.10 * relief) * (1.0 - water_mix)
Image.fromarray(np.clip(rough * 255.0, 0, 255).astype(np.uint8)).save(os.path.join(BASE_DIR, "v3_roughness.png"))

# Export TRUE 3D Vector Borders (draped cleanly onto terrain elevation -> ZERO jagged blue pixels!)
def sample_disp_uv(u, v):
    px = int(np.clip(round(u * (OUT_W - 1)), 0, OUT_W - 1))
    py = int(np.clip(round((1.0 - v) * (OUT_H - 1)), 0, OUT_H - 1))
    return float(disp[py, px])

def extract_polylines(topo, arcs_list, step=2):
    out_lines = []
    for arc_idx in arcs_list:
        pts = decode_topo_arc(topo, arc_idx)
        line = []
        for i in range(0, len(pts), step):
            lon, lat = pts[i]
            u, v = lonlat_to_uv(lon, lat)
            if -0.02 <= u <= 1.02 and -0.02 <= v <= 1.02:
                h = sample_disp_uv(u, v)
                line.append([round(u, 5), round(v, 5), round(h, 4)])
        if len(pts) > 1:
            lon, lat = pts[-1]
            u, v = lonlat_to_uv(lon, lat)
            if -0.02 <= u <= 1.02 and -0.02 <= v <= 1.02:
                line.append([round(u, 5), round(v, 5), round(sample_disp_uv(u, v), 4)])
        if len(line) >= 2:
            out_lines.append(line)
    return out_lines

# Collect unique US state arcs (state borders) & US outer boundary (from countries_50m USA id=840!)
state_arc_set = set()
nj_arcs = []
ca_arcs = []
for geom in us_topo["objects"]["states"]["geometries"]:
    sid = str(geom.get("id", "")).zfill(2)
    if sid in EXCLUDE_US:
        continue
    polys = [geom["arcs"]] if geom["type"] == "Polygon" else (geom["arcs"] if geom["type"] == "MultiPolygon" else [])
    for poly in polys:
        for ring in poly:
            for a in ring:
                idx = ~a if a < 0 else a
                state_arc_set.add(idx)
                if sid == "34":
                    nj_arcs.append(idx)
                elif sid == "06":
                    ca_arcs.append(idx)

# Country borders (USA gold outline + Canada/Mexico subtle outlines)
us_country_arcs = []
other_country_arcs = []
for geom in w_topo["objects"]["countries"]["geometries"]:
    cid = str(geom.get("id", ""))
    polys = [geom["arcs"]] if geom["type"] == "Polygon" else (geom["arcs"] if geom["type"] == "MultiPolygon" else [])
    for poly in polys:
        for ring in poly:
            for a in ring:
                idx = ~a if a < 0 else a
                if cid == "840":
                    us_country_arcs.append(idx)
                else:
                    other_country_arcs.append(idx)

vectors = {
    "us_border": extract_polylines(w_topo, list(set(us_country_arcs)), step=1),
    "context_borders": extract_polylines(w_topo, list(set(other_country_arcs)), step=2),
    "state_borders": extract_polylines(us_topo, list(state_arc_set), step=3),
    "nj_border": extract_polylines(us_topo, list(set(nj_arcs)), step=1),
    "ca_border": extract_polylines(us_topo, list(set(ca_arcs)), step=2),
}
with open(os.path.join(BASE_DIR, "v3_vectors.json"), "w", encoding="utf-8") as f:
    json.dump(vectors, f)

# Save exact coordinates + terrain heights for NJ, LA, and intermediate cities!
nj_u, nj_v = lonlat_to_uv(-74.1724, 40.7357)
la_u, la_v = lonlat_to_uv(-118.2437, 34.0522)
meta = {
    "out_w": OUT_W, "out_h": OUT_H, "aspect": OUT_W / OUT_H,
    "nj_uv": [nj_u, nj_v], "la_uv": [la_u, la_v],
    "nj_disp": sample_disp_uv(nj_u, nj_v),
    "la_disp": sample_disp_uv(la_u, la_v),
}
with open(os.path.join(BASE_DIR, "v3_meta.json"), "w", encoding="utf-8") as f:
    json.dump(meta, f, indent=2)

# Save compact JPG preview of the new Atlas Diorama albedo
Image.fromarray(np.clip(albedo * 255.0, 0, 255).astype(np.uint8)).resize((1280, 720), Image.Resampling.LANCZOS).save(
    os.path.join(BASE_DIR, "v3_preview_albedo.jpg"), quality=82
)
print("SUCCESS! Built V3 Atlas Diorama maps + crisp 3D vector borders!")
print("Vectors counts:", {k: len(v) for k, v in vectors.items()})
print("META:", json.dumps(meta))
