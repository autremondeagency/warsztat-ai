# Skille i wtyczki: co mieliśmy, czego używaliśmy, co zostało

„Skill” to plik z instrukcją, który dokłada się agentowi, żeby powtarzalnie robił konkretny typ zadań po Twojemu. „Wtyczka” to paczka skilli, czasem z dodatkowymi narzędziami. To nie to samo co GPT-sy albo rozszerzenia w przeglądarce.

Krótka odpowiedź: filmy z tego repozytorium powstały **bez żadnego skilla i bez żadnej wtyczki**. Dłuższa odpowiedź jest poniżej i jest ważniejsza niż lista nazw.

## Historia w trzech liczbach

- **822** pozycje były zainstalowane na jednym komputerze pod koniec listopada 2026: 223 samodzielne skille i zawartość 68 wtyczek.
- **18** z nich zostało użytych pięć razy lub więcej. Dwa i więcej użyć miało 46 pozycji. Liczby pochodzą z licznika użycia Claude Code, a w tych 18 jest jeszcze kilka skilli wbudowanych w program.
- **0** jest włączonych od 30 listopada 2026. Tego dnia wszystko zostało zdjęte, a projekt zaczął od jednego pliku z regułami.

Powód zdjęcia: opis każdego skilla zajmuje miejsce w kontekście modelu w każdej rozmowie, duble dawały sprzeczne instrukcje, a część wtyczek robiła rzeczy, o które nikt nie prosił (pobieranie programów, dopisywanie się do ustawień, wysyłanie treści do cudzych usług).

Przed zdjęciem dziewięciu recenzentów (agentów AI) przeczytało całość. Werdykt: 152 zostawić, 182 trzymać w rezerwie, 488 usunąć. Recenzenci nie uruchamiali skryptów i nie każdy plik przeczytali do końca, więc traktuj te werdykty jako wskazówkę, a nie test.

## Poziom 1: na czym pracujemy dziś

| Co | Do czego | Dlaczego to, a nie skill |
|---|---|---|
| Plik `AGENTS.md` w projekcie | Stałe reguły pracy, czytane przez Claude, Codex i Gemini | Jeden plik, który widzą wszystkie modele. Reguła dopisana po wpadce działa od następnej rozmowy |
| Pamięć modelu w plikach | Decyzje człowieka, uwagi po obejrzeniu, pułapki | Model po tygodniu wie, co zostało ustalone, a co sam dopowiedział |
| README w folderze każdego filmu | Komendy, źródła faktów, lista „czego film nie pokazuje” | Następna rozmowa zaczyna od stanu faktycznego |
| Perplexity (narzędzie MCP) | Fakty z cytatami | Odpowiedź przychodzi z linkami |
| HyperFrames | Render filmu z HTML | Otwarty program, instaluje się z npm |
| ElevenLabs (własne skrypty z kluczem API) | Głos, efekty, muzyka, kontrolna transkrypcja | Skrypt w repozytorium filmu robi dokładnie to, czego potrzebuje film |
| HeyGen (narzędzie MCP) | Mówiący awatar | Używane tylko do filmów z awatarem |
| Skille wbudowane w Claude Code | Strony-artefakty do pokazania komuś, wykresy, zadania cykliczne | Są w programie, nie trzeba ich instalować |

Wniosek, który nas zaskoczył: przy filmach więcej dał własny silnik z opisem w komentarzu na górze pliku niż gotowe skille do wideo. Skill opisuje ogólną metodę, a nam była potrzebna pamięć tego, co już raz nie zadziałało.

## Poziom 2: czego faktycznie używaliśmy przed zdjęciem

Najczęściej wywoływane pozycje (licznik do 30 listopada 2026), bez wbudowanych:

