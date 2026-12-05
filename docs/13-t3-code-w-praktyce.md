# T3 Code w praktyce

T3 Code to darmowa aplikacja, z której prowadzimy wszystkie rozmowy z asystentami. Nie ma własnego modelu: steruje agentami zainstalowanymi na komputerze (Claude Code, Codex, Antigravity z Gemini) i korzysta z abonamentów, które już masz. Ten rozdział opisuje, jak jej używamy. Fakty o samej aplikacji sprawdzaliśmy w jej dokumentacji 2 grudnia 2026; linki są na końcu.

## Czym to się różni od czatu w przeglądarce

Czat w przeglądarce odpowiada tekstem. Agent na komputerze czyta i zapisuje pliki, uruchamia programy, renderuje filmy i sprawdza wynik. Wszystko w tym repozytorium wymaga agenta. Sam czat nie wystarczy.

T3 Code jest oknem na kilku takich agentów naraz. Bez niej każdy agent to osobny program w terminalu.

## Start

1. Zainstaluj T3 Code: pobierz instalator ze strony projektu (t3.codes/download) albo, jeśli używasz Homebrew na Macu, wpisz w Terminalu `brew install --cask t3-code`.
2. Ekran powitalny pokazuje, którzy agenci są gotowi, a przy pozostałych ma przyciski instalacji i logowania. Agentów nie trzeba instalować wcześniej; minimum to jeden.
3. Aplikacja proponuje import projektów i rozmów z ostatnich 30 dni. Według dokumentacji skanuje foldery Claude Code, Codex i Pi.

Logowanie: ChatGPT przez Codex, Gemini przez Antigravity i konto Google, Claude przez Claude Code. Groka nie podpinaliśmy.

## Jak mamy to ustawione

**Jeden projekt, wiele wątków.** Projekt to folder na dysku. Wątek to jedna rozmowa o jednej sprawie: „Rolka o X”, „Poranek, poniedziałek”, „Strona wyboru”. Wątek ma tytuł, do którego da się wrócić po tygodniu.

**Model wybierany na wątek.** Do codziennych spraw tańszy i szybszy, do ciężkiej roboty najmocniejszy. Ten sam plik `AGENTS.md` czytają wszystkie, więc zmiana modelu nie zmienia reguł.

**Lista wątków jako lista zadań.** Wątki dzielą się na przypięte, aktywne, pracujące, odłożone i załatwione. Odkładanie i oznaczanie jako załatwione robi z tego prostą listę spraw.

**Pytanie na boku.** `/btw` pozwala zapytać o coś w trakcie długiej pracy bez przerywania jej.

## Zlecanie pracy innym modelom

To funkcja, z której korzystamy najwięcej. Prowadzący w jednym wątku zleca zadanie innemu modelowi, a ten pracuje w osobnym wątku-dziecku, do którego wchodzi się z karty w rozmowie albo z zakładki agentów w wątku.

- Dziecko dostaje tylko tekst zadania. Nie zna historii rozmowy. Dlatego zlecenie musi być pełne (wzory: [`szablony/zlecenia-dla-modeli.md`](../szablony/zlecenia-dla-modeli.md)).
- Kilka dzieci pracuje naraz. Research i przeróbka kodu idą równolegle.
- Prowadzący nie odpytuje dzieci co minutę. Dostaje powiadomienie, gdy któreś skończy, i w tym czasie robi swoje.
- Wynik dziecko zapisuje do pliku. Prowadzący czyta plik i sam sprawdza to, co ważne.
- Człowiek może otworzyć wątek-dziecko i zobaczyć, co tam się działo.

Ręcznie robi się to, wpisując w wiadomości `@` i nazwę modelu. Przykład: „zleć `@codex` napisanie skryptu, a `@gemini` niech równolegle sprawdzi ceny w sieci i zapisze raport do `zrodla/research.md`”. Jeśli folder projektu ma włączoną historię zmian (Git), można też zaznaczyć kilka modeli naraz (z klawiszem Shift) i wysłać im to samo zadanie, żeby porównać wyniki.

Nasz podział ról w tych zleceniach: Claude prowadzi (decyzje, teksty, układanie pracy), Codex wykonuje (skrypty, przeróbki, testy techniczne), Gemini ogląda i słucha gotowych plików oraz szuka w sieci, Perplexity daje fakty z linkami. Szerzej w [03](03-modele-do-czego.md). Z jednym dostawcą wystarczy drugi wątek bez historii jako niezależny recenzent.

## Zadania cykliczne

Wątek można uruchamiać o stałej porze. U nas tak działają codzienne przeglądy: asystent rano uruchamia się sam, robi swoje według kryteriów zapisanych w pliku i zostawia wynik na stronie.

Komputer musi być wtedy włączony i nieuśpiony, a wątek nie może czekać na ręczne zatwierdzenia.

Trzy rzeczy, które sprawiają, że to działa dłużej niż tydzień:

