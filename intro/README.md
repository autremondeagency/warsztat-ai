# Intro repozytorium

Pion 1080×1920, 30 kl./s, 57,6 s. Wersja 1 z 5 grudnia 2026. To film ze strony tytułowej: pełniejszy przykład niż `przyklad/`, z prawdziwym głosem i dźwiękami.

| Plik | Co to jest |
|---|---|
| `filmy-z-kodu-intro.mp4` | gotowy film (jedyny plik mp4 trzymany w repozytorium) |
| `lektor/tekst.json` | osiem rozdziałów, 79 słów |
| `film/src/c00.html`–`c07.html` | sceny przypięte do słów |
| `film/src/kit.js`, `kit.css` | kopia silnika z inną oprawą i trzema dodatkowymi pomocnikami: `FADE`, `DIM`, `PULSE` |
| `zrodla/brief.md` | pierwsze zlecenie, które dostał model wykonawca (jeszcze z 11 rozdziałami i starą planszą końcową) |

## Układ

1. **c00** Okno programu do montażu dostaje stempel i ustępuje tytułowi.
2. **c01** Linijka tekstu lektora, linijka sceny, potem napis podświetlany słowo po słowie.
3. **c02** Trzy karty: silnik, przykład, 14 rozdziałów.
4. **c03** Trzy role: prowadzi, wykonuje, słucha i ogląda.
5. **c04** Licznik spada z 822 do zera.
6. **c05** Trzy wpadki wypisane i odhaczone.
7. **c06** Trzy kroki: pobierz, otwórz asystenta, powiedz, czego chcesz.
8. **c07** Pytanie leci od jednego AI do drugiego; plansza końcowa.

## Jak powstał

1. Prowadzący napisał tekst lektora i kierunek scen (`zrodla/brief.md`).
2. Model wykonawca u innego dostawcy zbudował sceny na próbnym lektorze i zastępczych dźwiękach, obejrzał 16 klatek i poprawił to, co źle wyglądało.
3. Prowadzący nagrał głos na ElevenLabs (224 kredyty), sprawdził go transkrypcją (zgodna słowo w słowo), podłożył prawdziwe efekty i podkład i zrenderował film. Obraz nie wymagał zmian, bo wszystko było przypięte do słów.
4. Model przyjmujący wideo i dźwięk obejrzał i odsłuchał render (66 s) i oddał dziesięć uwag z sekundami.
5. Po uwagach: film krótszy o 9 s (martwe przerwy), napis zgodny z lektorem („słucha i ogląda”), listy, które nie znikają, podpisy pod krokami, inne miny postaci, cichsze stukanie klawiatury, okno od pierwszej klatki, plansza końcowa bez powtórki tytułu.

## Skąd są fakty

- 14 rozdziałów: [spis w README](../README.md).
- 822 skille i zero włączonych: [docs/07](../docs/07-skille-i-wtyczki.md).
- Trzy wpadki: [docs/06](../docs/06-pulapki.md).

## Jak zbudować

Z głównego folderu repozytorium: `npm install` i `python3 dzwieki/zastepcze.py`. Potem w `intro/`:

```sh
./film/hf.sh browser ensure
python3 narzedzia/probny_lektor.py
python3 film/build.py
python3 narzedzia/sprawdz_tekst.py
./film/hf.sh render film -o "$PWD/proba.mp4" -w 2
```

Bez kluczy wyjdzie wersja z ciszą zamiast lektora i z syntetycznymi dźwiękami. Obraz będzie ten sam, czasy trochę inne, bo próbny lektor „mówi” w innym tempie.

## Decyzje modelu, niepotwierdzone przez autora

- tekst lektora i kolejność scen,
- ciemna oprawa, tempo ×1,14, długości pauz,
- dobór głosu lektora,
- napis na planszy końcowej.

## Niesprawdzone

- Po poprawkach z punktu 5 filmu nikt już nie odsłuchał. Sprawdzone są klatki, kontrola napisów (0 flag) i pomiar głośności (−17,5 LUFS, szczyt −1,2 dBTP).
- Uwagi o głośniejszym „twoje AI” i cichym podkładzie pod planszą końcową zostały bez zmian.
- Film nie był oglądany na telefonie.
