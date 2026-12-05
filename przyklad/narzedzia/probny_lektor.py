#!/usr/bin/env python3
"""Próbny lektor: cisza z wyliczonymi czasami słów, żeby dało się składać i oglądać sceny bez wydawania kredytów.

  python3 narzedzia/probny_lektor.py        # brakujące nagrania oraz próbne, których tekst się zmienił
Pliki mają w json pole "probne": true. Prawdziwych nagrań skrypt nie rusza.
Prawdziwe nagranie robi lektor/nagraj.py <id> (nadpisuje).
"""
import json
import os
import subprocess

HERE = os.path.dirname(os.path.abspath(__file__))
LEK = os.path.join(HERE, "..", "lektor")
for r in json.load(open(os.path.join(LEK, "tekst.json"), encoding="utf-8")):
    if r.get("pomin"):
        continue
    for k in r.get("kwestie") or [r]:
        tekst = k.get("tekst", "")
        path = os.path.join(LEK, k["id"])
        if not tekst.strip():
            continue
        if all(os.path.exists(path + ext) for ext in (".json", ".mp3")):
            with open(path + ".json", encoding="utf-8") as f:
                stare = json.load(f)
            if not stare.get("probne") or stare.get("tekst_ekran") == tekst:
                continue  # prawdziwe nagranie albo próbne z aktualnym tekstem
        t, words = 0.05, []
        for w in tekst.split():
            d = max(0.16, len(w) * 0.062)
            words.append({"text": w, "start": round(t, 3), "end": round(t + d, 3), "ekran": w})
            t += d + (0.34 if w[-1] in ".?!…" else 0.07)
        out = {"id": k["id"], "text": tekst, "words": words, "end": round(t, 3), "tekst_ekran": tekst,
               "glos": k.get("glos", r.get("glos", "bot")), "probne": True}
        subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "lavfi", "-i", "anullsrc=r=44100:cl=mono",
                        "-t", f"{t:.3f}", "-b:a", "96k", path + ".mp3"], check=True)
        with open(path + ".json", "w", encoding="utf-8") as f:
            json.dump(out, f, ensure_ascii=False, indent=1)
        print("próbne:", k["id"], f"{t:.2f}s")
