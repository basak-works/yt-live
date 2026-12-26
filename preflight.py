#!/usr/bin/env python3
"""yt-live v2 preflight: validate a stream plan before going live.

Zero dependencies, no network. Exit 1 if any hard error, else 0.
Usage: python3 preflight.py --duration 60 --hours 2 --bitrate 4500 --fps 30 --width 1080 --height 1920
"""
import argparse, json, math, sys

def recommended_bitrate(width, height, fps):
    pixels = width * height
    base = 2500 if pixels <= 720*1280 else 4500 if pixels <= 1080*1920 else 8000
    factor = 1.5 if fps >= 60 else 0.85 if fps <= 24 else 1.0
    return round(base * factor / 100) * 100

def plan(duration_s, hours, bitrate_kbps, fps, width, height):
    if duration_s <= 0 or hours <= 0 or bitrate_kbps <= 0:
        raise ValueError("duration, hours and bitrate must be positive")
    rec = recommended_bitrate(width, height, fps)
    warnings = []
    if bitrate_kbps > rec * 1.4:
        warnings.append("bitrate far above recommended: wasted data / buffering risk")
    if bitrate_kbps < rec * 0.5:
        warnings.append("bitrate low for resolution: picture will look soft")
    if hours > 5:
        warnings.append("planned stream over 5h: check GitHub Actions and YouTube limits; attend it")
    if duration_s < 10:
        warnings.append("very short loop: viewers will notice repetition quickly")
    return {
        "loops": math.ceil(hours * 3600 / duration_s),
        "upload_gb": round(bitrate_kbps * 1000 * hours * 3600 / 8 / 1e9, 2),
        "runner_minutes_est": math.ceil(hours * 60 * 1.05),
        "recommended_bitrate_kbps": rec,
        "warnings": warnings,
        "ok": True,
    }

def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--duration", type=float, required=True, help="video length, seconds")
    p.add_argument("--hours", type=float, required=True, help="planned stream length, hours")
    p.add_argument("--bitrate", type=int, required=True, help="video bitrate, kbps")
    p.add_argument("--fps", type=int, default=30)
    p.add_argument("--width", type=int, default=1080)
    p.add_argument("--height", type=int, default=1920)
    a = p.parse_args()
    try:
        result = plan(a.duration, a.hours, a.bitrate, a.fps, a.width, a.height)
    except ValueError as e:
        print(json.dumps({"ok": False, "error": str(e)})); return 1
    print(json.dumps(result, indent=2))
    return 0

if __name__ == "__main__":
    sys.exit(main())
