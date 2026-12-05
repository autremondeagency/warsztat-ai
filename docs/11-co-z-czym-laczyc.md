# Co z czym łączyć: przepisy

Osiem rodzajów wideo i audio, które zrobiliśmy w kilka dni, rozpisanych na składniki. Przy każdej: z czego powstała, kto co robił i na czym się potknęliśmy. Pierwsza jest w tym repozytorium w całości. Pozostałe to opisy do odtworzenia ze swoim asystentem; kod do nich dostaniesz przez zgłoszenie ([10-jak-pytac.md](10-jak-pytac.md)).

Wspólny rdzeń prawie wszystkich: **tekst → głos z czasami słów → sceny w HTML przypięte do słów → render**. Zmienia się to, co leży pod scenami i skąd bierze się tekst.

## 1. Rolka z lektorem i animacją

**Co to jest:** pion 30–60 s, postać w rogu, animacje na słowa, stemple, efekty.

| Składnik | Narzędzie |
|---|---|
| Fakty | Perplexity + Gemini, każde twierdzenie z linkiem |
| Scenariusz | model prowadzący, potem panel trzech modeli w dwóch rundach |
| Głos | ElevenLabs, czasy słów z nagrania |
| Obraz | sceny HTML + GSAP, silnik z `przyklad/` |
| Dźwięk | efekty i podkład z ElevenLabs, uderzenie efektu na słowo |
| Render | HyperFrames |
| Ocena | Gemini ogląda i słucha gotowego pliku |

**Kolejność:** [02-proces-produkcji.md](02-proces-produkcji.md). **Potknięcia:** za dużo tekstu na ekranie, brak „po co”, trzy tury poprawek w jedną noc.

## 2. Rolka z prawdziwymi nagraniami

**Co to jest:** newsy albo komentarz, w którym pod animacją lecą prawdziwe klipy, a tekstu na ekranie jest mało (stemple po 1–3 słowa).

Do rdzenia dochodzi:

1. Research z listą nagrań: adres, właściciel, data, co dokładnie widać. Każde nagranie ogląda model, który przyjmuje wideo, bo tytuł klipu często obiecuje więcej, niż klip pokazuje.
2. Przycięcie poziomego nagrania do pionu: ostry wycinek na rozmytym, przyciemnionym tle. Skrypt `przyklad/narzedzia/przytnij_do_pionu.sh`.
3. Pocięcie klipu na kawałki pod sceny według czasów z `film/os-czasu.json`. Kawałki mają 0,1 s zapasu.
4. W scenie nagranie leży pod animacją (blok `VIDEO`), a nad nim jest mała plakietka z miejscem i datą, podpis źródła i stempel.

**Sztuczki, które zadziałały:** stopklatka z powolnym najazdem jako hook, zwolnienie klipu, żeby dociągnąć do słowa, wykadrowanie cudzego napisu stacji.

**Potknięcia:** zgody na cudze nagrania nie ma i podpis jej nie zastępuje; to, czego w nagraniu nie ma, trzeba albo narysować i powiedzieć o tym w opisie, albo usunąć ze scenariusza.

## 3. Film z awatarem i animacją na wierzchu

**Co to jest:** mówiąca głowa z HeyGen, a na niej nasze napisy, plakietki i wstawki.

| Składnik | Narzędzie |
|---|---|
| Mówiąca głowa | HeyGen: awatar czyta gotowy tekst, wynik to mp4 |
| Czasy słów | transkrypcja z czasami (ElevenLabs Scribe) z dźwięku awatara |
| Pisownia napisów | z pliku z tekstem, nie z transkrypcji |
| Obraz | wideo awatara jako warstwa pod scenami, kadr przesunięty tak, żeby twarz była nad napisami |
| Animacje | przypięte do fraz ze słownika „fraza → scena” |

**Sztuczki:** próbę montażu robi się na atrapie (dowolne wideo i głos systemowy), zanim pójdzie płatne generowanie awatara. Ciszę na początku nagrania awatara podaje się jako przesunięcie, a czasy słów zostają względem oryginału.

**Potknięcia:** po podmianie atrapy na prawdziwe nagranie trzeba obejrzeć pierwszą klatkę i każde zbliżenie, bo twarz wypada w innym miejscu.

## 4. Klip z prawdziwej rozmowy z AI

**Co to jest:** jedna wymiana z czatu jako dymki, czytana głosami, 60–80 s.

Zasady, które trzymają ten format:

- Tekst jest dosłowny, z literówkami. Wolno wycinać (na ekranie zostaje „(…)”), nie wolno dopisywać ani poprawiać. Pilnuje tego kod: budowanie zatrzymuje się, jeśli tekst klipu nie jest wycinkiem źródła.
- Wiadomości kopiuje się z historii rozmów mechanicznie, nie z pamięci.
- Ekran jest odtworzony graficznie, bez zrzutów okna aplikacji.
- Jedyny tekst spoza rozmowy to zapowiedź narratora innym głosem: że rozmowa jest prawdziwa, a głosy i montaż z AI.
- Głosy z biblioteki, bez klonowania kogokolwiek.
- Bez nazw klientów, nazwisk, kwot i osób trzecich. Wątpliwe fragmenty idą na listę do decyzji człowieka.

