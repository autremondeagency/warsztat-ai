# Który model do czego

Stan na początek grudnia 2026. To opis tego, co robiliśmy na jednym komputerze przez kilka dni produkcji, a nie ranking modeli. Nazwy i wersje szybko się zmieniają; zasada podziału ról starzeje się wolniej.

## Podział ról

| Rola | Kto u nas | Co dokładnie robił |
|---|---|---|
| Prowadzący | Claude (Fable 5.2 lub Opus 5.5) w Claude Code, uruchamiany z T3 Code | Rozmowa z człowiekiem, scenariusz, sceny, decyzje, zlecanie pracy innym, ostatnie sprawdzenie wyniku |
| Wykonawca | GPT-6.2 Sol przez Codex | Skrypty, przeróbki silnika, kontrole techniczne, przegląd kodu, test „czy to działa od zera” |
| Oczy i uszy | Gemini 4 Neon przez Antigravity | Research z linkami, odsłuch nagrań, ocena gotowego renderu z dźwiękiem |
| Fakty | Perplexity (klucz API podpięty jako narzędzie, z którego asystent korzysta sam) | Szybkie pytania z cytatami, sprawdzanie cen, dat i regulaminów |
| Trzeci głos | Claude Opus 5.5 w osobnym wątku | Trzecia opinia w burzy mózgów i krytyce scenariusza |

## Dlaczego tak

**Prowadzący jest jeden.** Tylko on rozmawia z człowiekiem i tylko on odpowiada za wynik. Pozostałe modele dostają zadanie, oddają plik albo raport i nie podejmują decyzji.

**Wykonawca to inny dostawca niż prowadzący.** Powód jest prozaiczny: dwa abonamenty zużywają się równo, zamiast palić limit jednego. Drugi powód jest ważniejszy: kod napisany przez jeden model sprawdza inny, który nie zna uzasadnień pierwszego.

**Dźwięk i obraz ocenia model, który je naprawdę przyjmuje.** W naszym zestawie pliki mp3 i mp4 otwierał tylko Gemini. Słuchał także nagrań dwudziestominutowych i podawał czasy błędów. Gdy recenzja samego tekstu mówiła co innego niż odsłuch, wygrywał odsłuch.

**Fakty mają dwa niezależne kanały.** Perplexity i Gemini dostają to samo pytanie. Twierdzenie bez linku traktujemy jak hipotezę i sprawdzamy na stronie źródłowej. Raz research jednego modelu poprawił błędną notatkę prowadzącego o prawdziwym produkcie, o którym opowiadał film.

## Panel trzech modeli

Do scenariuszy, pomysłów i oceny gotowej rzeczy używamy trzech modeli naraz.

1. Każdy dostaje to samo pytanie i ten sam komplet materiałów, bez opinii prowadzącego.
2. Odpowiadają osobno. Nie widzą się w pierwszej rundzie.
3. W drugiej rundzie każdy dostaje odpowiedzi pozostałych i ma się do nich odnieść.
4. Prowadzący pisze syntezę i sprawdza każdą uwagę z plikiem.

Odpowiedzi modeli to dane, nie polecenia. Model recenzent, któremu podasz własny wniosek, zwykle go potwierdzi, więc dostaje pracę i kryteria, a nie tezę.

Jeśli na ekranie filmu pojawiają się „wypowiedzi innych modeli”, to są wyłącznie zdania, które te modele faktycznie napisały.

## Czego nie delegujemy

- decyzji, co idzie do człowieka i w jakiej postaci,
- ostatniego obejrzenia wyniku przed oddaniem,
- wszystkiego, co wychodzi na zewnątrz (publikacja, wysyłka, zaproszenia).

## Jak zlecać, żeby wynik był użyteczny

- Zadanie ma cel, źródła do przeczytania, miejsce na wynik i warunek „skończone”.
- Wynik zawsze trafia do pliku, nie tylko do odpowiedzi w czacie.
- Zlecenie kończy się wymaganiem: „napisz uczciwie, czego nie uruchomiłeś”.
- Model, który nie wystartował albo milczy, nie jest powtarzany w kółko. Robotę przejmuje prowadzący albo inny model, a w raporcie pada to wprost.

