#!/usr/bin/env python3
"""Build the chapter bundle for the 0214-0693 remaster subtitles.

Maintainer tool. It reads the local restoration workspace (DCWorld) and writes
``source/Detective Conan Remasters/remaster_chapters.json``, which the archive
script uses to place Opening / Episode / Ending / Post-Credits chapters.

Sources (in priority order), all on the NFJP (target) timeline:
  1. ``Completed ASS/EEEE.chapters.json``
  2. chapters embedded in ``Fixed 214-610/Detective Conan Remastered EEEE [1080p].mkv``

The Hulu/Blu-ray timeline chapters are derived from the NFJP chapters through
the piecewise-constant Hulu cut map:
  1. ``Completed ASS/EEEE.hulu-map.json`` when present
  2. otherwise derived from the matching cues in the repo's
     ``Hulu-Bluray-EN/EEEE.ass`` vs ``NFJP-EN/EEEE.ass``
Hulu-only ranges of at least PREVIEW_MIN_MS (the next-episode preview, which the
NFJP masters do not contain) become a separate "Preview" chapter.

The "Final Release Subtitles" folder is intentionally NOT used.

Usage:
    python build_remaster_bundle.py [--dcworld PATH]
"""

import argparse
import json
import re
import subprocess
import sys
from collections import Counter, defaultdict
from pathlib import Path

REPO_REMASTERS = Path(__file__).resolve().parent.parent / "Detective Conan Remasters"
OUT_FILE = REPO_REMASTERS / "remaster_chapters.json"
FIRST_EP, LAST_EP = 214, 693
PREVIEW_MIN_MS = 5000
MIN_CHAPTER_MS = 1000


def ffprobe_json(path: Path, *args) -> dict:
    out = subprocess.run(["ffprobe", "-v", "error", "-of", "json", *args, str(path)],
                         capture_output=True, text=True, encoding="utf-8", check=True).stdout
    return json.loads(out)


def mkv_chapters(path: Path):
    data = ffprobe_json(path, "-show_chapters", "-show_entries", "format=duration")
    chapters = [{"title": c.get("tags", {}).get("title", f"Chapter {i + 1}"),
                 "start_ms": round(float(c["start_time"]) * 1000)}
                for i, c in enumerate(data.get("chapters", []))]
    return chapters, round(float(data["format"]["duration"]) * 1000)


def mkv_duration_ms(path: Path) -> int:
    return round(float(ffprobe_json(path, "-show_entries", "format=duration")["format"]["duration"]) * 1000)


# --- ASS parsing (minimal; only start time, style and text are needed) ---

def ass_time(s: str) -> int:
    h, m, rest = s.split(":")
    sec, cs = rest.split(".")
    return ((int(h) * 60 + int(m)) * 60 + int(sec)) * 1000 + int(cs.ljust(2, "0")[:2]) * 10


def ass_events(path: Path):
    events = []
    for line in path.read_text(encoding="utf-8-sig", errors="replace").splitlines():
        if line.startswith("Dialogue:"):
            parts = line[9:].split(",", 9)
            if len(parts) == 10:
                events.append((ass_time(parts[1].strip()), parts[3].strip(), parts[9]))
    return events


def derive_map_from_ass(ep: int):
    """Constant-offset segments (target -> hulu) from matching cues."""
    nf = ass_events(REPO_REMASTERS / "NFJP-EN" / f"{ep:04d}.ass")
    hu = ass_events(REPO_REMASTERS / "Hulu-Bluray-EN" / f"{ep:04d}.ass")
    pool = defaultdict(list)
    for t, style, text in sorted(hu):
        pool[(style, text)].append(t)
    used = Counter()
    pairs = []
    for t, style, text in sorted(nf):
        key = (style, text)
        idx = used[key]
        if idx < len(pool[key]) and len(pool[key]) == sum(1 for e in nf if (e[1], e[2]) == key):
            pairs.append((t, t - pool[key][idx]))  # offset = target - hulu
        used[key] += 1
    if not pairs:
        raise ValueError(f"{ep:04d}: no matching cues between NFJP-EN and Hulu-Bluray-EN")
    # Group consecutive equal offsets (allow 20 ms rounding jitter), drop 1-cue noise runs.
    runs = []
    for t, off in pairs:
        if runs and abs(runs[-1]["offset"] - off) <= 20:
            runs[-1]["last"] = t
            runs[-1]["n"] += 1
        else:
            runs.append({"offset": off, "first": t, "last": t, "n": 1})
    runs = [r for r in runs if r["n"] >= 2] or runs
    merged = []
    for r in runs:
        if merged and abs(merged[-1]["offset"] - r["offset"]) <= 20:
            merged[-1]["last"] = r["last"]
            merged[-1]["n"] += r["n"]
        else:
            merged.append(dict(r))
    segments = []
    for i, r in enumerate(merged):
        start = 0 if i == 0 else merged[i - 1]["last"] + 1  # boundary: after previous run's last cue
        if i > 0:
            # place the cut just before the first cue of this run
            start = r["first"] - 1
            segments[-1]["target_end_ms"] = start
        segments.append({"offset_ms": r["offset"], "target_start_ms": start, "target_end_ms": None})
    return segments


