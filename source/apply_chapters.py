"""Export chapters or copy one MKV with replacement chapters to a new file."""
import argparse
import json
import re
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parent / "Detective Conan Remasters"


def metadata(chapters):
    lines = [";FFMETADATA1"]
    for c in chapters:
        lines.extend(["[CHAPTER]", "TIMEBASE=1/1000", f"START={c['start_ms']}",
                      f"END={c['end_ms']}", f"title={c['title']}"])
    return "\n".join(lines) + "\n"


def remaster(video, episode, cut, ffmpeg="ffmpeg", ffprobe="ffprobe"):
    """Write a separate copy using only the repository ASS for this cut."""
    if re.search(r"crunchyroll|\[cr\]", video.name, re.I):
        raise ValueError("Use NFJP or Hulu/Blu-ray video")
    folder = {"hulu": "Hulu-Bluray-EN", "nfjp": "NFJP-EN"}[cut]
    key = f"{episode:04}"
    sub = ROOT / folder / f"{key}.ass"
    if not sub.is_file():
        raise FileNotFoundError(sub)
    entries = json.loads((ROOT / "remaster_chapters.json").read_text(encoding="utf8"))["episodes"]
    cmd = [ffmpeg, "-v", "error", "-n", "-i", str(video), "-i", str(sub)]
    chapter_input = "0"
    content = b""
    if key in entries:
        track = entries[key][cut]
        duration = float(subprocess.check_output([
            ffprobe, "-v", "error", "-show_entries", "format=duration",
            "-of", "csv=p=0", str(video)]))
        if abs(duration * 1000 - track["duration_ms"]) > 2000:
            raise ValueError(f"Duration mismatch for {key} {cut}")
        content = metadata(track["chapters"]).encode()
        cmd.extend(["-f", "ffmetadata", "-i", "pipe:0"])
        chapter_input = "2"
    elif episode != 425:
        raise ValueError(f"No chapter entry for {key}")
    output = video.with_suffix(".remaster.mkv")
    cmd.extend(["-map", "0:v", "-map", "0:a?", "-map", "0:t?", "-map", "1:s:0",
                "-map_metadata", "0", "-map_chapters", chapter_input, "-c", "copy",
                "-metadata:s:s:0", "language=eng", "-metadata:s:s:0", f"title={folder}",
                "-disposition:s:0", "default", str(output)])
    subprocess.run(cmd, input=content, check=True)
    return output


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("cut", choices=["nfjp", "hulu"])
    parser.add_argument("episode", type=int)
    parser.add_argument("video", nargs="?", type=Path, help="omit to print FFmetadata")
    parser.add_argument("--remaster", action="store_true",
                        help="replace subtitle tracks with the bundled English ASS")
    args = parser.parse_args()
    if args.remaster:
        if not args.video:
            parser.error("--remaster requires a video")
        print(remaster(args.video, args.episode, args.cut))
        return
    data = json.loads((ROOT / "remaster_chapters.json").read_text(encoding="utf8"))
    entry = data["episodes"].get(f"{args.episode:04}")
    if not entry:
        parser.error("No supplied chapters for this episode")
    track = entry[args.cut]
    content = metadata(track["chapters"])
    if not args.video:
        print(content, end="")
        return
    video = args.video
    duration = float(subprocess.check_output([
        "ffprobe", "-v", "error", "-show_entries", "format=duration",
        "-of", "csv=p=0", str(video)]))
    if abs(duration * 1000 - track["duration_ms"]) > 2000:
        parser.error("Duration mismatch. Check episode and cut.")
    output = video.with_suffix(".chaptered.mkv")
    subprocess.run(["ffmpeg", "-n", "-i", str(video), "-f", "ffmetadata", "-i", "pipe:0",
                    "-map", "0", "-map_metadata", "0", "-map_chapters", "1",
                    "-c", "copy", str(output)], input=content.encode(), check=True)


if __name__ == "__main__":
    main()
