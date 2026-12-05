# Od zamówienia do gotowego filmu

Tak powstawały nasze rolki i lekcje między 2 a 5 grudnia 2026. Kolejność jest ważniejsza niż narzędzia: większość poprawek, które robiliśmy po nocach, brała się z pominięcia któregoś kroku.

## 1. Zapisz zamówienie słowo w słowo

Pierwszy plik w folderze filmu to `zrodla/brief.md` z dosłownym tekstem tego, co powiedział zamawiający, razem z literówkami. Streszczenie gubi szczegóły, a potem nie da się sprawdzić, czy film spełnia zamówienie.

Obok zapisuj osobno, co jest decyzją człowieka, a co odczytem modelu. Model, który sam coś dopowiedział i po tygodniu traktuje to jak ustalenie, jest najczęstszym źródłem błędów.

## 2. Zbierz fakty ze źródłami

Zanim powstanie zdanie scenariusza, każda liczba, cena, data i nazwa ma mieć link. Robimy to dwoma kanałami naraz: wyszukiwarką z cytatami (Perplexity) i drugim modelem z dostępem do sieci (Gemini). Odpowiedź bez linku nie jest faktem.

W README filmu lądują dwie sekcje:

- **Skąd są fakty**: lista twierdzeń z linkami i datą sprawdzenia.
- **Czego ten film nie pokazuje wprost**: wszystko, co zostało odtworzone, narysowane albo zmontowane inaczej, niż wyglądało naprawdę.

Ceny i promocje dostają na ekranie datę. Przed późniejszą publikacją sprawdza się je od nowa.

## 3. Napisz tekst lektora

Cały tekst mówiony leży w jednym pliku, `lektor/tekst.json`, podzielony na rozdziały. Jeden rozdział to jedna scena.

Liczby, które się u nas sprawdziły:

- Lektor czyta około 2,2 słowa na sekundę. 220 słów to prawie dwie minuty filmu.
- Rolka 35 sekund to mniej więcej 80 słów. Pierwsza wersja zawsze wychodziła za długa.
- Hook pada w pierwszych trzech sekundach i jest konkretny: liczba, pytanie albo sytuacja z wynikiem, którego widz jeszcze nie zna.
- Film mówi, po co coś powstało, a dopiero potem co to jest. Wersja bez tego dostała uwagę „super, ale bez kontekstu jest dziwne”.
- Bez wątków, które obcy widz musi zgadywać (imiona, wcześniejsze odcinki, żarty środowiskowe).

## 4. Daj tekst trzem modelom, w rundach

Ten sam tekst dostają trzy różne modele (u nas Claude Opus, GPT przez Codex i Gemini), każdy osobno i bez naszego uzasadnienia.

- **Runda 1, pomysły.** Każdy model dostaje pełny kontekst: dosłowny brief, uwagi do poprzednich filmów, opis postaci i silnika. Streszczenie daje gorsze pomysły.
- **Runda 2, krytyka.** Modele dostają złożony scenariusz i mają go zepsuć: co jest niejasne, gdzie widz odpadnie, co jest nieprawdą.
- **Runda 3, ocena renderu.** Po montażu gotowy plik ogląda i słucha model, który naprawdę przyjmuje wideo i dźwięk (u nas Gemini).

Każdą uwagę sprawdza się z plikiem. Trafną wdraża się od razu, nietrafną odrzuca z jednym zdaniem powodu. Lista uwag bez poprawek nie jest wynikiem.

## 5. Zbuduj obraz na próbnym lektorze

`narzedzia/probny_lektor.py` tworzy ciszę z wyliczonymi czasami słów. Dzięki temu sceny da się składać i oglądać, zanim pójdzie pierwszy płatny znak w syntezatorze. Prawdziwe nagranie robi się dopiero, gdy tekst przestał się zmieniać.

Sceny są stronami HTML z animacją GSAP. Momenty animacji przypina się do słów lektora (`at("słowo")`), więc po zmianie tekstu albo głosu obraz przesuwa się sam.

Zasady tekstu na ekranie (z uwag po obejrzeniu, nie z teorii):

- najwyżej 3–4 słowa naraz,
- każdy napis stoi co najmniej 1,5 sekundy,
- wszystko, co trzeba przeczytać, mieści się w bezpiecznej strefie Rolek i TikToka: x 120–880, y 290–1250 w kadrze 1080×1920 (poza nią interfejs aplikacji zasłania obraz),
- `narzedzia/sprawdz_tekst.py` wypisuje napisy z czasami i zaznacza te, które łamią dwie pierwsze zasady.

## 6. Nagraj głos i sprawdź go transkrypcją

Model piszący kod nie słyszy. Dlatego:

- próbki głosów do wyboru idą do człowieka wcześnie, przed nagraniem całości,
- każde nagranie przechodzi kontrolną transkrypcję (`nagraj.py --stt`), która łapie przekręcone i połknięte słowa,
- gotowy miks słucha model, który przyjmuje dźwięk.

Szczegóły w [05-glos-dzwiek-muzyka.md](05-glos-dzwiek-muzyka.md).

## 7. Zrenderuj i obejrzyj gotowy plik

Dowodem jest plik mp4, a nie brak błędów przy budowaniu. Po renderze:

- wytnij klatki z każdej sceny i obejrzyj je (puste i czarne klatki zdarzają się tylko w niektórych przebiegach),
- sprawdź parametry pliku: długość, rozdzielczość, liczbę klatek, obecność dźwięku,
- zmierz głośność w FFmpeg (cel: średnia około −16 LUFS, szczyt poniżej −1 dBTP; objaśnienie w [05](05-glos-dzwiek-muzyka.md)),
- po każdej poprawce obejrzyj zmienione miejsce ponownie.

## 8. Oddaj raz, w jednej wiadomości

- jeden link albo jedna ścieżka do całości,
- dwa, trzy zdania: co to jest i co się zmieniło od poprzedniej wersji,
- decyzje, które należą do człowieka, najwyżej trzy, każda z rekomendacją,
- lista „niesprawdzone” z powodem.

Bez dziennika pracy i bez meldunków w trakcie. Pełna lista warunków „gotowe” jest w [09-bramki-jakosci.md](09-bramki-jakosci.md).

## 9. Ustal limit tur poprawek

Jedna z naszych rolek urosła z 1:49 do 2:31 i przeszła trzy tury poprawek w jedną noc. Od tamtej pory na starcie filmu proponujemy dwie tury: po pierwszym montażu i przed publikacją. Model ma też mówić własne zdanie przed zrobieniem zmiany, także „to pogorszy film”, a robić ją dopiero po „mimo to”.

Wersje dostają numery w nazwie pliku (`-v1`, `-v2`). Stare trafiają do folderu `stare-nie-publikowac/`.

## 10. Jeden dopracowany materiał naraz

Najpierw jeden odcinek do końca, publikacja, wnioski, dopiero potem następny. Serie robione hurtem powielały ten sam błąd w każdym odcinku.

To samo dotyczy platform. Ta sama treść w innym miejscu wymaga innej formy: postać z kreskówki działała nam w krótkich formach dla młodszych, a poradnik lepiej przyjmował się w spokojnym układzie ze zrzutami ekranu. Zamiast ciąć jedną scenę z długiego filmu na pion, lepiej złożyć osobną reklamę całego odcinka w 15 sekund.
