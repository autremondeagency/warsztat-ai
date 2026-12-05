#!/usr/bin/env python3
"""Składa pionową rolkę HyperFrames (1080×1920, 30 kl./s).

  python3 film/build.py
  CENZURA=0 python3 film/build.py  # bez pikania, pokazuje słowa ze słownika ODKRYTE
  ./film/hf.sh check film
  ./film/hf.sh render film -o rolka.mp4

Lektor: ../lektor/tekst.json oraz nagrania .json/.mp3.
  Rozdział bez tekstu trwa „hold” sekund. „kwestie” wchodzą w sekundach „at”
  („at”: "+0.35" = tyle po końcu poprzedniej kwestii; bez liczbowego „hold” rozdział
  kończy się „ogon” sekund po ostatniej kwestii, domyślnie 0,5).
  „pauzy”: {"Słowo.": 0.3, "Hehe.#2": 0.25} wstawia w montażu ciszę przed wskazanym słowem
  (nagranie zostaje bez zmian; czasy słów, napisy i sceny przesuwają się same).
  Rozdział i kwestie mogą ustawić „glos”: „bot” (domyślnie) oraz
  „postac”: z listy POSTACIE (domyślnie głos). „filtr”: „srodek” tłumi nagranie.
  „poziom” zmienia napis HUD, „okno” zmienia tytuł głównego okna. Bez pola
  napis zostaje. Kwestie dziedziczą głos, filtr i jawnie ustawioną postać.
Sceny: src/cNN.html (wspólne style i funkcje z src/kit.css oraz src/kit.js).
  Wstawki: {{DANE}} to cały dane.json, {{KLUCZ}} to tekstowa wartość klucza,
  {{ROBOTY}} to src/roboty.js (pikselowe roboty i ludziki).
  Bloki w komentarzach sceny (czas w sekundach lub np. at(słowo)+0.1):
    SFX    nazwa @ czas [v=głośność]
    HUD    say @ czas : mina : tekst | face @ czas : mina | ach @ czas : tytuł : xp
           postac @ czas : bot | wtr @ czas : tekst
    AUDIO  plik @ czas [v=głośność]
    VIDEO  plik @ czas : lewo,góra,szer,wys : długość
    DUCK   od : do (czasy sceny, mogą być ujemne)
  Klip z assets/wideo wstaw pod scenę przez VIDEO z prostokątem 39,343,1002,766 dla wnętrza okna lub 0,0,1080,1920 dla pełnego kadru.
  src/bg.html i src/hud.html odpowiadają za okna, postacie, dymki i misje.

Bezpieczna strefa tekstu na Rolki i TikToka: x 120–880, y 290–1250.
"""
from bisect import bisect_right
import json
import os
import re
import shutil
import subprocess

HERE = os.path.dirname(os.path.abspath(__file__))
LEK = os.path.join(HERE, "..", "lektor")
SRC = os.path.join(HERE, "src")
COMP = os.path.join(HERE, "compositions")
W, H, FPS = 1080, 1920, 30
LEAD, TAIL, END_HOLD = 0.3, 0.28, 1.2
TEMPO = 1.14  # lektor przyspieszony w montażu (nagranie zostaje bez zmian)
CENZURA = os.environ.get("CENZURA", "1") != "0"
TYTUL = "Warsztat AI"
OKNO_START = ""
ODKRYTE = {}
DZWIEKI = os.path.join(HERE, "..", "..", "dzwieki")
if not os.path.isfile(os.path.join(DZWIEKI, "sfx.json")):
    DZWIEKI = os.path.join(HERE, "assets", "audio", "probne")
MUZYKA = [{"od": "c00", "plik": "podklad.mp3", "petla": 600.0, "glosnosc": 0.22}]
MUZYKA_PRZEJSCIE = 0.3
MUZYKA_PRZEJSCIE_PETLI = 0.08
VO_LUFS = -16.0
SRODEK_LOWPASS = 1100
SRODEK_HIGHPASS = 180
SRODEK_ECHO = "0.8:0.88:42|74:0.19|0.11"
KOLORY_GLOSOW = {"bot": "#4fd6ff"}

# efekty: nazwa -> głośność; plik i miejsce uderzenia bierze się z dzwieki/sfx.json
try:
    with open(os.path.join(DZWIEKI, "sfx.json"), encoding="utf-8") as f:
        _META = json.load(f)
except FileNotFoundError:
    raise SystemExit("Brak efektów. Uruchom python3 narzedzia/dzwiek_probny.py z folderu intro/.") from None
GLOSNOSC = dict.fromkeys(_META, 0.3)
GLOSNOSC.update({
    "glup": 0.5, "syk": 0.3, "rozsypka": 0.42, "news": 0.3, "porazka": 0.3, "ogien": 0.34, "gasnica": 0.34, "puk": 0.5, "pisk": 0.26,
    "beep": 0.26, "bloop": 0.3, "glitch": 0.2, "boing": 0.28, "fanfara": 0.34, "chime": 0.3, "pop-a": 0.34, "pop-b": 0.3,
    "click-a": 0.4, "click-b": 0.4, "typing-a": 0.2, "typing-b": 0.2, "whoosh-c": 0.28, "impact-quick": 0.38,
})
SFX = {n: (n + ".mp3", meta["szczyt"], GLOSNOSC[n]) for n, meta in _META.items()}
MINY = ("neutral", "happy", "smug", "wow", "flat", "wink")

_DUR = {}


def fr(t):
    return round(round(t * FPS) / FPS, 4)


def read(p):
    with open(p, encoding="utf-8") as f:
        return f.read()


def write(p, s):
    os.makedirs(os.path.dirname(p), exist_ok=True)
    with open(p, "w", encoding="utf-8") as f:
        f.write(s)


def run(cmd):
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode != 0:
        raise SystemExit("BŁĄD: " + " ".join(cmd) + "\n" + r.stderr[-1500:])
    return r