- kryteria leżą w pliku w projekcie, nie w treści zadania,
- każdy przebieg dopisuje do tego samego miejsca i pomija to, co już było,
- jest lista „na co czekamy” z nazwiskiem albo datą, żeby zadanie nie mieliło w kółko tego samego.

## Podgląd stron i pulpity

Asystent może pokazać w wątku stronę HTML, którą właśnie zrobił. Używamy tego do pulpitów (poranna strona decyzji), porównań wariantów i wykresów. Strona, którą ma zobaczyć ktoś inny, idzie jako osobna, opublikowana strona z linkiem. Udostępnia ją człowiek.

## Narzędzia i konektory

Narzędzia (serwery MCP, czyli wtyczki dające agentowi dostęp do zewnętrznej usługi) dodaje się, prosząc o to agenta. Klucz wpisuje się w prywatnym okienku, nie w rozmowie. Każdy agent ładuje też narzędzia z własnej konfiguracji.

Co mamy podpięte i po co:

| Narzędzie | Po co |
|---|---|
| Perplexity | Fakty z linkami, bez wychodzenia z rozmowy |
| HeyGen | Filmy z awatarem |
| Poczta | Asystent sam sprawdza, kto odpisał (patrz uwaga o prywatności w [12](12-praca-z-ai-na-co-dzien.md)) |

Reszta idzie przez własne skrypty z kluczem dostępu (ElevenLabs do głosu) albo przez darmowe programy na komputerze (FFmpeg do cięcia i łączenia wideo).

### Reguła, skrypt, narzędzie czy skill

Prosta kolejność, zanim zainstalujesz cokolwiek nowego:

1. Chcesz zmienić **zachowanie** asystenta: dopisz jedno zdanie do `AGENTS.md`.
2. Zadanie powtarza się **mechanicznie** (cięcie wideo, wysyłka tekstu do syntezatora): poproś asystenta o krótki skrypt w folderze projektu.
3. Asystent ma w trakcie rozmowy **sięgać do zewnętrznej usługi** (wyszukiwarka, poczta, generator wideo): podepnij narzędzie.
4. Potrzebujesz **wielokrokowej procedury używanej w wielu projektach**: dopiero wtedy skill, jeden naraz, i sprawdź po miesiącu, czy był używany.

Dlaczego w tej kolejności: [07](07-skille-i-wtyczki.md).

## Tryb uprawnień

T3 Code ma cztery tryby: Supervised (agent pyta o komendy i zmiany plików), Auto-accept edits, Auto i Full access (bez pytań). Według dokumentacji nowe wątki startują domyślnie w Full access.

My pracujemy w pełnym dostępie. To przyspiesza pracę i przenosi odpowiedzialność na reguły w `AGENTS.md` (lista „czego nie robisz bez mojego tak”) i na to, że człowiek czyta podsumowanie. Na początek rozsądniejszy jest Supervised: przełącza się go w ustawieniach (Settings → Threads → New threads → Permissions). Zadanie cykliczne w tym trybie stanie i będzie czekać na kliknięcie.

## Czego T3 Code nie robi

- Nie daje modeli. Limity i koszty są takie jak w abonamentach agentów.
- Nie pilnuje jakości. Robią to reguły i recenzje.
- Nie pamięta za asystenta. Pamięć to pliki w projekcie.

## Źródła

- Instalacja, brak własnego modelu, korzystanie z abonamentów: [README](https://github.com/pingdotgg/t3code/blob/main/README.md), [FAQ](https://github.com/pingdotgg/t3code/blob/main/docs/user/faq.md)
- Ekran powitalny i import: [welcome-page.md](https://github.com/pingdotgg/t3code/blob/main/docs/user/welcome-page.md), [install.md](https://github.com/pingdotgg/t3code/blob/main/docs/user/install.md)
- Lista wątków, kilka modeli naraz, `/btw`: [thread-sidebar.md](https://github.com/pingdotgg/t3code/blob/main/docs/user/thread-sidebar.md)
- Zlecanie innemu modelowi: [subagents.md](https://github.com/pingdotgg/t3code/blob/main/docs/user/subagents.md)
- Narzędzia: [tools.md](https://github.com/pingdotgg/t3code/blob/main/docs/user/tools.md)
- Logowanie dostawców: [Codex](https://github.com/pingdotgg/t3code/blob/main/docs/user/providers-codex.md), [Antigravity](https://github.com/pingdotgg/t3code/blob/main/docs/user/providers-antigravity.md), [Claude](https://github.com/pingdotgg/t3code/blob/main/docs/user/providers-claude.md)

- Zadania cykliczne: [project-settings.md](https://github.com/pingdotgg/t3code/blob/main/docs/user/project-settings.md)
- Podgląd stron: [html-renders.md](https://github.com/pingdotgg/t3code/blob/main/docs/user/html-renders.md)
- Tryby uprawnień: [permission-modes.md](https://github.com/pingdotgg/t3code/blob/main/docs/user/permission-modes.md)

Te trzy ostatnie sprawdził w dokumentacji model recenzent 5 grudnia 2026.