| Skill | Użycia | Co robi | Źródło |
|---|---|---|---|
| bramka sensu (własny) | 26 | Pięć linijek przed budową czegoś nowego | opis w [09-bramki-jakosci.md](09-bramki-jakosci.md) |
| ponytail | 26 | Hamuje nadbudowę kodu pisanego przez agenta: „czy to musi istnieć”, grep wywołań przed poprawką, jeden test na nietrywialną logikę | [DietrichGebert/ponytail](https://github.com/DietrichGebert/ponytail) |
| taste-skill | 12 | Budowa strony z inspekcją w prawdziwej przeglądarce i krytyką zrzutów | [Leonxlnx/taste-skill](https://github.com/Leonxlnx/taste-skill) |
| superpowers: brainstorming | 11 | Ustalanie, czego naprawdę chce zamawiający: jedno pytanie naraz, 2–3 podejścia do wyboru | wtyczka superpowers (adresu repozytorium nie mamy w notatkach) |
| kontrola przed oddaniem (własny) | 9 | Siedem warunków „gotowe” | opis w [09-bramki-jakosci.md](09-bramki-jakosci.md) |
| humanizer | 6 | Usuwa z tekstu ślady pisania przez AI, ma zakaz dopisywania faktów. Listy słów są angielskie; po polsku działają głównie wzorce budowy zdań | [blader/humanizer](https://github.com/blader/humanizer) |
| reels-script | 6 | Scenariusz krótkiego wideo: ujęcie, napis, tekst mówiony, dźwięk, czas; wersja bez dźwięku pisana pierwsza | wtyczka social-media-skills |
| impeccable | 5 | Komendy do poprawiania istniejącego interfejsu. Przy pierwszym użyciu pobiera program z GitHuba | [pbakaus/impeccable](https://github.com/pbakaus/impeccable) |
| debata modeli (własny) | 5 | Dwa inne modele oceniają tę samą rzecz w dwóch rundach | opis w [03-modele-do-czego.md](03-modele-do-czego.md) |
| higgsfield-generate | 5 | Dobór modelu do generowania obrazu i wideo. Nazwy modeli wpisane na sztywno, mogą być nieaktualne | skill dostawcy Higgsfield |
| frontend-design | 4 | Krótkie wskazówki, jak uniknąć „wyglądu AI” na stronie | [anthropics/claude-plugins-official](https://github.com/anthropics/claude-plugins-official) |
| hook-writer | 4 | 5–10 wersji pierwszego zdania na różnych mechanizmach, z punktacją | wtyczka social-media-skills |

Pozycje bez adresu to nazwy z naszego przeglądu; nie mamy do nich sprawdzonego linku i nie ma ich w tym repozytorium.

Trzy własne skille z tej listy (bramka sensu, kontrola przed oddaniem, debata modeli) nie są tu dołączone jako pliki, bo zawierały prywatne ścieżki i nazwy. Ich treść jest przepisana do dokumentów, do których prowadzą linki.

## Poziom 3: co przegląd kazał zostawić, a czego sami nie sprawdziliśmy w działaniu

Do wideo:

- **short-form-video**: budowa rolki pod utrzymanie widza (budżet sekund, typy hooka, przerywnik co 2–4 s, pętla). Procenty retencji podaje bez źródła.
- **caption-animation**: napisy słowo po słowie z transkrypcji.
- **video-delivery-specs**: parametry plików na platformę i strefy bezpieczne. Te dane się starzeją.
- **creative-brief**: pytania zamykające zlecenie kreatywne, z podziałem luk na blokujące i kosmetyczne.
- **motlab** ([staryone/motlab](https://github.com/staryone/motlab)): inny silnik filmu w kodzie, z przeglądarką, w której człowiek zostawia notatki do poprawek. Nie porównywaliśmy go z naszym.
- **remotion-best-practices**: oficjalny zestaw wiedzy o Remotion. Potrzebny, jeśli wybierzesz Remotion zamiast HyperFrames; bez niego model myli API.
- **heygen-video** i **heygen-avatar**: oficjalna procedura HeyGen od wywiadu do gotowego filmu z awatarem.

Do kodu:

- **superpowers: verification-before-completion**: żadnego „zrobione” bez świeżo uruchomionej komendy i przeczytanego wyniku.
- **ponytail-review**: przegląd zmiany w kolejności poprawność, bezpieczeństwo, obciążenie, testy, a uwaga bez konkretnego przypadku się nie liczy.

Do stron: patrz [08-strony-i-animacje.md](08-strony-i-animacje.md).

## Jak wybierać skille, żeby nie skończyć z 822

1. **Instaluj pod konkretną robotę, w projekcie, nie globalnie.** Skill do stron nie powinien się wcinać w pisanie oferty.
2. **Przeczytaj plik przed instalacją.** Szukaj trzech rzeczy: czy coś pobiera i uruchamia, czy wysyła treść do cudzej usługi, czy dopisuje się do ustawień.
3. **Jeden skill na jedno zadanie.** Dwa skille o tym samym dają modelowi dwie sprzeczne instrukcje. W naszym przeglądzie co najmniej 78 usuniętych pozycji było wprost dublami innych; reszta nie pasowała do żadnej roboty.
4. **Sprawdź datę.** Skill z nazwami modeli i parametrami platform wpisanymi na sztywno starzeje się w kilka tygodni.
5. **Policz użycia po miesiącu.** Czego nie użyłeś, to wyłącz.
6. **Własna reguła bije cudzy skill.** Jedno zdanie dopisane do `AGENTS.md` po wpadce jest krótsze i celniejsze niż ogólna metoda.
