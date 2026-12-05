#!/usr/bin/env python3
"""Lektor z ElevenLabs: tekst -> mp3 + czasy słów.

Użycie:
  python3 tts.py <id> "<tekst do przeczytania>"         # zapisuje <id>.mp3 i <id>.json
  python3 tts.py --stt <plik.mp3>                        # kontrolna transkrypcja (Scribe)

Klucz jest pobierany ze środowiska lub z .env w korzeniu repozytorium.
Identyfikator głosu podaj w ELEVENLABS_VOICE_ID (środowisko albo .env) albo w glosy.json.
"""
import base64
import json
import os
from pathlib import Path
import sys
import urllib.parse
import urllib.request

HERE = Path(__file__).resolve().parent
# Model głosu. Nasze filmy powstały na eleven_v4 (w naszych próbach ignorował ustawienie speed,
# dlatego tempo robi build.py). Inny model ustawisz zmienną ELEVENLABS_MODEL_ID.
MODEL_ID = "eleven_v4"
SETTINGS = {
    "stability": 0.5,
    "similarity_boost": 0.75,
    "style": 0.0,
    "use_speaker_boost": True,
    "speed": 1.0,
}


def ustawienie(nazwa):
    """Wartość ze środowiska, a gdy jej nie ma, z pliku .env w korzeniu repozytorium."""
    if wartosc := os.environ.get(nazwa, "").strip():
        return wartosc
    path = HERE.parents[1] / ".env"
    if path.is_file():
        for line in path.read_text(encoding="utf-8").splitlines():
            name, sep, value = line.strip().removeprefix("export ").partition("=")
            if sep and name.strip() == nazwa:
                return value.strip().strip('"').strip("'")
    return ""


def api_key():
    if key := ustawienie("ELEVENLABS_API_KEY"):
        return key
    raise SystemExit("Ustaw ELEVENLABS_API_KEY w środowisku lub w pliku .env w korzeniu repozytorium.")


def konfiguracja_glosu(glos):
    path = HERE / "glosy.json"
    try:
        dane = json.loads(path.read_text(encoding="utf-8"))
    except FileNotFoundError:
        dane = {}
    wpis = dane.get(glos, {})
    env = ustawienie("ELEVENLABS_VOICE_ID") if glos == "bot" else ""
    identyfikator = env or wpis.get("voice_id", "")
    if not isinstance(identyfikator, str) or not identyfikator.strip():
        raise SystemExit(f"Brak identyfikatora dla głosu {glos!r}. Uzupełnij lektor/glosy.json według przykładu lub ustaw ELEVENLABS_VOICE_ID dla głosu bot.")
    return identyfikator.strip(), {**SETTINGS, **wpis.get("ustawienia", {})}


def words_from_alignment(al):
    """Znaki z czasami -> słowa z czasami (dzielone po spacjach)."""
    chars = al["characters"]
    starts = al["character_start_times_seconds"]
    ends = al["character_end_times_seconds"]
    words, cur, s, e = [], "", None, None
    for ch, a, b in zip(chars, starts, ends):
        if ch.isspace():
            if cur:
                words.append({"text": cur, "start": round(s, 3), "end": round(e, 3)})
            cur, s, e = "", None, None
        else:
            if s is None:
                s = a
            cur += ch
            e = b
    if cur:
        words.append({"text": cur, "start": round(s, 3), "end": round(e, 3)})
    return words


def tts(clip_id, text, seed=None, *, glos="bot", katalog=HERE):
    identyfikator, ustawienia = konfiguracja_glosu(glos)
    url = (
        "https://api.elevenlabs.io/v1/text-to-speech/"
        + urllib.parse.quote(identyfikator, safe="")
        + "/with-timestamps?output_format=mp3_44100_128"
    )
    body = {"text": text, "model_id": ustawienie("ELEVENLABS_MODEL_ID") or MODEL_ID, "voice_settings": ustawienia}
    if seed is not None:
        body["seed"] = seed
    req = urllib.request.Request(
        url,
        data=json.dumps(body).encode(),
        headers={"xi-api-key": api_key(), "Content-Type": "application/json"},
    )
    try:
        with urllib.request.urlopen(req, timeout=300) as r:
            data = json.loads(r.read())
            cost = r.headers.get("character-cost")
    except urllib.error.HTTPError as err:
        raise SystemExit(f"HTTP {err.code}: {err.read().decode()[:600]}")
    audio = base64.b64decode(data["audio_base64"])
    open(os.path.join(katalog, clip_id + ".mp3"), "wb").write(audio)
    raw = data["alignment"]
    out = {
        "id": clip_id,
        "text": text,
        "words": words_from_alignment(raw),
        "end": raw["character_end_times_seconds"][-1],
    }
    json.dump(out, open(os.path.join(katalog, clip_id + ".json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(f"{clip_id}: {len(text)} znaków, {out['end']:.2f}s, {len(out['words'])} słów, koszt={cost}")


def stt(path):
    boundary = "----lektor" + os.urandom(8).hex()
    audio = open(path, "rb").read()
    parts = []
    for name, val in (("model_id", "scribe_v1"), ("language_code", "pl")):
        parts.append(
            f'--{boundary}\r\nContent-Disposition: form-data; name="{name}"\r\n\r\n{val}\r\n'.encode()
        )
    parts.append(
        (
            f'--{boundary}\r\nContent-Disposition: form-data; name="file"; filename="a.mp3"\r\n'
            "Content-Type: audio/mpeg\r\n\r\n"
        ).encode()
        + audio
        + b"\r\n"
    )
    parts.append(f"--{boundary}--\r\n".encode())
    req = urllib.request.Request(
        "https://api.elevenlabs.io/v1/speech-to-text",
        data=b"".join(parts),
        headers={
            "xi-api-key": api_key(),
            "Content-Type": "multipart/form-data; boundary=" + boundary,
        },
    )
    try:
        with urllib.request.urlopen(req, timeout=300) as r:
            data = json.loads(r.read())
    except urllib.error.HTTPError as err:
        raise SystemExit(f"HTTP {err.code}: {err.read().decode()[:600]}")
    print(data.get("text"))


if __name__ == "__main__":
    if len(sys.argv) >= 3 and sys.argv[1] == "--stt":
        stt(sys.argv[2])
    elif len(sys.argv) >= 3:
        tts(sys.argv[1], sys.argv[2], int(sys.argv[3]) if len(sys.argv) > 3 else None)
    else:
        raise SystemExit(__doc__)
