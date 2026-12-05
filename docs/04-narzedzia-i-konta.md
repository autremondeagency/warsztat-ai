# Narzędzia i konta

Co trzeba mieć, żeby zrobić film tak jak my, i co z tego jest płatne. Stan na początek grudnia 2026.

## Na komputerze

| Program | Po co | Uwagi |
|---|---|---|
| Node.js | Uruchamia HyperFrames, czyli program, który zamienia strony HTML w film | Wersja w [README](../README.md) |
| Python 3 | Skrypt, który składa film (`build.py`), i narzędzia | Bez dodatkowych bibliotek |
| FFmpeg | Przygotowanie dźwięku, klipów, wycinanie klatek, pomiar głośności | Zainstalowany tak, żeby komendy `ffmpeg` i `ffprobe` działały z dowolnego folderu |
| Agent do kodu | Claude Code, Codex albo inny, który czyta pliki i uruchamia komendy | Film powstaje w rozmowie z agentem, nie w edytorze wideo. Zwykły czat w przeglądarce nie wystarczy |
| GitHub CLI (`gh`), opcjonalnie | Żeby asystent mógł sam czytać i zakładać zgłoszenia w tym repozytorium | Bez niego zgłoszenie wklejasz ręcznie w zakładce Issues |

Pracujemy na Macu. Na Windowsie i Linuksie tego silnika nie uruchamialiśmy; skrypt `hf.sh` nie zadziała wprost w wierszu poleceń Windows.

Najprościej: otwórz ten folder w agencie i napisz „sprawdź, czy mam Node.js, Pythona i FFmpeg, zainstaluj brakujące”. Na Macu agent zrobi to przez Homebrew (darmowy instalator programów; jeśli go nie masz, agent też go zainstaluje, ale poprosi o hasło do komputera).

## Agent a czat

Czat w przeglądarce (ChatGPT, Claude, Gemini) odpowiada tekstem. Agent to ten sam model uruchomiony na Twoim komputerze, z prawem do czytania plików i uruchamiania programów. Instaluje się go osobno i loguje tym samym kontem, na którym masz abonament: Claude Code dla Claude, Codex dla ChatGPT, Antigravity dla Gemini. Aktualne instrukcje instalacji są na stronach tych programów; zmieniają się na tyle często, że ich tu nie przepisujemy. Jak spiąć kilku agentów w jednym oknie: [13-t3-code-w-praktyce.md](13-t3-code-w-praktyce.md).

## HyperFrames

Otwarty program (licencja Apache 2.0, repozytorium [heygen-com/hyperframes](https://github.com/heygen-com/hyperframes)), który otwiera stronę HTML w przeglądarce bez okna, przestawia animację klatka po klatce i zapisuje film. W tym repozytorium jest przypięty do wersji, na której powstały nasze filmy.

Sam HyperFrames nie wie nic o lektorze ani o scenach. Nasz „silnik” to warstwa nad nim: skrypt, który z tekstu lektora, czasów słów i plików scen generuje projekt HyperFrames. Opis w [01-jak-dziala-silnik.md](01-jak-dziala-silnik.md).

## Konta

| Konto | Do czego | Czy konieczne |
|---|---|---|
| Abonament na model prowadzący (u nas Claude) | Rozmowa, scenariusz, sceny | Tak, dowolny agent do kodu |
| Drugi abonament (u nas ChatGPT z Codexem) | Wykonawca i recenzent | Nie, ale wyraźnie poprawia wynik |
| Konto Google (Gemini przez Antigravity) | Research, odsłuch, ocena renderu | Nie; działa też na darmowym koncie z mniejszym limitem |
| ElevenLabs z kluczem API | Lektor, głosy postaci, efekty, muzyka, kontrolna transkrypcja | Do prawdziwego głosu tak. Przykład buduje się bez niego |
| Perplexity z kluczem API | Fakty z cytatami | Nie. Klucz jest osobny od abonamentu Pro i płatny za zużycie |
| HeyGen | Mówiący awatar | Tylko do filmów z awatarem |

Ceny są w [03-modele-do-czego.md](03-modele-do-czego.md).

## T3 Code

Darmowa aplikacja, z której prowadzimy wszystkie rozmowy. Nie ma własnego modelu: steruje agentami zainstalowanymi na komputerze i korzysta z ich abonamentów. Dla filmów ważne są w niej dwie rzeczy: zlecanie zadań innym modelom z jednej rozmowy i lista wątków, do których można wrócić.

Instalacja na Macu: w Terminalu `brew install --cask t3-code` (wymaga Homebrew; inne sposoby są w README projektu) ([README projektu](https://github.com/pingdotgg/t3code/blob/main/README.md), sprawdzone 2 grudnia 2026).

Silnik z tego repozytorium nie wymaga T3 Code. Wystarczy dowolny agent, który umie uruchomić komendy z [README](../README.md).

## Plik reguł dla modeli

`AGENTS.md` w korzeniu projektu czytają Codex, Antigravity i Grok Build. Claude Code czyta go wtedy, gdy w projekcie nie ma pliku `CLAUDE.md` (sprawdzone w dokumentacji 2 grudnia 2026: [Claude](https://code.claude.com/docs/en/memory), [Antigravity](https://antigravity.google/docs/customization-discovery/), [Grok](https://docs.x.ai/build/features/project-rules)). Dlatego trzymamy jeden plik `AGENTS.md` i nie tworzymy `CLAUDE.md`.

## Klucze

- Klucz ElevenLabs znajdziesz w panelu ElevenLabs w ustawieniach dla programistów (API Keys). Identyfikator głosu kopiuje się z listy głosów (menu przy głosie, „Copy voice ID”).
- Oba wpisuje się do pliku `.env` w głównym folderze repozytorium, w dwóch linijkach: `ELEVENLABS_API_KEY=...` i `ELEVENLABS_VOICE_ID=...`. Poproś asystenta, żeby utworzył ten plik, a wartości wpisz sam. Plik `.env` jest wykluczony z wysyłania na GitHuba (jest w `.gitignore`).
- Więcej niż jeden głos: plik `lektor/glosy.json` w folderze filmu (wzór w `glosy.example.json`).
- Klucza nie wkleja się w rozmowie z modelem ani w zgłoszeniu.

## Inne silniki, o których wiemy

- **Remotion**: filmy w React. Dojrzały, z dużą dokumentacją; model potrzebuje do niego zestawu wiedzy, bo myli API. Licencja zależy od wielkości firmy.
- **motlab**: silnik z przeglądarką do zostawiania notatek na klatkach.
- **OpenMotion**: edytor z szablonami, z którego instalacji pochodził nasz HyperFrames.

Nie porównywaliśmy ich z naszym podejściem na tym samym filmie. Zostaliśmy przy HTML z GSAP, bo scena jest zwykłą stroną, którą model pisze bez dodatkowej wiedzy, a człowiek może otworzyć w przeglądarce.