def build_hulu_chapters(nf_chapters, nf_duration, segments, hulu_duration, hulu_only):
    """Map NFJP chapter starts through the cut map onto the Hulu timeline."""
    segs = sorted(segments, key=lambda s: s["target_start_ms"])

    def to_hulu(t):
        for i, s in enumerate(segs):
            end = s["target_end_ms"] if s["target_end_ms"] is not None else 10 ** 12
            if s["target_start_ms"] <= t < end:
                return t - s["offset_ms"]
            if t < s["target_start_ms"]:  # target-only gap: snap to next segment start
                return s["target_start_ms"] - s["offset_ms"]
        return t - segs[-1]["offset_ms"]

    starts = [(c["title"], 0 if c["start_ms"] == 0 else max(0, to_hulu(c["start_ms"])))
              for c in nf_chapters]
    # Insert next-episode preview chapters for Hulu-only ranges.
    for a, b in hulu_only:
        if b - a < PREVIEW_MIN_MS or a <= 0:
            continue
        b = min(b, hulu_duration)
        prev_title = [t for t, s in starts if s <= a][-1]
        starts = [(t, s) for t, s in starts if not (a <= s < b)]
        starts.append(("Preview", a))
        if b < hulu_duration - MIN_CHAPTER_MS:
            starts.append((prev_title, b))
    starts.sort(key=lambda x: x[1])
    # Drop zero/very short chapters and clamp to the Hulu duration.
    cleaned = []
    for title, s in starts:
        if s >= hulu_duration - MIN_CHAPTER_MS:
            continue
        if cleaned and s - cleaned[-1][1] < MIN_CHAPTER_MS:
            cleaned[-1] = (title, cleaned[-1][1]) if cleaned[-1][1] == 0 else (title, s)
            continue
        cleaned.append((title, s))
    return [{"title": t, "start_ms": s} for t, s in cleaned]


def with_ends(chapters, duration):
    out = []
    for i, c in enumerate(chapters):
        end = chapters[i + 1]["start_ms"] if i + 1 < len(chapters) else duration
        out.append({"title": c["title"], "start_ms": c["start_ms"], "end_ms": end})
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--dcworld", default=r"C:\Users\snoop\Videos\DCWorld")
    args = ap.parse_args()
    dc = Path(args.dcworld)
    completed = dc / "Completed ASS"
    fixed = dc / "Fixed 214-610"
    hulu_src = dc / "Hulu Source"
    hulu_files = {int(m.group(1)): p for p in hulu_src.glob("*.mkv")
                  if (m := re.search(r"S\d+E(\d+)\.", p.name))}

    bundle = {"schema_version": 1,
              "description": "Chapter placement for Detective Conan remaster episodes 0214-0693. "
                             "'nfjp' matches NFJP-EN/*.ass (Netflix JP / Fabre-RAW remaster cut); "
                             "'hulu' matches Hulu-Bluray-EN/*.ass (Hulu WEB-DL / Blu-ray master cut). "
                             "Times are milliseconds on that timeline.",
              "episodes": {}}
    report = []
    for ep in range(FIRST_EP, LAST_EP + 1):
        eid = f"{ep:04d}"
        cj = completed / f"{eid}.chapters.json"
        fx = fixed / f"Detective Conan Remastered {eid} [1080p].mkv"
        if cj.exists():
            j = json.loads(cj.read_text(encoding="utf-8"))
            nf_ch = [{"title": c["title"], "start_ms": c["start_ms"]} for c in j["chapters"]]
            nf_dur = j["timeline"]["duration_ms"]
            nf_src = "Completed ASS"
        elif fx.exists():
            nf_ch, nf_dur = mkv_chapters(fx)
            nf_src = "Fixed MKV"
        else:
            report.append(f"{eid}: NO NFJP CHAPTER SOURCE")
            continue
        if not nf_ch:
            report.append(f"{eid}: empty chapters from {nf_src}")
            continue

        hm = completed / f"{eid}.hulu-map.json"
        m = json.loads(hm.read_text(encoding="utf-8")) if hm.exists() else {}
        if "hulu_duration_ms" in m:
            segments = m["segments"]
            hulu_dur = m["hulu_duration_ms"]
            hulu_only = [tuple(r) for r in m.get("hulu_only_ranges_ms", [])]
            map_src = "hulu-map.json"
        else:
            segments = [{"offset_ms": s["offset_ms"],
                         "target_start_ms": s["hulu_start_ms"] + s["offset_ms"],
                         "target_end_ms": s["hulu_end_ms"] + s["offset_ms"]}
                        for s in m.get("segments", [])] or derive_map_from_ass(ep)
            if ep not in hulu_files:
                report.append(f"{eid}: no Hulu master for duration")
                continue
            hulu_dur = mkv_duration_ms(hulu_files[ep])
            # Hulu-only ranges implied by offset jumps between consecutive segments.
            hulu_only = []
            for a, b in zip(segments, segments[1:]):
                gap = a["offset_ms"] - b["offset_ms"]  # >0 means Hulu has extra material
                if gap > 0:
                    cut = b["target_start_ms"]
                    hulu_only.append((cut - a["offset_ms"], cut - a["offset_ms"] + gap))
            tail_end = nf_dur - segments[-1]["offset_ms"]
            if hulu_dur - tail_end > 0:
                hulu_only.append((tail_end, hulu_dur))
            map_src = "derived from ASS"
        hu_ch = build_hulu_chapters(nf_ch, nf_dur, segments, hulu_dur, hulu_only)
        bundle["episodes"][eid] = {
            "nfjp": {"duration_ms": nf_dur, "chapters": with_ends(nf_ch, nf_dur)},
            "hulu": {"duration_ms": hulu_dur, "chapters": with_ends(hu_ch, hulu_dur)},
        }
        report.append(f"{eid}: nfjp[{nf_src}] {len(nf_ch)} ch / hulu[{map_src}] {len(hu_ch)} ch "
                      f"segs={[s['offset_ms'] for s in segments]}")

    OUT_FILE.write_text(json.dumps(bundle, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    print("\n".join(report))
    print(f"\nWrote {len(bundle['episodes'])} episodes -> {OUT_FILE}")
    return 0 if len(bundle["episodes"]) == LAST_EP - FIRST_EP + 1 else 1


if __name__ == "__main__":
    sys.exit(main())

