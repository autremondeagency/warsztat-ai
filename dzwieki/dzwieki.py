#!/usr/bin/env python3
"""Generuje muzykę i efekty przez API ElevenLabs i mierzy szczyt efektów.

  python3 dzwieki/dzwieki.py                  # nic nie generuje: wypisuje listę nazw
  python3 dzwieki/dzwieki.py pop-a podklad    # generuje te pliki od nowa
  python3 dzwieki/dzwieki.py --brakujace      # generuje wszystko, czego brakuje (efekty i muzyka)
  python3 dzwieki/dzwieki.py --pomiar         # tylko pomiar i wyrównanie istniejących plików

To kosztuje kredyty. Skrypt wypisuje koszt każdego pliku podany przez API. Muzyka jest
wielokrotnie droższa niż efekty, więc generuj ją świadomie, po jednej nazwie.
Klucz pochodzi ze środowiska lub z .env w korzeniu repozytorium.
"""
import json
import os
import sys
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = HERE
sys.path.insert(0, os.path.join(HERE, "..", "przyklad", "lektor"))
from tts import api_key

# nazwa -> (opis po angielsku, długość w sekundach)
SFX = {
    "whoosh-a": ("Short soft airy whoosh, fast swish transition, clean, dry, no reverb tail", 0.8),
    "whoosh-b": ("Smooth airy whoosh sweep for a modern user interface transition, dry", 1.2),
    "whoosh-c": ("Very short quick swish, like a card flicked through the air", 0.5),
    "pop-a": ("Single bright soft bubble pop for a user interface, clean and dry", 0.5),
    "pop-b": ("Single small high pitched pop, tiny interface blip, dry", 0.5),
    "chime": ("Pleasant short two-note ascending success chime, soft bell, interface confirmation", 1.3),
    "click-a": ("Single crisp computer mouse click, close microphone, dry", 0.5),
    "click-b": ("Single soft mechanical button click, close microphone, dry", 0.5),
    "impact-big": ("Cinematic riser whoosh building for two seconds, then one deep punchy impact hit with short tail", 4.0),
    "impact-quick": ("Short punchy low impact thud with a tiny whoosh lead-in, dry", 1.0),
    "swipe-impact": ("Fast swipe whoosh ending in a crisp snap, dry", 1.0),
    "typing-a": ("Fast typing on a laptop keyboard, soft keys, close microphone, no voice", 2.3),
    "typing-b": ("Short burst of typing on a laptop keyboard, soft keys, close microphone", 1.5),
    "beep": ("Single short 8-bit retro video game blip, square wave, high pitch", 0.5),
    "bloop": ("8-bit retro video game coin pickup sound, cheerful, short", 0.8),
    "glitch": ("Short digital glitch static burst, old CRT television interference", 0.6),
    "boing": ("Short cartoon 8-bit jump boing, playful", 0.5),
    "fanfara": ("8-bit achievement unlocked jingle, short triumphant chiptune arpeggio", 1.5),
    "glup": ("One big cartoon gulp swallow, short, dry, close microphone", 1.6),
    "syk": ("Short crisp air hiss, like a valve releasing pressure, dry", 1.2),
    "rozsypka": ("Small plastic and metal robot collapsing and breaking into pieces on asphalt, parts clattering and rolling, short, dry", 1.8),
    "news": ("Short urgent 8-bit chiptune breaking news jingle, retro video game style, four quick notes", 1.5),
    "porazka": ("Short 8-bit sad game over jingle, descending chiptune notes, comedic fail", 1.5),
    "ogien": ("Small fire igniting with a quick whoosh and a short crackle, dry", 1.2),
    "gasnica": ("Fire extinguisher, one short burst of spray hiss, dry, close microphone", 1.0),
    "puk": ("Three quick knocks on thick glass from the inside, muffled, dry", 0.9),
    "pisk": ("Short cartoon sneaker skid screech, comedic, dry", 0.7),
    "gwiazda": ("Magical shooting star swoosh with a soft sparkling shimmer tail, gentle and bright, short", 1.6),
    "stempel": ("Heavy rubber stamp slammed hard onto paper on a wooden desk, one punchy thud, dry", 0.8),
    "klapki": ("Mechanical split-flap departure board flipping quickly, a short clatter of flaps, dry", 1.0),
    "rewind": ("Short VHS tape rewind squeal and stop, retro, dry", 0.9),
    "karta": ("Single playing card dealt and slapped onto a table, crisp, dry", 0.5),
    "pstryk": ("Single light switch clicked off, close microphone, dry", 0.5),
}
# nazwa -> (opis, długość w sekundach)
MUZYKA = {
    "podklad": ("Upbeat modern tech tutorial background music, punchy electronic groove with light claps and plucky synths, "
                "bright, playful and confident, steady 120 BPM, instrumental only, no vocals, even energy from start to finish, "
                "gentle enough to sit under a voiceover", 120),
    "retro": ("Cheerful 8-bit chiptune video game background music, soft square-wave melody with a bouncy bass, warm and playful, "
              "steady 110 BPM, instrumental only, no vocals, even energy from start to finish, gentle enough to sit under a voiceover", 100),
}