def media_dur(path):
    if path not in _DUR:
        _DUR[path] = float(run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", path]).stdout.strip())
    return _DUR[path]


# ---------- pikselowe postacie ----------
ROBOT = [
    "...........YY...........",
    "..........YYYY..........",
    "...........YY...........",
    "...........DD...........",
    ".......DDDDDDDDDD.......",
    "......DCCCCCCCCCCD......",
    "....DDCCCCCCCCCCCCDD....",
    "...DCCFFFFFFFFFFFFCCD...",
    "...DCFFFFFFFFFFFFFFCD...",
    "..DDCFFFFFFFFFFFFFFCDD..",
    "..YDCFFFFFFFFFFFFFFCDY..",
    "..YDCFFFFFFFFFFFFFFCDY..",
    "..DDCFFFFFFFFFFFFFFCDD..",
    "...DCFFFFFFFFFFFFFFCD...",
    "...DCCFFFFFFFFFFFFCCD...",
    "....DDCCCCCCCCCCCCDD....",
    "......DDDDDDDDDDDD......",
    "........DCCCCCCD........",
    "......DDCCCCCCCCDD......",
    ".....DCCCCCYYCCCCCD.....",
    "....DCDCCCYYYYCCCDCD....",
    "....DCDCCCCYYCCCCDCD....",
    "....DCDCCCCCCCCCCDCD....",
    "....DDDDCCCCCCCCDDDD....",
    "......DDDDDDDDDDDD......",
    ".......DCCDDCCD.........",
    ".......DCCDDCCD.........",
    "......DDCCDDCCDD........",
    "......DCCCCDCCCCD.......",
    "......DDDDDDDDDDD.......",
]
assert len(ROBOT) == 30 and all(len(r) == 24 for r in ROBOT)
PALETA_BOT = {"K": "#061323", "D": "#134063", "C": "#48afd5", "F": "#5885b6", "Y": "#ffc247", "g": "#204b79"}
POSTACIE = {
    "bot": {"rysunek": ROBOT, "paleta": PALETA_BOT, "cialo": "F",
            "oczy": ((6, 8), (14, 8)), "usta": (8, 12)},
}
OCZY = {
    "neutral": (["oooo", "oo##", "oo##", "oooo"], None),
    "happy": ([".##.", "#..#", "....", "...."], None),
    "smug": (["####", "oo##", "oooo", "...."], None),
    "wow": (["oooo", "o##o", "o##o", "oooo"], None),
    "flat": (["....", "####", "....", "...."], None),
    "wink": (["oooo", "oo##", "oo##", "oooo"], ["....", "####", "....", "...."]),
    "blink": (["....", "....", "####", "...."], None),
}
USTA = {
    "smile": ["........", "#......#", ".######.", "........"],
    "open": ["..####..", ".#rrrr#.", ".#rrrr#.", "..####.."],
    "smirk": ["........", "......##", "..####..", "........"],
    "o": ["........", "...##...", "...##...", "........"],
    "flat": ["........", ".######.", "........", "........"],
}


def mascot_svg(kto, px=8):
    p = POSTACIE[kto]
    palette = p["paleta"]
    body = palette[p["cialo"]]
    prefix = f"hud-{kto}"
    out = [f'<svg id="{prefix}-sprite" class="hud-character" viewBox="0 0 24 30" width="{24 * px}" height="{30 * px}" shape-rendering="crispEdges">']

    def rect(x, y, w, h, fill):
        out.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{fill}"/>')

    def grid(rows, x, y, colors):
        for r, row in enumerate(rows):
            for m in re.finditer(r"([^.])\1*", row):
                rect(x + m.start(), y + r, len(m[0]), 1, colors[m[1]])

    grid(p["rysunek"], 0, 0, palette)
    face_colors = {"o": "#ffffff", "#": palette["K"], "r": palette["g"]}
    lx, ly = p["oczy"][0]
    rx, ry = p["oczy"][1]
    mx, my = p["usta"]
    for name, (left, right) in OCZY.items():
        out.append(f'<g class="hud-eyes" id="{prefix}-eyes-{name}">')
        rect(lx, ly, rx + 4 - lx, 4, body)
        grid(left, lx, ly, face_colors)
        grid(right or left, rx, ry, face_colors)
        out.append("</g>")
    for name, rows in USTA.items():
        out.append(f'<g class="hud-mouth" id="{prefix}-mouth-{name}">')
        rect(mx, my, 8, 4, body)
        grid(rows, mx, my, face_colors)
        out.append("</g>")
    out.append("</svg>")
    return "".join(out)


USTA_MINY = {"neutral": "smile", "happy": "smile", "smug": "smirk", "wow": "o", "flat": "flat", "wink": "smirk"}


def postac_svg(kto, mina="neutral"):
    """rysunek postaci do scen (bez identyfikatorów, jedna mina); rozmiar nadaje pojemnik w scenie"""
    p = POSTACIE[kto]
    palette = p["paleta"]
    out = ['<svg viewBox="0 0 24 30" width="100%" height="100%" shape-rendering="crispEdges" style="display:block">']

    def grid(rows, x, y, colors):
        for r, row in enumerate(rows):
            for m in re.finditer(r"([^.])\1*", row):
                out.append(f'<rect x="{x + m.start()}" y="{y + r}" width="{len(m[0])}" height="1" fill="{colors[m[1]]}"/>')

    grid(p["rysunek"], 0, 0, palette)
    face = {"o": "#ffffff", "#": palette["K"], "r": palette["g"]}
    left, right = OCZY[mina]
    grid(left, *p["oczy"][0], face)
    grid(right or left, *p["oczy"][1], face)
    grid(USTA[USTA_MINY[mina]], *p["usta"], face)
    out.append("</svg>")
    return "".join(out)


# ---------- lektor ----------
def _pauzy(n, words):
    """„pauzy”: {"słowo": sekundy} albo {"słowo#2": sekundy} -> lista (indeks słowa, sekundy ciszy przed nim w gotowym filmie)"""
    out = []
    for key, sek in (n.get("pauzy") or {}).items():
        slowo, _, ktore = key.partition("#")
        trafienia = [i for i, w in enumerate(words) if w["ekran"] == slowo]
        assert len(trafienia) >= int(ktore or 1) and trafienia[int(ktore or 1) - 1] > 0, f"{n['id']}: pauza przed „{key}”: nie ma takiego słowa (albo jest pierwsze)"
        out.append((trafienia[int(ktore or 1) - 1], float(sek)))
    return sorted(out)


def _slowa(n, tekst, przesun=0.0):
    """słowa nagrania z czasami po przyspieszeniu; przesun = kiedy kwestia zaczyna się w rozdziale"""
    rid = n["id"]
    try:
        with open(os.path.join(LEK, rid + ".json"), encoding="utf-8") as f:
            d = json.load(f)
    except FileNotFoundError:
        raise SystemExit(f"Brak nagrania {rid}. Z katalogu przyklad uruchom python3 narzedzia/probny_lektor.py.") from None
    assert d.get("tekst_ekran") == tekst, (
        f"{rid}: nagranie nie pasuje do tekstu. Próbne odświeży python3 narzedzia/probny_lektor.py, "
        f"prawdziwe nagrasz od nowa przez python3 lektor/nagraj.py {rid}"
    )
    assert d.get("glos") == n["glos"], (
        f"{rid}: głos nagrania to {d.get('glos', 'brak pola glos')!r}, oczekiwano {n['glos']!r}. "
        f"Nagraj ponownie: python3 lektor/nagraj.py {rid}"
    )
    pauzy = _pauzy(n, d["words"])
    # ciecia: (czas w nagraniu, w którym tniemy, sekundy ciszy w gotowym filmie)
    n["ciecia"] = [(round((d["words"][i - 1]["end"] + d["words"][i]["start"]) / 2, 3), sek) for i, sek in pauzy]
    out, dodane = [], 0.0
    for i, w in enumerate(d["words"]):
        dodane += sum(sek for j, sek in pauzy if j == i)
        e = w["ekran"]
        if not CENZURA:
            for k, v in ODKRYTE.items():
                e = e.replace(k, v)
        out.append({"ekran": e, "zrodlo": w["ekran"], "start": round(przesun + w["start"] / TEMPO + dodane, 3),
                    "end": round(przesun + w["end"] / TEMPO + dodane, 3), "nagranie": n["id"],
                    "glos": n["glos"], "postac": n["postac"], "filtr": n["filtr"]})
    return out, d["end"] / TEMPO + dodane


def obsada(r, k):
    glos = k.get("glos", r.get("glos", "bot"))
    postac = k.get("postac", r.get("postac", glos))
    assert isinstance(glos, str) and glos, f"{k['id']}: podaj nazwę głosu"
    assert postac in POSTACIE, f"{k['id']}: nieznana postać {postac!r}; dostępne: {', '.join(POSTACIE)}"
    return {"glos": glos, "postac": postac, "filtr": k.get("filtr", r.get("filtr"))}


def load_chapters():
    out = []
    for r in json.load(open(os.path.join(LEK, "tekst.json"), encoding="utf-8")):
        if r.get("pomin"):
            continue
        c = {"id": r["id"], "tytul": r["tytul"], "lead": r.get("lead", LEAD), "hold": r.get("hold", 0.0),
             "words": [], "vo": 0.0, "ma_vo": False, "nagrania": [], **obsada(r, r)}
        c.update({key: r[key] for key in ("poziom", "okno", "bez_postaci", "bez_napisow") if key in r})
        if r.get("kwestie"):  # czas rozdziału wyznacza „hold” (liczba) albo koniec ostatniej kwestii + „ogon”
            c["lead"] = 0.0
            koniec = 0.0
            for k in r["kwestie"]:
                # "at": liczba = sekunda rozdziału; "+0.35" = tyle po końcu poprzedniej kwestii
                kiedy = round(koniec + float(k["at"]), 3) if isinstance(k["at"], str) else k["at"]
                n = {"id": k["id"], "t": kiedy, "pik": k.get("pik", []), "pauzy": k.get("pauzy"), **obsada(r, k)}
                n.update({key: k[key] for key in ("poziom", "okno") if key in k})
                ws, dl = _slowa(n, k["tekst"], kiedy)
                assert not c["words"] or ws[0]["start"] >= c["words"][-1]["end"] + 0.1, f"{r['id']}: kwestia {k['id']} nachodzi na poprzednią"
                c["words"] += ws
                c["nagrania"].append(dict(n, words=ws))
                koniec = kiedy + dl
            if not isinstance(r.get("hold"), (int, float)):
                c["hold"] = round(koniec + r.get("ogon", 0.5), 3)
            assert c["words"][-1]["end"] < c["hold"], f"{r['id']}: kwestie nie mieszczą się w rozdziale"
        elif r.get("tekst", "").strip():
            n = {"id": r["id"], "t": c["lead"], "pik": r.get("pik", []), "pauzy": r.get("pauzy"), "od_zera": True, **obsada(r, r)}
            c["words"], c["vo"] = _slowa(n, r["tekst"])
            c["ma_vo"] = True
            c["nagrania"].append(dict(n, words=c["words"]))
        out.append(c)
    t = 0.0
    for i, c in enumerate(out):
        c["start"] = fr(t)
        d = (c["lead"] + c["vo"] + TAIL if c["ma_vo"] else 0.0) + c["hold"]
        c["dur"] = fr(d + (END_HOLD if i == len(out) - 1 else 0))
        t = c["start"] + c["dur"]
    return out, fr(t)


def prep_vo(n):
    """n = nagranie: id, słowa (czasy w rozdziale), słowa do wypikania, t = początek w rozdziale"""
    src = os.path.join(LEK, n["id"] + ".mp3")
    dst = os.path.join(HERE, "assets", "audio", "vo", n["id"] + ".m4a")
    stamp = dst + ".stamp"
    t0 = 0.0 if n.get("od_zera") else n["t"]  # czasy słów kwestii liczone są od początku rozdziału
    piki = []
    if CENZURA:
        for w in n["words"]:
            if re.sub(r"[.,?!:;]+$", "", w["zrodlo"]) in n["pik"]:
                piki.append((round(w["start"] - t0 - 0.03, 3), round(w["end"] - t0 + 0.02, 3)))
    signal = f"aresample=48000,atempo={TEMPO}"
    if n["filtr"] == "srodek":
        signal += f",highpass=f={SRODEK_HIGHPASS},lowpass=f={SRODEK_LOWPASS},aecho={SRODEK_ECHO}"
    # pauzy z montażu: nagranie cięte między słowami, po każdym kawałku cisza (liczona tak, żeby po przyspieszeniu miała podaną długość)
    ciecia = n.get("ciecia") or []
    head, wej = "", "[0:a]"
    if ciecia:
        granice = [0.0] + [c for c, _ in ciecia] + [None]
        czesci = []
        for i, (a, b) in enumerate(zip(granice, granice[1:])):
            trim = f"atrim=start={a}" + (f":end={b}" if b is not None else "")
            pad = f",apad=pad_dur={ciecia[i][1] * TEMPO:.3f}" if b is not None else ""
            fade = (f",afade=t=out:st={b - a - 0.012:.3f}:d=0.012" if b is not None else "") + (",afade=t=in:d=0.012" if i else "")
            head += f"[0:a]{trim},asetpts=PTS-STARTPTS{fade}{pad}[k{i}];"
            czesci.append(f"[k{i}]")
        head += "".join(czesci) + f"concat=n={len(czesci)}:v=0:a=1[kat];"
        wej = "[kat]"
    want = f"{os.stat(src).st_mtime_ns}|{signal}|{piki}|{VO_LUFS}|{ciecia}"
    if os.path.exists(dst) and os.path.exists(stamp) and read(stamp) == want:
        return
    r = run(["ffmpeg", "-hide_banner", "-nostats", "-i", src, "-filter_complex", f"{head}{wej}{signal},ebur128=peak=true[m]", "-map", "[m]", "-f", "null", "-"])
    gain = VO_LUFS - float(re.findall(r"I:\s+(-?[\d.]+) LUFS", r.stderr)[-1])
    os.makedirs(os.path.dirname(dst), exist_ok=True)
    base = f"{head}{wej}{signal},volume={gain:.2f}dB"
    if piki:
        win = "+".join(f"between(t,{a},{b})" for a, b in piki)
        total = media_dur(src) / TEMPO + sum(sek for _, sek in ciecia) + 0.1
        flt = (f"{base},volume=enable='{win}':volume=0[v];"
               f"aevalsrc='0.2*sin(2*PI*1000*t)*({win})':s=48000:d={total:.3f}[b];"
               f"[v][b]amix=inputs=2:normalize=0,alimiter=limit=0.84:attack=3:release=60:level=disabled[out]")
    else:
        flt = f"{base},alimiter=limit=0.84:attack=3:release=60:level=disabled[out]"
    run(["ffmpeg", "-y", "-hide_banner", "-loglevel", "error", "-i", src, "-filter_complex", flt, "-map", "[out]",
         "-ar", "48000", "-ac", "2", "-c:a", "aac", "-b:a", "256k", dst])
    write(stamp, want)
    _DUR.pop(dst, None)
    print(f"  lektor {n['id']}: {gain:+.1f} dB, tempo ×{TEMPO}" + (f", pik: {piki}" if piki else ""))


def prep_sfx():
    """kopiuje wyrównane efekty z dzwieki/sfx-norm do projektu"""
    import shutil

    d = os.path.join(HERE, "assets", "audio", "sfx")
    os.makedirs(d, exist_ok=True)
    for f, _peak, _vol in SFX.values():
        shutil.copy(os.path.join(DZWIEKI, "sfx-norm", f), os.path.join(d, f))


def prep_music(chapters, total, ducks):
    dst = os.path.join(HERE, "assets", "audio", "music-bed.m4a")
    stamp = os.path.join(HERE, "assets", "audio", ".music-len")
    starts = {c["id"]: c["start"] for c in chapters}
    sections = {starts[m["od"]]: m for m in MUZYKA if m["od"] in starts}
    if MUZYKA:
        sections.setdefault(0.0, MUZYKA[0])
    sections = sorted(sections.items())
    paths = [os.path.join(DZWIEKI, "muzyka", m["plik"]) for _, m in sections]
    gain = sections[0][1]["glosnosc"] if len(sections) == 1 else 1
    want = repr((total, sections, ducks, [os.stat(p).st_mtime_ns for p in paths],
                 MUZYKA_PRZEJSCIE, MUZYKA_PRZEJSCIE_PETLI))
    if os.path.exists(dst) and os.path.exists(stamp) and read(stamp) == want:
        return gain
    lengths = [b - a for a, b in zip([t for t, _ in sections], [t for t, _ in sections[1:]] + [total])]
    fades = [min(MUZYKA_PRZEJSCIE, length) for length in lengths[1:]]
    filters, previous = [], None
    for i, ((_, music), path, length, fade) in enumerate(zip(sections, paths, lengths, fades + [0.0])):
        duration = length + fade
        xf = MUZYKA_PRZEJSCIE_PETLI
        loop = min(music["petla"], media_dur(path) - xf)
        assert loop > xf, f"{music['plik']}: pętla muzyki jest za krótka"
        count = int(duration // loop) + 2
        for j in range(count):
            filters.append(f"[{i}:a]atrim=0:{loop + xf},asetpts=PTS-STARTPTS[a{i}_{j}]")
        part = f"[a{i}_0]"
        for j in range(1, count):
            joined = f"[x{i}_{j}]"
            filters.append(f"{part}[a{i}_{j}]acrossfade=d={xf}:c1=tri:c2=tri{joined}")
            part = joined
        section = f"[m{i}]"
        volume = f",volume={music['glosnosc']}" if len(sections) > 1 else ""
        filters.append(f"{part}atrim=0:{duration:.4f}{volume}{section}")
        if previous is None:
            previous = section
        else:
            joined = f"[mix{i}]"
            filters.append(f"{previous}{section}acrossfade=d={fades[i - 1]:.4f}:c1=tri:c2=tri{joined}")
            previous = joined
    if previous is None:
        previous = "[silence]"
        filters.append(f"anullsrc=r=48000:cl=stereo:d={total}{previous}")
    duck = ""
    if ducks:
        f, f2 = 0.35, 1.2  # ściszanie przed, powrót po (wolniej, żeby nie szarpało po finale filmu)
        expr = "*".join(f"min(1,max(0,({a:.3f}-t)/{f})+max(0,(t-{b:.3f})/{f2}))" for a, b in ducks)
        duck = f",volume='{expr}':eval=frame"
    filters.append(f"{previous}atrim=0:{total:.3f}{duck},afade=t=in:d=0.3,afade=t=out:st={max(0, total - 1.4):.3f}:d=1.4[out]")
    inputs = [arg for path in paths for arg in ("-i", path)]
    run(["ffmpeg", "-y", "-hide_banner", "-loglevel", "error", *inputs, "-filter_complex", ";".join(filters),
         "-map", "[out]", "-ar", "48000", "-ac", "2", "-c:a", "aac", "-b:a", "256k", dst])
    write(stamp, want)
    return gain


# ---------- czasy słów ----------
def core(w):
    return re.sub(r'^[„"(]+|[.,?!:;”")]+$', "", w)


def at(ch, key, n=1):
    pre = key.endswith("*")
    k2 = key[:-1] if pre else key
    k = 0
    for w in ch["words"]:
        variants = (core(w["ekran"]), core(w["zrodlo"]))
        if any(c.startswith(k2) if pre else c == k2 for c in variants):
            k += 1
            if k == n:
                return ch["lead"] + w["start"]
    raise SystemExit(f"{ch['id']}: brak słowa '{key}' #{n}")


def ev(ch, expr):
    expr = re.sub(r"at\(([^,)]+)(?:,\s*(\d+))?\)", lambda a: repr(at(ch, a.group(1).strip().strip("'\""), int(a.group(2) or 1))), expr)
    return float(eval(expr, {"__builtins__": {}}, {"DUR": ch["dur"]}))


def block(text, name):
    m = re.search(r"<!--" + name + r"\b(.*?)-->", text, re.S)
    if not m:
        return []
    return [ln.strip() for ln in m.group(1).strip().splitlines() if ln.strip() and not ln.strip().startswith("#")]


def parse_sfx(ch, text):
    cues = []
    for line in block(text, "SFX"):
        mm = re.match(r"^([\w-]+)\s*@\s*(.+?)(?:\s+v=([\d.]+))?$", line)
        if not mm:
            raise SystemExit(f"{ch['id']}: zła linia SFX: {line}")
        cues.append((mm.group(1), ev(ch, mm.group(2)), float(mm.group(3)) if mm.group(3) else None))
    return cues


def parse_hud(ch, text):
    out = []
    for line in block(text, "HUD"):
        kind, rest = line.split("@", 1)
        parts = re.split(r"\s+:\s+", rest.strip(), maxsplit=2)
        t = ch["start"] + ev(ch, parts[0])
        kind = kind.strip()
        if kind == "say":
            assert parts[1] in MINY, (ch["id"], parts[1])
            out.append({"k": "say", "t": fr(t), "face": parts[1], "text": parts[2]})
        elif kind == "face":
            assert parts[1] in MINY, (ch["id"], parts[1])
            out.append({"k": "face", "t": fr(t), "face": parts[1]})
        elif kind == "ach":
            out.append({"k": "ach", "t": fr(t), "title": parts[1], "xp": int(parts[2])})
        elif kind == "postac":
            assert parts[1] in POSTACIE, f"{ch['id']}: nieznana postać: {line}"
            out.append({"k": kind, "t": fr(t), "postac": parts[1]})
        elif kind == "wtr":
            out.append({"k": kind, "t": fr(t), "text": " : ".join(parts[1:])})
        else:
            raise SystemExit(f"{ch['id']}: nieznany wpis HUD: {line}")
    return out


def parse_media(ch, text):
    audio, video, ducks = [], [], []
    for line in block(text, "AUDIO"):
        mm = re.match(r"^(\S+)\s*@\s*(.+?)(?:\s+v=([\d.]+))?$", line)
        audio.append({"plik": mm.group(1), "t": ch["start"] + ev(ch, mm.group(2)), "v": float(mm.group(3) or 1)})
    for line in block(text, "VIDEO"):
        plik, rest = line.split("@", 1)
        tt, box, dl = [p.strip() for p in rest.split(" : ")]
        maks = media_dur(os.path.join(HERE, "assets", "wideo", plik.strip())) - 0.01
        video.append({"plik": plik.strip(), "t": ch["start"] + ev(ch, tt), "box": [int(x) for x in box.split(",")], "dur": min(ev(ch, dl), maks)})
    for line in block(text, "DUCK"):
        a, b = [p.strip() for p in line.split(" : ")]
        ducks.append((round(ch["start"] + ev(ch, a), 3), round(ch["start"] + ev(ch, b), 3)))
    return audio, video, ducks


# ---------- sceny ----------
def kit_js(ch):
    vo = [{"e": w["ekran"], "z": w["zrodlo"], "s": w["start"], "x": w["end"]} for w in ch["words"]]
    return (
        read(os.path.join(SRC, "kit.js"))
        .replace("{{ID}}", ch["id"])
        .replace("{{VO}}", js_json(vo))
        .replace("{{LEAD}}", str(ch.get("lead", LEAD)))
        .replace("{{DUR}}", str(ch["dur"]))
    )


def wrap_scene(cid, text, ch, extra):
    text = re.sub(r"<!--(SFX|HUD|AUDIO|VIDEO|DUCK)\b.*?-->\s*", "", text, flags=re.S)
    style = re.search(r"<style>(.*?)</style>", text, re.S)
    script = re.search(r"<script>(.*?)</script>", text, re.S)
    body = re.sub(r"<style>.*?</style>|<script>.*?</script>", "", text, flags=re.S).strip()
    js = script.group(1) if script else ""
    kj = kit_js(ch)
    js = podstaw(js, extra)
    body = podstaw(body, extra)
    kj = podstaw(kj, extra)
    css = podstaw(style.group(1).rstrip(), extra) if style else ""
    out = f"""<template>
  <style>
    #root {{
      position: absolute;
      inset: 0;
    }}
{css}
  </style>
  <div id="root" class="sc" data-composition-id="{cid}" data-width="{W}" data-height="{H}">
{body}
  </div>
  <script>
    (() => {{
{kj}
{js.rstrip()}
      window.__timelines["{cid}"] = tl;
    }})();
  </script>
</template>
"""
    write(os.path.join(COMP, cid + ".html"), out)


# ---------- napisy ----------
def caption_groups(ch):
    # Dłuższe zdania dzielimy w miarę równo, aby na ekranie były najwyżej cztery słowa.
    zdania, cur = [], []
    words = ch["words"]
    for i, w in enumerate(words):
        cur.append(w)
        nxt = words[i + 1] if i + 1 < len(words) else None
        koniec = w["ekran"].endswith((".", "?", "!", ":"))
        przerwa = nxt is not None and (nxt["nagranie"] != w["nagranie"] or nxt["start"] - w["end"] >= 0.6)
        if koniec or przerwa or nxt is None:
            zdania.append(cur)
            cur = []
    groups = []
    for z in zdania:
        dl = sum(len(x["ekran"]) for x in z) + len(z) - 1
        n = max(-(-len(z) // 4), -(-dl // 42))
        k = -(-len(z) // n)
        for a in range(0, len(z), k):
            groups.append(z[a:a + k])
    return groups


def build_captions(chapters, total):
    rows, js, k = [], [], 0
    for ch in chapters:
        if ch.get("bez_napisow"):  # tekst i tak stoi na ekranie (np. hook)
            continue
        gs = caption_groups(ch)
        for gi, g in enumerate(gs):
            a = max(ch["start"], fr(ch["start"] + ch["lead"] + g[0]["start"] - 0.06))
            b = ch["start"] + ch["lead"] + g[-1]["end"] + 0.22
            b = max(b, a + 1.6)
            if gi + 1 < len(gs):
                b = min(b, ch["start"] + ch["lead"] + gs[gi + 1][0]["start"] - 0.06)
            b = min(fr(ch["start"] + ch["dur"]), max(fr(a + 1 / FPS), fr(b)))
            gid = f"cap-{k}"
            dlugi = " capl" if sum(len(w["ekran"]) for w in g) + len(g) - 1 > 19 else ""
            filtr = " cap-srodek" if g[0]["filtr"] == "srodek" else ""
            words = "".join(f'<span class="capw" id="{gid}-w{j}">{esc(w["ekran"])}</span>' for j, w in enumerate(g))
            rows.append(f'    <div class="clip cap" id="{gid}" data-start="{a}" data-duration="{fr(b - a)}" data-track-index="0"><div class="capi{dlugi}{filtr}" id="{gid}-i">{words}</div></div>')
            czasy = [round(ch["start"] + ch["lead"] + w["start"], 3) for w in g]
            js.append(json.dumps([gid, a, czasy, KOLORY_GLOSOW.get(g[0]["glos"], KOLORY_GLOSOW["bot"])]))
            k += 1
    out = f"""<template>
  <style>
    #root {{
      position: absolute;
      inset: 0;
    }}
    .cap {{
      position: absolute;
      left: 120px;
      width: 760px;
      bottom: 682px;
      text-align: center;
      overflow: visible;
    }}
    .capi {{
      display: inline-block;
      padding: 6px 30px 14px;
      border-radius: 22px;
      background: rgba(5, 8, 26, 0.55);
      font-family: "Hubot Sans", sans-serif;
      font-stretch: 112%;
      font-size: 74px;
      font-weight: 820;
      line-height: 1.08;
      letter-spacing: -0.01em;
      color: rgba(246, 236, 217, 0.55);
      white-space: normal;
      max-width: 760px;
      text-shadow: 0 4px 0 rgba(0, 0, 0, 0.35), 0 0 36px rgba(0, 0, 0, 0.6);
    }}
    .capi.capl {{
      font-size: 62px;
      padding: 10px 26px 16px;
    }}
    .capi.cap-srodek {{
      font-style: italic;
      font-size: 56px;
    }}
    .capw {{
      display: inline-block;
      margin: 0 8px;
    }}
  </style>
  <div id="root" data-composition-id="captions" data-width="{W}" data-height="{H}">
{chr(10).join(rows)}
  </div>
  <script>
    (() => {{
      const G = [{",".join(js)}];
      const tl = gsap.timeline({{ paused: true }});
      for (const [id, a, ws, color] of G) {{
        tl.fromTo("#" + id + "-i", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.05, ease: "none" }}, a);
        ws.forEach((t, j) => {{
          tl.to("#" + id + "-w" + j, {{ color, duration: 0.04, ease: "none" }}, t);
          if (j + 1 < ws.length) tl.to("#" + id + "-w" + j, {{ color: "#f6ecd9", duration: 0.08, ease: "none" }}, ws[j + 1]);
        }});
      }}
      tl.set({{}}, {{}}, {total});
      window.__timelines["captions"] = tl;
    }})();
  </script>
</template>
"""
    write(os.path.join(COMP, "captions.html"), out)
    return k


# ---------- index ----------
def build_index(chapters, total, sfx_all, audio_all, video_all, music_gain, built):
    fonts = read(os.path.join(HERE, "assets", "fonts", "fonts.css"))
    kit = read(os.path.join(SRC, "kit.css"))

    def host(cid, st, du, tr, kind, z):
        return (f'      <div id="{cid}" data-composition-id="{cid}" data-composition-src="compositions/{cid}.html" data-start="{st}" '
                f'data-duration="{du}" data-track-index="{tr}" data-track-kind="{kind}" data-width="{W}" data-height="{H}" style="z-index:{z}"></div>')

    hosts = [host("bg", 0, total, 0, "graphics", 1)]
    for ch in chapters:
        if ch["id"] in built:
            hosts.append(host(ch["id"], ch["start"], ch["dur"], 1, "graphics", 10))
    for i, v in enumerate(video_all):
        x, y, w, h = v["box"]
        hosts.append(f'      <video id="wideo-{i}" class="clip" src="assets/wideo/{v["plik"]}" data-start="{fr(v["t"])}" data-duration="{fr(v["dur"])}" data-track-index="20" muted playsinline '
                     f'style="position:absolute;left:{x}px;top:{y}px;width:{w}px;height:{h}px;object-fit:cover;z-index:5"></video>')
    hosts.append(host("hud", 0, total, 2, "graphics", 30))
    hosts.append(host("captions", 0, total, 3, "captions", 40))
    audio = []
    for ch in chapters:
        for n in ch["nagrania"]:
            d = round(media_dur(os.path.join(HERE, "assets", "audio", "vo", n["id"] + ".m4a")) - 0.02, 3)
            audio.append(f'      <audio id="vo-{n["id"]}" class="clip" src="assets/audio/vo/{n["id"]}.m4a" data-start="{fr(ch["start"] + n["t"])}" data-duration="{d}" data-track-index="4" data-volume="1"></audio>')
    audio.append(f'      <audio id="music" class="clip" src="assets/audio/music-bed.m4a" data-start="0" data-duration="{total}" data-track-index="5" data-volume="{music_gain}"></audio>')
    for i, a in enumerate(audio_all):
        d = round(media_dur(os.path.join(HERE, "assets", "audio", a["plik"])) - 0.02, 3)
        audio.append(f'      <audio id="plik-{i}" class="clip" src="assets/audio/{a["plik"]}" data-start="{fr(a["t"])}" data-duration="{d}" data-track-index="{30 + i}" data-volume="{a["v"]}"></audio>')
    lane_end = []
    for i, (name, t, vol) in enumerate(sorted(sfx_all, key=lambda x: x[1])):
        f, peak, v0 = SFX[name]
        start = max(0.0, fr(t - peak + 1 / FPS))
        d = round(media_dur(os.path.join(HERE, "assets", "audio", "sfx", f)) - 0.01, 3)
        for li, e in enumerate(lane_end):
            if e <= start:
                break
        else:
            lane_end.append(0.0)
            li = len(lane_end) - 1
        lane_end[li] = start + d + 0.02
        audio.append(f'      <audio id="sfx-{i}" class="clip" src="assets/audio/sfx/{f}" data-start="{start}" data-duration="{d}" data-track-index="{6 + li}" data-volume="{vol if vol is not None else v0}"></audio>')
    write(os.path.join(HERE, "index.html"), f"""<!doctype html>
<html lang="pl">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width={W}, height={H}" />
    <title>{esc(TYTUL)}</title>
    <script src="assets/gsap.min.js"></script>
    <style>
{fonts}
{kit}
    </style>
  </head>
  <body>
    <div id="root" data-composition-id="main" data-start="0" data-duration="{total}" data-width="{W}" data-height="{H}" data-fps="{FPS}">
{chr(10).join(hosts)}
{chr(10).join(audio)}
    </div>
    <script>
      window.__timelines = window.__timelines || {{}};
      window.__timelines["main"] = gsap.timeline({{ paused: true }});
    </script>
  </body>
</html>
""")


def esc(s):
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def js_json(value):
    return json.dumps(value, ensure_ascii=False).replace("<", r"\u003c")


def podstaw(text, values):
    return re.sub(r"\{\{[^{}]+\}\}", lambda m: values.get(m[0], m[0]), text)


def znaczniki(chapters):
    for c in chapters:
        yield c["start"], c
        for n in c["nagrania"]:
            if not n.get("od_zera"):
                yield fr(c["start"] + n["t"]), n


def napisy_stale(markers, key, prefix):
    labels, changes = {}, []
    for t, data in markers:
        if key not in data:
            continue
        label = data[key]
        i = labels.setdefault(label, len(labels))
        if not changes or changes[-1][1] != i:
            changes.append((t, i))
    markup = "\n".join(f'<span id="{prefix}{i}" class="{prefix}" data-layout-ignore>{esc(label)}</span>'
                        for label, i in labels.items())
    return markup, changes


def hud_state(chapters, markers, events, total):
    changes = {t: d["postac"] for t, d in markers}
    changes.update((e["t"], e["postac"]) for e in events if e["k"] == "postac")
    switches = []
    for t, kto in sorted(changes.items()):
        if not switches or switches[-1][1] != kto:
            switches.append((t, kto))
    times = [t for t, _ in switches]

    def current(t):
        return max(0, bisect_right(times, t) - 1)

    for e in events:
        i = current(e["t"])
        e["postac"] = switches[i][1]
        e["zmiana"] = times[i + 1] if i + 1 < len(times) else total

    mowa = {}
    for c in chapters:
        shift = c["start"] + c["lead"]
        for w in c["words"]:
            a, b = shift + w["start"], shift + w["end"]
            i = current(a)
            for j in range(i, bisect_right(times, b)):
                lo = max(a, times[j])
                hi = min(b, times[j + 1]) if j + 1 < len(times) else b
                kto = switches[j][1]
                if w["postac"] == kto:
                    target = f"#hud-{kto}-mouth-open"
                    lo, hi = max(lo, a + 0.02), min(hi, a + 0.13)
                else:
                    continue
                if lo < hi:
                    windows = mowa.setdefault(target, [])
                    if windows and lo <= windows[-1][1]:
                        windows[-1][1] = max(hi, windows[-1][1])
                    else:
                        windows.append([lo, hi])
    return switches, mowa


def gsap_na_miejscu():
    """GSAP nie leży w repozytorium: kopiujemy go z node_modules do assets filmu (także w skopiowanym folderze filmu)."""
    cel = os.path.join(HERE, "assets", "gsap.min.js")
    if os.path.exists(cel):
        return
    zrodlo = os.path.join(HERE, "..", "..", "node_modules", "gsap", "dist", "gsap.min.js")
    if not os.path.exists(zrodlo):
        zrodlo = os.path.join(HERE, "..", "node_modules", "gsap", "dist", "gsap.min.js")
    if not os.path.exists(zrodlo):
        raise SystemExit("Brak GSAP. Uruchom w korzeniu repozytorium: npm install")
    shutil.copyfile(zrodlo, cel)


def main():
    gsap_na_miejscu()
    dane = json.load(open(os.path.join(HERE, "dane.json"), encoding="utf-8"))
    chapters, total = load_chapters()
    for ch in chapters:
        for n in ch["nagrania"]:
            prep_vo(n)
    prep_sfx()
    sfx_all, hud, built, audio_all, video_all, ducks = [], [], [], [], [], []
    wspolne = {"{{" + k.upper() + "}}": v for k, v in dane.items() if isinstance(v, str)}
    wspolne["{{DANE}}"] = js_json(dane)
    wspolne["{{ROBOTY}}"] = read(os.path.join(SRC, "roboty.js"))
    for kto in POSTACIE:
        for mina in MINY:
            svg = postac_svg(kto, mina)
            wspolne[f"{{{{SVG_{kto.upper()}_{mina.upper()}}}}}"] = svg
            if mina == "neutral":
                wspolne[f"{{{{SVG_{kto.upper()}}}}}"] = svg
    for ch in chapters:
        p = os.path.join(SRC, ch["id"] + ".html")
        if not os.path.exists(p):
            print(f"UWAGA: brak sceny film/src/{ch['id']}.html. Rozdział {ch['id']} pokaże samo tło, panel i napisy.")
            continue
        text = read(p)
        cues = podstaw(text, wspolne)
        for name, t, vol in parse_sfx(ch, cues):
            sfx_all.append((name, ch["start"] + t, vol))
        hud += parse_hud(ch, cues)
        a, v, d = parse_media(ch, cues)
        audio_all += a
        video_all += v
        ducks += d
        wrap_scene(ch["id"], text, ch, wspolne)
        built.append(ch["id"])
    music_gain = prep_music(chapters, total, sorted(ducks))
    hud.sort(key=lambda e: e["t"])
    markers = sorted(znaczniki(chapters), key=lambda x: x[0])
    switches, mowa = hud_state(chapters, markers, hud, total)
    hud = [e for e in hud if e["k"] != "postac"]
    says = [e for e in hud if e["k"] in ("say", "wtr")]
    achs = [e for e in hud if e["k"] == "ach"]
    kolejny_dymek = {"say": total, "wtr": total}
    for i, e in reversed(list(enumerate(says))):
        e["i"] = i
        e["end"] = fr(max(e["t"], min(kolejny_dymek[e["k"]] - 0.1, e["zmiana"] - 0.1,
                                    e["t"] + max(2.4, 0.9 + 0.36 * len(e["text"].split())))))
        kolejny_dymek[e["k"]] = e["t"]
        if e["k"] == "say":
            sfx_all.append(("beep", e["t"], 0.3))
    for i, e in enumerate(achs):
        e["i"] = i
        sfx_all.append(("fanfara", e["t"] + 0.05, None))
    level_markup, levels = napisy_stale(markers, "poziom", "hud-lvl")
    window_markup, windows = napisy_stale([(0, {"okno": OKNO_START}), *markers], "okno", "bg-title")
    extra = {
        "{{MASCOTS}}": "".join(mascot_svg(kto) for kto in POSTACIE),
        "{{LEVELS}}": level_markup,
        "{{WINDOW_TITLES}}": window_markup,
        "{{WINDOW_CHANGES}}": js_json(windows),
        "{{SAYS}}": "\n".join(
            f'<div class="hud-say hud-say-{e["postac"] if e["k"] == "say" else "wtr"}" id="hud-say-{e["i"]}">'
            + f'<span id="hud-sayt-{e["i"]}">{esc(e["text"])}</span></div>' for e in says),
        "{{ACHS}}": "\n".join(
            f'<div class="hud-ach" id="hud-ach-{e["i"]}">'
            f'<div class="hud-ach-t">{esc(e["title"])}</div><div class="hud-ach-x">+{e["xp"]}</div></div>' for e in achs),
        "{{HUDDATA}}": js_json({"ev": hud, "mowa": mowa, "switches": switches, "levels": levels,
                               "ukryj": [[c["start"], fr(c["start"] + c["dur"])] for c in chapters if c.get("bez_postaci")],
                               "total": total, "postacie": list(POSTACIE), "xpmax": sum(e["xp"] for e in achs) or 1}),
        "{{TOTAL}}": str(total),
        "{{DANE}}": wspolne["{{DANE}}"],
    }
    stub = {"id": "x", "words": [], "dur": total, "start": 0, "lead": 0}
    for cid in ("bg", "hud"):
        wrap_scene(cid, read(os.path.join(SRC, cid + ".html")), dict(stub, id=cid), extra)
    n = build_captions(chapters, total)
    build_index(chapters, total, sfx_all, audio_all, video_all, music_gain, built)
    json.dump([{"id": c["id"], "start": c["start"], "dur": c["dur"], "vo_start": fr(c["start"] + c["lead"])} for c in chapters], open(os.path.join(HERE, "os-czasu.json"), "w"), indent=1)
    print(f"sceny: {', '.join(built)} | napisy: {n} | efekty: {len(sfx_all)} | dymki: {len(says)} | misje: {len(achs)} | cenzura: {'tak' if CENZURA else 'nie'} | długość: {total:.2f}s ({int(total // 60)}:{total % 60:04.1f})")
    for c in chapters:
        print(f"  {c['id']} {c['start']:7.2f} +{c['dur']:.2f}  {c['tytul']}")


if __name__ == "__main__":
    main()
