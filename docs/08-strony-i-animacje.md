# Strony, które wyglądają lepiej, i animacje na nich

Ten plik jest o stronach internetowych, nie o filmach. Jest krótszy niż reszta, bo to opis praktyki i przeglądu narzędzi, a nie gotowy zestaw kodu. Animacje z silnika filmów (folder `przyklad/`) korzystają z tej samej biblioteki GSAP, więc ruchy podejrzane w scenach da się przenieść na stronę.

## Kolejność pracy, która daje lepsze strony

1. **Tekst przed kodem.** Najpierw nagłówki, akapity i podpisy przycisków, dopiero potem układ. Strona zbudowana na „lorem ipsum” wygląda jak szablon także po podmianie tekstu.
2. **Materiały przed układem.** Zdjęcia, logo i zrzuty ekranu, które naprawdę istnieją. Brak materiału to informacja do zgłoszenia, a nie miejsce na ilustrację z generatora.
3. **Kierunek wybrany świadomie.** Krój pisma, paleta i kompozycja opisane jednym akapitem, zanim powstanie pierwszy element.
4. **Oglądanie w prawdziwej przeglądarce.** Na trzech szerokościach, w tym 375 px. Model, który widzi tylko kod, nie widzi rozjechanego układu.
5. **Pętla: zrzut, krytyka, poprawka.** Zrzut ekranu ocenia inny model albo ten sam ze świeżym kontekstem. Poprawia się to, co widać na zrzucie.
6. **Pomiar przed i po.** Kontrast, wielkość celów dotyku, martwe linki, nagłówki. Uwaga bez pomiaru albo cytatu się nie liczy.

## Po czym poznać stronę „zrobioną przez AI”

Oznaki, na które warto uczulić model (lista nie jest pełna):

- fioletowo-niebieski gradient w tle i na przyciskach,
- rozmyte szklane karty i pastylkowe przyciski w każdym miejscu,
- trzy identyczne karty z ikoną w rzędzie,
- emoji zamiast ikon,
- jeden bezpieczny krój pisma na całej stronie,
- wszystko wyśrodkowane, z tym samym odstępem,
- animacja na każdym elemencie przy przewijaniu.

## Zasady ruchu na stronie

- Animuj `transform` i `opacity`. Inne właściwości przycinają.
- Czasy w interfejsie są krótkie: 100–300 ms. Wejście łagodnie hamuje (ease-out), wyjście przyspiesza (ease-in).
- Jeden mocny ruch na ekran, reszta spokojna. Podskakiwanie i dekoracyjne pętle męczą.
- Szanuj ustawienie systemowe „ogranicz ruch” (`prefers-reduced-motion`).
- W GSAP sprzątaj animacje przy zmianie widoku (`gsap.context`), bo w aplikacjach jednostronicowych zostają podwójne.
- Płynne przewijanie (Lenis) i ScrollTrigger muszą chodzić na jednej pętli czasu. To najczęstszy błąd w animacjach przewijania.

## Narzędzia, które się u nas sprawdzały

Wszystkie były zdjęte 30 listopada 2026 i wracają pojedynczo, pod konkretną stronę.

| Skill | Co daje | Uwaga |
|---|---|---|
| taste-skill ([Leonxlnx/taste-skill](https://github.com/Leonxlnx/taste-skill)) | Pełny przebieg budowy strony: materiały, kierunek, tekst przed kodem, kontrola w przeglądarce na trzech szerokościach, krytyka zrzutów | Najczęściej używany u nas skill do stron (12 użyć). Wymaga Node i przeglądarki |
| gsap-web | Wspólna pętla Lenis i ScrollTrigger, sprzątanie przez `gsap.context`, pułapki dzielenia tekstu, działający szablon | Treść, której model nie odtwarza pewnie z pamięci |
| frontend-design ([anthropics/claude-plugins-official](https://github.com/anthropics/claude-plugins-official)) | Krótka lista typowych „wyglądów AI”, plan kolorów i krojów przed kodem | Lekka wersja bez skryptów |
| impeccable ([pbakaus/impeccable](https://github.com/pbakaus/impeccable)) | Ponad 20 komend do poprawiania istniejącego interfejsu | Przy pierwszym użyciu pobiera i uruchamia program |
| ux-ui-audit | Audyt działającej strony skryptami: kontrast, cele dotyku, fokus, martwe linki | Każde ustalenie ma pomiar |
| vectorlab-ux-skills (motion, anti-slop, typography) | Tokeny czasu animacji, lista wizualnych klisz z poprawkami | Dotyczy interfejsu, nie wideo |

## Wzór: strona, na której ktoś ma coś wybrać

Sprawdzony u nas kilka razy sposób na uzyskanie decyzji od osoby, która nie chce czytać opisów:

- pozycje ponumerowane, przede wszystkim zdjęcia,
- wybiera się trzy miejsca po kolei, a stały pasek na dole pokazuje trzy wybrane,
- jedno pole tekstowe na uwagi,
- przycisk „Skopiuj odpowiedź”, który składa gotowy tekst do wklejenia w wiadomości,
- strona otwiera się z linku bez logowania i bez bazy danych,
- na stronie nie ma opinii autora ani „mojego typu”, żeby nie sterować wyborem,
- druga runda to finałowa trójka z większą liczbą zdjęć i krótkimi odpowiedziami na pytania z pierwszej,
- numerów nie zmienia się po wysłaniu linku,
- kolejne strony tego typu mają ten sam wygląd i mechanikę, żeby nikt nie uczył się ich od nowa.

## Czego tu nie ma

Nie ma tu gotowych szablonów stron ani biblioteki animacji do wklejenia. Jeśli chcesz konkretny efekt, opisz go w zgłoszeniu (patrz [10-jak-pytac.md](10-jak-pytac.md)), a dostaniesz kod.
