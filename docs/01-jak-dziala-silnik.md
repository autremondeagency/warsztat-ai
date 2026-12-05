# Jak działa silnik

Ten rozdział jest głównie dla Twojego asystenta. Tobie wystarczą pierwsze dwie części („Idea” i „Układ folderu”); resztę asystent przeczyta sam.

Silnik to jeden skrypt, `przyklad/film/build.py`, i kilka plików wspólnych. Zamienia tekst lektora i sceny w HTML na projekt, który HyperFrames renderuje do mp4. Każdy nasz film ma własną kopię tego folderu i tu jest najnowsza, z jedną neutralną postacią zamiast naszych.

## Idea w czterech zdaniach

1. Tekst lektora leży w `lektor/tekst.json`, podzielony na rozdziały.
2. Każdy rozdział ma nagranie i listę słów z czasami (prawdziwe z syntezatora albo próbne, wyliczone).
3. Każdy rozdział ma scenę: plik HTML, w którym animacje są przypięte do słów (`at("słowo")`).
4. `build.py` liczy oś czasu, miksuje dźwięk, generuje napisy i składa wszystko w jeden projekt.

Zmiana tekstu przesuwa obraz, napisy i efekty bez ruszania scen, pod jednym warunkiem: słowa, do których scena się przypina, muszą w tekście zostać. Gdy usuniesz słowo użyte w `at("…")`, budowanie zatrzyma się z komunikatem, którego słowa brakuje.

## Układ folderu filmu

```text
przyklad/
  lektor/
    tekst.json            tekst i rytm (piszesz ręcznie)
    nagraj.py             nagrywa rozdziały na ElevenLabs, zapisuje czasy słów
    tts.py                połączenie z ElevenLabs (klucz i głos ze środowiska)
    glosy.example.json    wzór konfiguracji głosów
  film/
    build.py              silnik; opis składni jest też w komentarzu na górze pliku
    hf.sh                 skrót do HyperFrames z node_modules
    dane.json             teksty wspólne dla scen
    src/
      cNN.html            sceny, jedna na rozdział (piszesz ręcznie)
      kit.js, kit.css     pomocniki animacji i wspólne style
      bg.html, hud.html   tło z oknem oraz panel postaci, dymki i osiągnięcia
      roboty.js           biblioteka pikselowych rysunków do scen
    assets/fonts/         czcionki z licencjami OFL
  narzedzia/
    probny_lektor.py      cisza z wyliczonymi czasami słów (bez klucza)
    klip_testowy.py       generuje wzór testowy do pokazania bloku VIDEO
    sprawdz_tekst.py      lista napisów z czasami; flaguje za długie i za krótkie
dzwieki/
  zastepcze.py            zastępcze efekty i podkład z FFmpeg (bez klucza)
  dzwieki.py              prawdziwe efekty i muzyka z ElevenLabs
```

Pliki tworzone automatycznie przy budowaniu (`film/compositions/`, `film/index.html`, nagrania, dźwięki, mp4) są wykluczone z wysyłania na GitHuba przez plik `.gitignore`. Reguły ignorują też wszystkie pliki mp3 i mp4, więc własne klipy i nagrania, które wkładasz do `assets/wideo` i `assets/audio`, nie trafią do repozytorium. Trzymaj ich kopię osobno.

Rozdział bez pliku sceny nie zatrzymuje budowania: pokaże samo tło, panel i napisy, a skrypt wypisze ostrzeżenie.

## `tekst.json`

Lista rozdziałów. Rozdział wymaga `id` i `tytul`; `id` łączy go ze sceną `film/src/<id>.html` i z nagraniem.

| Pole | Co robi |
|---|---|
| `tekst` | Treść dla lektora |
| `lead` | Ile sekund od początku sceny do pierwszego słowa (domyślnie 0,3) |
| `hold` | Przy rozdziale z tekstem: dodatkowe sekundy po lektorze. Przy pustym tekście: długość sceny. Przy `kwestie`: długość całego rozdziału |
| `pauzy` | `{"Słowo.": 0.3}` wstawia ciszę przed słowem (z jego interpunkcją). `"Słowo.#2"` to drugie wystąpienie. Pierwsze słowo rozdziału nie może mieć pauzy |
| `kwestie` | Kilka krótkich nagrań w jednym rozdziale. Każda ma `id`, `tekst` i `at`: liczba to sekunda sceny, `"+0.35"` to 0,35 s po końcu poprzedniej. Między kwestiami musi zostać co najmniej 0,1 s. `pauzy` i `pik` wpisuje się wtedy przy kwestii, nie przy rozdziale |
| `ogon` | Ile sekund po ostatniej kwestii kończy się rozdział (domyślnie 0,5) |
| `glos`, `postac` | Który głos czyta i która postać „mówi” na ekranie. Głos domyślnie `bot`; postać domyślnie taka jak głos, więc własny głos bez własnej postaci wymaga jawnego `"postac": "bot"` |
| `filtr` | `"srodek"` tłumi głos i dodaje krótkie echo |
| `pik` | Lista słów do wypikania. `CENZURA=0 python3 film/build.py` buduje wersję bez pikania |
| `poziom`, `okno` | Zmieniają napis w panelu i tytuł okna od tego rozdziału albo od tej kwestii |
| `bez_napisow`, `bez_postaci`, `pomin` | Wyłączają napisy lektora, panel postaci albo cały rozdział |