**Sztuczki:** kolory i kroje pisma w osobnym pliku wyglądu, żeby ten sam klip wyszedł w dwóch stylach; wymiary zapisane w jednym miejscu (pion 1080×1920 na Rolki, 1080×1350 do posta).

## 5. Lekcja ze zrzutami ekranu

**Co to jest:** poziomy poradnik 4–6 minut, krok po kroku, z paskiem „krok 2 z 7”.

- Ekrany aplikacji są odtworzone graficznie na podstawie dokumentacji. Prawdziwe okno pokazywałoby prywatne projekty.
- Każdy fakt o narzędziu ma link do dokumentacji w README lekcji.
- Rozdział o cenach ma datę na planszy.
- Wersja z postacią sprawdzała się dla młodszych w krótkich formach; jako poradnik lepiej przyjmował się spokojny układ ze zrzutami.

## 6. Reklama odcinka w 15 sekund

**Co to jest:** pion 14,8 s: haczyk, treść, wezwanie.

- Trzy kwestie lektora w osobnym projekcie, nie wycinek długiego filmu. Wycinek jednej sceny dostał ocenę „za mało mięsa”.
- Limit długości pilnuje skrypt: za długi tekst kończy budowanie błędem, zamiast przyspieszać lektora.
- Słowo do komentarza stoi w dwóch miejscach, w kwestii lektora i na planszy końcowej. Zmienia się oba.

## 7. Nagranie do słuchania

**Co to jest:** dwudziestominutowy monolog głosem z syntezatora, z tłem.

1. Tekst w pliku, gdzie pusta linia to dłuższa pauza.
2. Podział na części do nagrania; nagrywane od nowa są tylko części, których tekst się zmienił.
3. Kontrolna transkrypcja każdej części.
4. Montaż tnie nagranie w ciszy między zdaniami i dokłada pauzy. Długość ustawia się pauzami, nie tempem mowy.
5. Delikatne tło generuje skrypt i ustawia je dużo ciszej od głosu (około 25 dB), żeby nie zagłuszało mowy.
6. Odsłuch całości przez model, który przyjmuje dźwięk.

**Potknięcia:** tam, gdzie głos zawiesza intonację, długa pauza brzmi jak urwane zdanie. Pomiar cięć (czy tniemy w ciszy) łapie trzaski, których nie widać w tekście.

## 8. Przelot przez model 3D

**Co to jest:** kilka sekund ruchu kamery przez model 3D (wnętrze, budynek, produkt), wstawione do rolki.

- Program SketchUp da się zautomatyzować małym skryptem (pisze go asystent), który po uruchomieniu sam ustawia kamerę, zapisuje kolejne klatki i zamyka program, bez klikania.
- Pracuje się na kopii modelu.
- Klatki składa FFmpeg, klip trafia do bloku `VIDEO`.
- Przelot kończy się w tym samym ujęciu kamery co gotowe wizualizacje, więc ruch przechodzi w obraz nieruchomy bez przeskoku.

## Jak łączyć modele w jednej robocie

Ten sam układ powtarzał się w każdym przepisie:

```text
człowiek ──► prowadzący (decyzje, scenariusz, sceny)
                 │
                 ├──► wyszukiwarka z cytatami + model z siecią   (fakty, równolegle)
                 ├──► wykonawca u innego dostawcy                (skrypty, przeróbki, kontrole)
                 ├──► trzy modele osobno                         (pomysły, potem krytyka)
                 └──► model przyjmujący dźwięk i wideo           (ocena gotowego pliku)
                 │
człowiek ◄── jedna wiadomość: plik, co się zmieniło, decyzje, „niesprawdzone”
```

Trzy rzeczy, które sprawiają, że to działa:

- **Równolegle, nie po kolei.** Research i przeróbka silnika idą naraz. Dwie krytyki scenariusza idą naraz.
- **Wynik do pliku.** Każdy model zapisuje raport w folderze filmu (`zrodla/`). Prowadzący czyta plik, nie streszczenie.
- **Pełny kontekst w zleceniu.** Dosłowny brief, uwagi do poprzednich filmów i opis silnika, a nie dwa zdania.

Gotowe teksty zleceń są w [`szablony/`](../szablony/).

## To repozytorium jako przykład

Powstało tą samą metodą 5 grudnia 2026: prowadzący napisał dokumentację, wykonawca u innego dostawcy wyciągnął czysty silnik z folderu produkcyjnego, ten sam wykonawca w osobnym wątku zrobił „test od zera” (własny film wyłącznie z tej dokumentacji; znalazł 20 rozbieżności), a trzeci model czytał całość pod kątem przecieków, faktów i zrozumiałości. Poprawki z obu recenzji są naniesione. Intro z góry strony tytułowej powstało tak samo: sceny zbudował wykonawca według scenariusza prowadzącego, głos i dźwięki pochodzą z ElevenLabs, a gotowy plik odsłuchał trzeci model.
