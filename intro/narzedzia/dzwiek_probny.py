#!/usr/bin/env python3
"""Generuje zastępcze efekty i muzykę w folderze tego filmu."""
import sys
from pathlib import Path

sys.dont_write_bytecode = True
FILM = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(FILM.parent / "dzwieki"))
import dzwieki
import zastepcze

audio = FILM / "film" / "assets" / "audio" / "probne"
audio.mkdir(parents=True, exist_ok=True)
zastepcze.HERE = audio
dzwieki.OUT = str(audio)
zastepcze.main()