def post(url, body):
    req = urllib.request.Request(url, data=json.dumps(body).encode(), headers={"xi-api-key": api_key(), "Content-Type": "application/json"})
    try:
        with urllib.request.urlopen(req, timeout=600) as r:
            return r.read(), r.headers.get("character-cost")
    except urllib.error.HTTPError as e:
        raise SystemExit(f"HTTP {e.code}: {e.read().decode()[:500]}")


def main():
    args = sys.argv[1:]
    if not args:
        print(__doc__)
        print("Efekty:", ", ".join(SFX))
        print("Muzyka:", ", ".join(f"{n} ({sec} s)" for n, (_, sec) in MUZYKA.items()))
        return
    if args == ["--pomiar"]:
        analiza()
        return
    only = set() if args == ["--brakujace"] else set(args)
    nieznane = only - set(SFX) - set(MUZYKA)
    if nieznane:
        raise SystemExit("Nie ma takich nazw: " + ", ".join(sorted(nieznane)))
    os.makedirs(os.path.join(OUT, "sfx"), exist_ok=True)
    os.makedirs(os.path.join(OUT, "muzyka"), exist_ok=True)
    for name, (text, sec) in SFX.items():
        p = os.path.join(OUT, "sfx", name + ".mp3")
        if (only and name not in only) or (not only and os.path.exists(p)):
            continue
        audio, cost = post("https://api.elevenlabs.io/v1/sound-generation?output_format=mp3_44100_128",
                           {"text": text, "duration_seconds": sec, "prompt_influence": 0.5})
        open(p, "wb").write(audio)
        print(f"efekt {name}: {sec}s, koszt={cost}")
    for name, (text, sec) in MUZYKA.items():
        p = os.path.join(OUT, "muzyka", name + ".mp3")
        if (only and name not in only) or (not only and os.path.exists(p)):
            continue
        audio, cost = post("https://api.elevenlabs.io/v1/music?output_format=mp3_44100_128",
                           {"prompt": text, "music_length_ms": int(sec * 1000)})
        open(p, "wb").write(audio)
        print(f"muzyka {name}: {sec}s, koszt={cost}")


# ---------- pomiar: gdzie w pliku pada uderzenie, wyrównanie głośności ----------
def analiza():
    """Zapisuje dzwieki/sfx.json: dla każdego efektu czas szczytu i długość; kopie wyrównane do -3 dBFS w sfx-norm/."""
    import array
    import subprocess

    norm = os.path.join(OUT, "sfx-norm")
    os.makedirs(norm, exist_ok=True)
    meta = {}
    for name in sorted(SFX):
        src = os.path.join(OUT, "sfx", name + ".mp3")
        if not os.path.exists(src):
            continue
        raw = subprocess.run(["ffmpeg", "-v", "error", "-i", src, "-ac", "1", "-ar", "8000", "-f", "s16le", "-"], capture_output=True, check=True).stdout
        a = array.array("h", raw)
        peak_i = max(range(len(a)), key=lambda i: abs(a[i])) if a else 0
        peak = abs(a[peak_i]) / 32768 if a else 1
        gain = 0.708 / max(peak, 1e-4)  # do -3 dBFS
        dst = os.path.join(norm, name + ".mp3")
        subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", src, "-af", f"volume={gain:.3f}", "-ar", "44100", "-ac", "2", "-b:a", "192k", dst], check=True)
        # pisanie na klawiaturze zaczyna się od początku pliku, reszta trafia szczytem w obraz
        meta[name] = {"szczyt": 0.0 if name.startswith("typing") else round(peak_i / 8000, 3), "sek": round(len(a) / 8000, 3)}
    json.dump(meta, open(os.path.join(OUT, "sfx.json"), "w"), indent=1)
    return meta


if __name__ == "__main__":
    main()
    analiza()  # po każdej zmianie: wyrównanie głośności i czasy uderzeń od nowa
