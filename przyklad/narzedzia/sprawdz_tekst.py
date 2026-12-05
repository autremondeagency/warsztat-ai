#!/usr/bin/env python3
"""Sprawdza tekst w zbudowanej rolce. Uruchom po python3 film/build.py.

HyperFrames składa index.html z kompozycjami, a lokalny Chrome sprawdza stan DOM
co klatkę. Czas oznacza kolejne klatki z widocznym całym napisem. Sprawdzenie
uwzględnia położenie w kadrze, przezroczystość (próg 5%) i typowe zasłonięcia.
Tekst w wideo, rastrach, canvasie i pseudoelementach CSS wymaga oceny klatki.
Podział opiera się na blokach HTML. Użyj data-napis na wspólnym elemencie, żeby
zgrupować jego tekst. Kursory, maski i nietypowe nakładanie mogą zafałszować pomiar.
Napisy lektora są informacyjne. Progi dotyczą napisów scen, tła i HUD-u.

Kod wyjścia 0 oznacza brak flag, 1 oznacza flagi, 2 oznacza błąd analizy.
"""
import json
import os
from pathlib import Path
import re
import subprocess
from tempfile import TemporaryDirectory

HERE = Path(__file__).resolve().parent
FILM = HERE.parent / "film"
SLOWO = re.compile(r"[^\W_]+(?:[-’'][^\W_]+)*", re.UNICODE)


def odczytaj_napisy():
    if not (FILM / "compositions").is_dir():
        raise ValueError("Brak kompozycji. Uruchom python3 film/build.py.")
    env = {**os.environ, "HYPERFRAMES_NO_TELEMETRY": "1"}
    browser = subprocess.run(
        [FILM / "hf.sh", "browser", "path"], env=env, check=True, capture_output=True, text=True
    ).stdout.strip()
    if not Path(browser).is_file():
        raise ValueError("HyperFrames nie wskazał lokalnego Chrome.")
    with TemporaryDirectory(prefix=".sprawdz-tekst-", dir=HERE) as scratch:
        result = subprocess.run(
            ["node", HERE / "probki_tekstu.mjs", FILM, browser, scratch],
            env={**env, "TMPDIR": scratch}, check=True, capture_output=True, text=True,
        )
    return json.loads(result.stdout)


def sprawdz():
    try:
        dane = odczytaj_napisy()
    except (OSError, ValueError, subprocess.CalledProcessError) as err:
        print(f"BŁĄD ANALIZY — {getattr(err, 'stderr', None) or err}")
        return 2
    fps = dane["fps"]
    flagi = 0
    for lektor, naglowek in (
        (False, "Napisy ekranowe"),
        (True, "Napisy lektora"),
    ):
        print(naglowek)
        napisy = [napis for napis in dane["napisy"] if napis["lektor"] == lektor]
        if not napisy:
            print("  Brak")
        for napis in napisy:
            slowa = len(SLOWO.findall(napis["tekst"]))
            klatki = napis["koniec"] - napis["start"]
            uwagi = []
            if not lektor:
                if slowa > 4:
                    uwagi.append(">4 słowa")
                if klatki < 1.5 * fps:
                    uwagi.append("<1,5 s")
            flagi += bool(uwagi)
            status = f" — FLAGA ({', '.join(uwagi)})" if uwagi else ""
            print(
                f'  [{napis["scena"]}] {napis["start"] / fps:.3f}–{napis["koniec"] / fps:.3f} s'
                f' | {klatki / fps:.3f} s | słowa {slowa} | „{napis["tekst"]}”{status}'
            )
    print(f"Napisy z flagą — {flagi}")
    return int(flagi > 0)


if __name__ == "__main__":
    raise SystemExit(sprawdz())