### Ile trwa rozdział

- Z lektorem: `lead` + nagranie podzielone przez `TEMPO` + suma `pauzy` + 0,28 s + `hold`.
- Bez tekstu: `hold`.
- Z `kwestie`: liczbowe `hold` albo koniec ostatniej kwestii + `ogon`. `lead` nie jest wtedy używany.
- Ostatni rozdział filmu dostaje dodatkowe 1,2 s.

Dokładne czasy wypisuje `build.py` po każdym uruchomieniu i zapisuje w `film/os-czasu.json`.

Stałe na górze `build.py`, które zmienia się najczęściej: `TEMPO` (przyspieszenie lektora w montażu), `MUZYKA` (podkłady i ich głośność), `TYTUL`, `OKNO_START`, `VO_LUFS`.

## Scena

Scena to fragment HTML z najwyżej jednym blokiem `<style>` i jednym `<script>`. Na górze mogą stać bloki w komentarzach, po jednym wpisie na linię. Działająca para, rozdział i jego scena:

```json
{ "id": "c01", "tytul": "Słowa", "tekst": "Obraz rusza na słowo. Pauza zmienia rytm.", "pauzy": {"Pauza": 0.7} }
```

```html
<!--SFX
click-a @ at(rusza) v=0.2
whoosh-c @ at(Pauza)
-->
<!--HUD
face @ at(rusza) : wow
say @ at(rytm) : happy : Trafione.
-->
<div class="ln" id="c01-linia">Obraz rusza na słowo.</div>
<div class="nstamp" id="c01-stempel">RYTM</div>
<script>
  IN("#c01-linia", at("Obraz"));
  SLAM("#c01-stempel", at("rytm") + 0.1);
</script>
```

Czas w bloku to liczba sekund, wyrażenie z `DUR` (długość sceny) albo `at(słowo)+0.1`; drugie wystąpienie to `at(słowo, 2)`. W skrypcie słowo podaje się w cudzysłowie: `at("słowo")`.

Jak `at` szuka słowa: rozróżnia wielkie i małe litery, pomija interpunkcję na brzegach (w tekście „Pauza.” znajdziesz przez `at("Pauza")`), a z gwiazdką (`at("Pau*")`) dopasowuje początek. Gdy słowa nie ma, budowanie zatrzymuje się z błędem.

Tam, gdzie lektor nic nie mówi (rozdział z samym `hold`, wejście przed pierwszym słowem, zejście przy końcu sceny), podaje się sekundy albo `DUR`.

| Blok | Wpis | Co robi |
|---|---|---|
| `SFX` | `nazwa @ czas [v=głośność]` | Efekt z `dzwieki/`; silnik przesuwa plik tak, żeby uderzenie efektu wypadło w podanym czasie (z dokładnością do klatki). Bez `v` głośność bierze się ze słownika `GLOSNOSC` w `build.py` |
| `HUD` | `say @ czas : mina : tekst` | Dymek postaci. Sam dodaje krótki dźwięk |
| | `face @ czas : mina` | Zmiana miny |
| | `ach @ czas : tytuł : xp` | Plakietka osiągnięcia. Sama dodaje fanfarę |
| | `postac @ czas : klucz` | Zmiana postaci w panelu |
| | `wtr @ czas : tekst` | Wtrącenie: drugi dymek w innym stylu, niezależny od głównego |
| `AUDIO` | `plik @ czas [v=głośność]` | Dodatkowy plik z `assets/audio` |
| `VIDEO` | `plik @ czas : x,y,szer,wys : długość` | Klip z `assets/wideo` pod sceną, bez dźwięku. Wnętrze okna: `39,343,1002,766`; pełny kadr: `0,0,1080,1920`. Przykład używa prostego `wzor.mp4 @ 0 : … : DUR`. Gdy klipy idą scena po scenie, daj `@ -0.04` i długość o 0,1 s większą, bo inaczej na styku mignie tło |
| `DUCK` | `od : do` | Wyciszenie podkładu do zera w tym przedziale, z łagodnym zejściem i powrotem. Działa tylko tam, gdzie je wpiszesz; pod lektorem podkład gra ze stałą głośnością z `MUZYKA` |