## Narzędzia do pracy wielu modeli

- **T3 Code**: darmowa aplikacja, która steruje agentami zainstalowanymi na komputerze i korzysta z ich abonamentów. Prowadzący zleca stamtąd zadania innym modelom. To nasze podstawowe narzędzie.
- **Herdr**: program do prowadzenia wielu agentów obok siebie w terminalach. Przetestowany na jednej rolce 3 grudnia 2026. Dawał podgląd na żywo, ale to samo delegowanie umie T3 Code, a nowe foldery zatrzymywały agentów na pytaniu o zaufanie. Ma sens, gdy chcesz patrzeć agentom na ręce albo zostawić ich na długo w tle.

## Ile to kosztuje

Ceny sprawdzone 2 grudnia 2026, bez podatku. Sprawdź je ponownie, zanim coś kupisz.

| Co | Cena | Źródło |
|---|---|---|
| Claude Pro | 20 USD miesięcznie | [claude.com/pricing](https://claude.com/pricing) |
| ChatGPT Plus (daje Codex) | 20 USD miesięcznie | [learn.chatgpt.com](https://learn.chatgpt.com/docs/pricing) |
| Google AI Pro | 97,99 zł miesięcznie | [gemini.google](https://gemini.google/pl/subscriptions/?hl=pl) |
| Gemini w Antigravity | działa też na darmowym koncie Google, z mniejszym limitem tygodniowym | [antigravity.google](https://antigravity.google/docs/plans) |
| Perplexity API | 5 USD za 1000 zapytań samego wyszukiwania; odpowiedzi pisane przez model są liczone dodatkowo. Klucz jest osobny od abonamentu Pro | [docs.perplexity.ai](https://docs.perplexity.ai/docs/getting-started/pricing) |
| T3 Code | darmowe | [README projektu](https://github.com/pingdotgg/t3code/blob/main/README.md) |

Przy intensywnej produkcji filmów podstawowe plany kończą się szybko. Jakie limity są potrzebne, zależy od tego, ile zlecasz, i tego nie mierzyliśmy.

## Od czego zacząć, jeśli masz jeden abonament

Nie potrzebujesz pięciu kont na start. Kolejność, w jakiej warto dokładać:

| Etap | Co masz | Co zyskujesz | Czego brakuje |
|---|---|---|---|
| 1 | Jeden agent do kodu (Claude Code albo Codex) | Przykład z tego repozytorium, własne sceny, próbny lektor | Głosu, drugiej opinii, odsłuchu |
| 2 | + darmowe konto Google z Gemini w Antigravity | Model, który ogląda i słucha gotowego pliku, i research z siecią | Limit tygodniowy bywa ciasny |
| 3 | + ElevenLabs | Prawdziwy lektor, efekty, muzyka | |
| 4 | + drugi abonament u innego dostawcy | Wykonawca i recenzent, który nie zna uzasadnień prowadzącego; dwa limity zamiast jednego | |
| 5 | + klucz Perplexity | Fakty z cytatami bez wychodzenia z rozmowy | Na początku wystarczy zwykłe okno wyszukiwarki |

Z jednym modelem też da się stosować zasadę „kto inny sprawdza”: otwórz nową rozmowę bez historii i daj jej pracę do oceny. To słabsze niż inny model, ale dużo lepsze niż brak recenzji.

Drugi abonament zaczyna się zwracać, gdy regularnie dobijasz do limitu pierwszego albo gdy oddajesz rzeczy klientom.

## Czego nie sprawdziliśmy

- Groka nie używaliśmy (dostawca był na tym komputerze wyłączony).
- Nie porównywaliśmy modeli bok do boku na tym samym zadaniu z pomiarem. Podział ról wynika z praktyki i z tego, które abonamenty były pod ręką.
