#!/usr/bin/env python3
"""Generuje syntetyczne efekty i podkład bez klucza API."""

from pathlib import Path
import subprocess

from dzwieki import SFX, analiza

HERE = Path(__file__).resolve().parent


def ffmpeg(path, source, filters):
    subprocess.run(
        ["ffmpeg", "-y", "-v", "error", "-f", "lavfi", "-i", source,
         "-af", filters, "-c:a", "libmp3lame", "-b:a", "128k", path],
        check=True,
    )


def main():
    sfx = HERE / "sfx"
    muzyka = HERE / "muzyka"
    sfx.mkdir(exist_ok=True)
    muzyka.mkdir(exist_ok=True)
    for i, (nazwa, (_, sek)) in enumerate(SFX.items()):
        plik = sfx / f"{nazwa}.mp3"
        if plik.exists():
            continue
        if nazwa.startswith(("whoosh", "typing", "click", "swipe")) or nazwa in {"syk", "gasnica", "glitch", "ogien"}:
            zrodlo = f"anoisesrc=color=pink:duration={sek}:amplitude=0.25:seed={i}"
            filtr = "lowpass=f=3400"
        else:
            czest = 85 if nazwa.startswith("impact") or nazwa in {"stempel", "puk"} else 370 + i * 27
            zrodlo = f"sine=frequency={czest}:sample_rate=44100:duration={sek}"
            filtr = "volume=3"
        ffmpeg(plik, zrodlo, f"{filtr},afade=t=in:d=0.02,afade=t=out:st=0.05:d={sek - 0.05}")

    plik = muzyka / "podklad.mp3"
    if not plik.exists():
        # Cztery tony prostego arpeggia, z cichym basem w tle.
        synth = ("aevalsrc='0.14*sin(2*PI*(220+55*mod(floor(4*t),4))*t)"
                 "*exp(-8*mod(t,0.25))+0.07*sin(2*PI*110*t)"
                 "*exp(-3*mod(t,0.5))':s=44100:d=8.2")
        ffmpeg(plik, synth, "lowpass=f=2400")
    meta = analiza()
    print(f"Gotowe: {len(meta)} efektów, podkład.mp3 i sfx.json.")


if __name__ == "__main__":
    main()