W scenie czytany jest tylko pierwszy blok danej nazwy, więc wszystkie wpisy jednego typu trzymaj razem.

Miny: `neutral`, `happy`, `smug`, `wow`, `flat`, `wink`.

## Pomocniki z `kit.js`

Wszystkie dopisują ruch do jednej osi czasu GSAP (`tl`).

| Pomocnik | Co robi |
|---|---|
| `at(słowo, n)` | Sekunda sceny, w której lektor zaczyna n-te wystąpienie słowa. Dopasowanie dokładne; `"sło*"` szuka po początku |
| `LN(sel, t, {x, d, st})` | Wiersz wsuwa się z lewej, jak wypisany przez program |
| `IN(sel, t, {x, y, s, d, ease, st})` | Element pojawia się z przesunięcia albo skali |
| `POP(sel, t, {from, d, st})` | Skokowe powiększenie w czterech krokach |
| `OUT(sel, t, {d, st})` | Wygaszenie |
| `TO(sel, t, vars)` | Dowolna zmiana GSAP w podanym czasie |
| `TYPE(sel, t, d)` | Pisanie litera po literze, do jednej linii |
| `TYPEW(sel, t, d)` | Pisanie tekstu, który się zawija |
| `NAPISY(sel, [[tekst, t], …])` | Zmieniający się napis w jednym miejscu (licznik, procenty) |
| `SLAM(sel, t, {from, r0, r})` | Stempel: wpada z dużej skali i się trzęsie. Skala i obrót do ustawienia, czasy stałe |
| `FLASH(t, {v, d})` | Błysk przy cięciu (wymaga elementu `.nflash` w scenie) |
| `CHIP(sel, t, {x})` | Plakietka wjeżdża z lewej, czas stały |
| `ZOOM(sel, t, d, {od, do})` | Powolne zbliżenie elementu sceny. Klipu z bloku `VIDEO` nie dosięga, bo leży poza sceną |
| `GLITCH(sel, t)`, `SWAP(z, na, t)` | Zakłócenie i wymiana całego ekranu |

W opcjach `d` to długość, a `st` to odstęp między kolejnymi elementami. Zmienne dostępne w scenie: `R` (korzeń sceny), `q` i `qa` (wyszukiwanie w scenie), `VO` (słowa z czasami), `LEAD`, `DUR`, `DANE` (zawartość `dane.json`).

`roboty.js` dodaje pikselowe rysunki: `ROBOT`, `LUDZIK`, `OGIEN` i ich ruchy (`RB_WALK`, `RB_SHATTER`, `RB_TWITCH`, `LU_RUN`). Do sceny wstawia je `{{ROBOTY}}`.

## Klasy z `kit.css`

| Klasy | Do czego |
|---|---|
| `.sc`, `.scr`, `.full`, `.abs` | Płótno sceny (cały kadr), wnętrze okna z marginesem, całe wnętrze okna, pozycja bezwzględna |
| `.ln`, `.ln.sm`, `.ln.wrap` | Wiersz tekstu, mniejszy, zawijany |
| `.g`, `.d`, `.a`, `.c`, `.v`, `.cy` | Kolory: zielony, zgaszony, bursztynowy, różowy, fioletowy, niebieski. **Nie używaj tych nazw na własne elementy** |
| `.big`, `.mid`, `.h1`, `.h2`, `.px`, `.mono` | Rozmiary i kroje |
| `.stamp`, `.nstamp` (+ `.zielony`, `.czerwony`) | Stemple |
| `.chip`, `.nchip`, `.nkred` | Plakietki i podpis źródła |
| `.card`, `.boxx`, `.tagx` | Karta, ramka, etykieta |
| `.nflash`, `.nskan` | Błysk i linie skanowania |

## Wstawki w scenach

- `{{DANE}}`: cały `dane.json`; `{{KLUCZ}}`: wartość tekstowa jednego klucza. W `dane.json` klucz może być pisany małymi literami (`"tytul"`), we wstawce zawsze wielkimi (`{{TYTUL}}`).
- `{{ROBOTY}}`: biblioteka rysunków.
- `{{SVG_BOT}}`, `{{SVG_BOT_HAPPY}}`, `{{SVG_BOT_WOW}}` i pozostałe miny: portret postaci do użycia w scenie.

## Własna postać

Postać to rysunek w siatce 24×30 znaków w słowniku `POSTACIE` w `build.py`: wiersze znaków, paleta kolorów, miejsce oczu i ust. Miny i ruch ust silnik dorysowuje sam. Druga postać dostaje własny klucz, a rozdział wskazuje ją polem `postac`.

