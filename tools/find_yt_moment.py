"""
Reusable YouTube Real-Voice Moment Finder (`youtube-transcript-api` v1.2.6)
Path: e:\SKILL\tools\find_yt_moment.py

Usage:
  python e:\SKILL\tools\find_yt_moment.py "<youtube_url_or_id>" --query "exact spoken phrase" [--pad 1.0] [--lang en]
  python e:\SKILL\tools\find_yt_moment.py "<youtube_url_or_id>" --dump out_transcript.json
"""
import argparse, difflib, json, pathlib, re, sys
from youtube_transcript_api import YouTubeTranscriptApi

def parse_vid(url_or_id: str) -> str:
    m = re.search(r"(?:v=|youtu\.be/|shorts/|embed/)([A-Za-z0-9_-]{11})", url_or_id)
    if m:
        return m.group(1)
    if re.fullmatch(r"[A-Za-z0-9_-]{11}", url_or_id.strip()):
        return url_or_id.strip()
    raise ValueError(f"Could not extract 11-char YouTube video ID from: {url_or_id!r}")

def fmt_ts(sec: float) -> str:
    sec = max(0.0, sec)
    m, s = divmod(sec, 60.0)
    h, m = divmod(int(m), 60)
    if h:
        return f"{h:02d}:{m:02d}:{s:05.2f}"
    return f"{m:02d}:{s:05.2f}"

def fetch_transcript(vid: str, langs=("en", "en-US", "en-GB")):
    api = YouTubeTranscriptApi()
    try:
        fetched = api.fetch(vid, languages=list(langs))
    except Exception:
        tlist = api.list(vid)
        first = next(iter(tlist))
        fetched = first.fetch()
    return [{"text": s.text.replace("\n", " ").strip(), "start": round(float(s.start), 2), "duration": round(float(s.duration), 2)} for s in fetched]

def search_moments(snippets: list, query: str, top_k: int = 5):
    q_norm = re.sub(r"[^a-z0-9 ]+", "", query.lower()).strip()
    q_words = q_norm.split()
    hits = []
    # Check 1-to-3 contiguous snippet windows so quotes spanning 2 lines still match dead-on!
    n = len(snippets)
    for i in range(n):
        for w in (1, 2, 3):
            if i + w > n:
                continue
            chunk = snippets[i:i + w]
            txt = " ".join(c["text"] for c in chunk)
            t_norm = re.sub(r"[^a-z0-9 ]+", "", txt.lower())
            if q_norm in t_norm:
                score = 1.0
            else:
                word_hits = sum(1 for qw in q_words if qw in t_norm) / max(1, len(q_words))
                seq = difflib.SequenceMatcher(None, q_norm, t_norm).ratio()
                score = max(word_hits * 0.85, seq)
            if score >= 0.55:
                s0 = chunk[0]["start"]
                e0 = round(chunk[-1]["start"] + chunk[-1]["duration"], 2)
                hits.append((score, s0, e0, txt))
    hits.sort(key=lambda x: (-x[0], x[2] - x[1]))
    # Deduplicate overlapping windows
    dedup = []
    for h in hits:
        if any(abs(h[1] - d[1]) < 4.0 for d in dedup):
            continue
        dedup.append(h)
        if len(dedup) >= top_k:
            break
    return dedup

if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("video", help="YouTube URL or 11-char ID")
    ap.add_argument("--query", "-q", help="Spoken phrase/quote to find")
    ap.add_argument("--pad", type=float, default=1.0, help="Extra padding seconds around clip")
    ap.add_argument("--dump", help="Optional path to save full JSON transcript")
    ap.add_argument("--top", type=int, default=5)
    args = ap.parse_args()

    vid = parse_vid(args.video)
    snips = fetch_transcript(vid)
    print(f"Fetched {len(snips)} transcript snippets for {vid}")
    if args.dump:
        pathlib.Path(args.dump).write_text(json.dumps(snips, indent=2, ensure_ascii=False), encoding="utf-8")
        print(f"Saved full transcript -> {args.dump}")
    if args.query:
        matches = search_moments(snips, args.query, top_k=args.top)
        if not matches:
            print(f"No matches found for: {args.query!r}")
            sys.exit(0)
        for rank, (sc, s0, e0, txt) in enumerate(matches, 1):
            ps = max(0.0, s0 - args.pad)
            pe = e0 + args.pad
            print(f"\n[{rank}] score={sc:.2f} | {fmt_ts(s0)} -> {fmt_ts(e0)} ({e0-s0:.1f}s)")
            print(f"    TEXT:   {txt}")
            print(f"    YT-DLP: --download-sections \"*{fmt_ts(ps)}-{fmt_ts(pe)}\"")
