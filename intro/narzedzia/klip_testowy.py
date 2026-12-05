#!/usr/bin/env python3
"""Generuje wzór testowy do bloku VIDEO."""

from pathlib import Path
import subprocess

wideo = Path(__file__).resolve().parents[1] / "film" / "assets" / "wideo"
wideo.mkdir(parents=True, exist_ok=True)
klip = wideo / "wzor.mp4"
subprocess.run(
    # Górne 48 pikseli wzoru zawiera licznik klatek.
    ["ffmpeg", "-y", "-v", "error", "-f", "lavfi", "-i",
     "testsrc2=size=760x476:rate=30:duration=7", "-vf", "crop=760:428:0:48",
     "-an", "-c:v", "libx264", "-g", "30",
     "-pix_fmt", "yuv420p", "-movflags", "+faststart", klip],
    check=True,
)
print(f"Gotowe: {klip.name}")