Osobny głos dopisuje się w `lektor/glosy.json` pod własnym kluczem i wskazuje polem `glos`. Zmienna `ELEVENLABS_VOICE_ID` dotyczy tylko głosu `bot` i ma pierwszeństwo przed plikiem. Przykład rozdziału czytanego drugim głosem przy tej samej postaci: `{"id": "c02", "tytul": "…", "tekst": "…", "glos": "lektorka", "postac": "bot"}`.

## Własny wygląd zamiast naszego

Przykład ma nocne tło, okno jak w programie, pikselowego robota i słupki głosu. Żeby film wyglądał jak Twoja marka, zmienia się sześć miejsc:

| Co | Gdzie |
|---|---|
| Kolory i kroje pisma | zmienne na górze `film/src/kit.css` i pliki w `film/assets/fonts/` (z `fonts.css`) |
| Tło, okno, linie skanowania | `film/src/bg.html` |
| Panel postaci, dymki, pasek osiągnięć | `film/src/hud.html`; cały panel wyłącza pole `bez_postaci` w rozdziale |
| Postać | słownik `POSTACIE` w `build.py` (patrz wyżej) |
| Słupki głosu | końcówka `film/src/kit.js` |
| Wygląd napisów lektora | funkcja `build_captions` w `build.py` |

Najprościej powiedzieć asystentowi: „zmień wygląd na jasny, bez robota i bez okna, kolory i krój z mojej strony <adres>” i obejrzeć klatki. Intro tego repozytorium ([`intro/`](../intro/)) jest przykładem takiej przeróbki: ten sam silnik, inna oprawa.

Sceny „biznesowe” (zdjęcie produktu, zrzut ekranu, liczba, wykres) to zwykły HTML: obrazek wstawiasz znacznikiem `<img>` (plik kładziesz w `film/assets/img/`, w scenie podajesz `assets/img/nazwa.jpg`), liczbę robisz pomocnikiem `NAPISY`, a wykres jako kilka prostokątów animowanych przez `TO`. W przykładzie ich nie ma; poproś o nie asystenta albo zapytaj przez zgłoszenie.

## Napisy lektora

Silnik sam dzieli tekst lektora na grupy do czterech słów i stara się, żeby każda stała około 1,6 sekundy. To cel, nie gwarancja: napis kończy się przed następnym i przed końcem sceny, więc przy szybkiej mowie bywa krótszy. Poprawia się to rytmem tekstu, polem `pauzy` albo dłuższym `hold`. Rozdział z `bez_napisow` ich nie ma.

`narzedzia/sprawdz_tekst.py` flaguje tylko napisy ze scen i z panelu (więcej niż 4 słowa albo krócej niż 1,5 s w jednym napisie). Napisy lektora wypisuje informacyjnie, bez flag, i nie sumuje słów z kilku napisów widocznych naraz. „0 flag” nie zastępuje obejrzenia renderu. Reguły podziału są w funkcji `caption_groups` w `build.py`.

## Co sprawdziliśmy w tej wersji, a czego nie

Sprawdzone 5 grudnia 2026 na Macu (procesor Apple, Node 26, Python 3, FFmpeg 8) na czystej kopii repozytorium:

- przykład buduje się i renderuje bez żadnego klucza: 1080×1920, 30 kl./s, około 30 s, z dźwiękiem,
- przykład i intro budują się i renderują z prawdziwym głosem z ElevenLabs (model `eleven_v4`),
- kontrola napisów zgłasza 0 flag,
- drugi film (trzy sceny, około 17 s) zrobił od zera inny model, korzystając tylko z tej dokumentacji,
- jeden efekt dźwiękowy wygenerowany przez `dzwieki/dzwieki.py` na prawdziwym koncie.

Niesprawdzone w tej czystej wersji (działały w naszych filmach na wcześniejszych kopiach silnika):

- druga postać i drugi głos w gotowym renderze,
- pikanie, zmiana tytułu okna i poziomu, dwa podkłady po sobie,
- pomocniki `GLITCH`, `SWAP`, `ZOOM` i wpis `wtr`,
- generowanie muzyki przez `dzwieki/dzwieki.py` po przeniesieniu (efekty: sprawdzony jeden),
- Windows i Linux.

## Inne formaty

Silnik w tym repozytorium składa pion 1080×1920. Poziome lekcje ze zrzutami ekranu i klipy w proporcji 4:5 robiliśmy na wcześniejszych odmianach tego samego skryptu; nie ma ich tutaj. Wymiary są w stałych `W`, `H` na górze `build.py`, ale pion jest wpisany w wielu miejscach: tło i okno w `bg.html`, panel postaci w `hud.html`, wymiary w `kit.css`, pozycja słupków głosu w `kit.js`, pozycja napisów lektora w `build.py` i współrzędne w scenach. Zmiana formatu to przerysowanie tych miejsc, a nie zmiana dwóch liczb.
