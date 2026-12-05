#!/usr/bin/env python3
"""Nagrywa tekst z lektor/tekst.json. Domyślny głos to bot.

  python3 nagraj.py            # rozdziały, których jeszcze nie ma
  python3 nagraj.py c01 c05    # tylko wskazane (nadpisuje)
  python3 nagraj.py --stt      # kontrolna transkrypcja wszystkich nagrań

Korzysta z lokalnego tts.py. Głosy ustawisz według glosy.example.json.
Rozdziały z pustym tekstem mają ciszę lub osobno nagrywane „kwestie”.
Nagrania powstają bez tłumienia. Filtr „srodek” i pik dodaje film/build.py.
"""
import json
import os
import re
import sys
from tempfile import TemporaryDirectory

HERE = os.path.dirname(os.path.abspath(__file__))
import tts

WYMOWA = {"AI": "ej-aj", "follow": "folou", "know-how": "noł-hał"}


def dla_lektora(tekst):
    out = []
    for tok in tekst.split():
        if tok.rstrip(".,?!:;") in WYMOWA:  # słowa ze znakami w środku
            core = tok.rstrip(".,?!:;")
            out.append(WYMOWA[core] + tok[len(core):])
            continue
        pre, core, post = re.match(r"^([\W_]*)(.*?)([\W_]*)$", tok, re.S).groups()
        out.append(pre + WYMOWA.get(core, core) + post)
    return " ".join(out)


def main():
    args = sys.argv[1:]
    rozdzialy = json.load(open(os.path.join(HERE, "tekst.json"), encoding="utf-8"))
    # rozdział może mieć kilka krótkich kwestii wpinanych w muzykę (pole „kwestie”): każda to osobne nagranie
    rozdzialy = [
        dict(k, glos=k.get("glos", r.get("glos", "bot")))
        for r in rozdzialy if not r.get("pomin") for k in (r.get("kwestie") or [r])
    ]
    if "--stt" in args:
        for r in rozdzialy:
            p = os.path.join(HERE, r["id"] + ".mp3")
            if os.path.exists(p):
                print(r["id"] + ":", end=" ", flush=True)
                tts.stt(p)
        return
    do_nagrania = []
    for i, r in enumerate(rozdzialy):
        cid = r["id"]
        if not r.get("tekst", "").strip() or (args and cid not in args):
            continue
        if not args and all(os.path.exists(os.path.join(HERE, cid + ext)) for ext in (".mp3", ".json")):
            continue
        do_nagrania.append((i, r))
    for i, r in do_nagrania:
        cid, glos = r["id"], r["glos"]
        ekran = r["tekst"].split()
        mowa = dla_lektora(r["tekst"])
        assert len(mowa.split()) == len(ekran), cid
        with TemporaryDirectory(dir=HERE) as tmp:
            tts.tts(cid, mowa, seed=520 + i, glos=glos, katalog=tmp)
            path = os.path.join(tmp, cid + ".json")
            with open(path, encoding="utf-8") as f:
                d = json.load(f)
            assert len(d["words"]) == len(ekran), (cid, len(d["words"]), len(ekran))
            for w, e in zip(d["words"], ekran):
                w["ekran"] = e
            d["tekst_ekran"] = r["tekst"]
            d["glos"] = glos
            with open(path, "w", encoding="utf-8") as f:
                json.dump(d, f, ensure_ascii=False, indent=1)
            for ext in (".mp3", ".json"):
                os.replace(os.path.join(tmp, cid + ext), os.path.join(HERE, cid + ext))
        print(cid, f'{d["end"]:.2f}s', len(ekran), "słów")


if __name__ == "__main__":
    main()
