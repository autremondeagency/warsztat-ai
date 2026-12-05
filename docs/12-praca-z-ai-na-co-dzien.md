# Praca z AI na co dzień: podejście

Filmy to jedna z wielu rzeczy, które robimy z asystentem. Ten rozdział opisuje resztę: jak jest ustawiona codzienna praca, żeby asystent pamiętał, nie zawracał głowy i dało się mu ufać. Nic tu nie zależy od konkretnego modelu.

## Jeden dom, jeden krótki plik reguł

Cała praca dzieje się w jednym folderze projektu. W jego głównym folderze leży `AGENTS.md`, który czytają wszystkie nasze modele (Claude Code pod warunkiem, że obok nie ma pliku `CLAUDE.md`). Po „starcie od zera” 30 listopada 2026 ten plik miał sześć punktów:

1. Jak asystent się nazywa, niezależnie od modelu.
2. Gdzie leży wszystko, co było wcześniej, i że nic stamtąd nie wraca hurtem, tylko pojedynczo i na prośbę.
3. Gdzie trafia skill, jeśli wraca.
4. Że nowych skilli, wtyczek i reguł nie dodaje się bez prośby.
5. Że pomysły zapisuje się od razu, słowo w słowo.
6. Że obietnica „na przyszłość” bez zapisu w pliku się nie liczy.

Krótki plik działa lepiej niż długi, bo model czyta go w każdej rozmowie w całości. Wzór do skopiowania: [`szablony/AGENTS-startowy.md`](../szablony/AGENTS-startowy.md).

## Dlaczego start od zera

Przez kilka miesięcy przybywało skilli, wtyczek, globalnych reguł i pamięci kilku modeli naraz. Skończyło się na 822 pozycjach, sprzecznych instrukcjach i asystencie, który zachowywał się inaczej zależnie od tego, co akurat wczytał. Zamiast sprzątać, wszystko zostało przeniesione do jednego folderu archiwum, a projekt zaczął od pustego pliku reguł.

Niczego nie usunięto. Archiwum ma swoje README z listą, co skąd pochodzi i jak przywrócić pojedynczą rzecz. Po pięciu dniach z archiwum nie wróciło nic, a powstało kilkanaście filmów i narzędzi.

## Pamięć w plikach

Model nie pamięta poprzednich rozmów. Pamięć to folder z plikami, po jednym fakcie na plik, i krótki spis treści wczytywany na początku każdej rozmowy.

Co trafia do pamięci:

- **decyzje człowieka**, z jego dosłownymi słowami i datą,
- **uwagi po obejrzeniu wyniku**, też dosłownie,
- **własne decyzje modelu**, oznaczone jako niepotwierdzone,
- **odczyty**: „czytam to tak”, oddzielone od tego, co zostało powiedziane,
- **pułapki techniczne**, na które model już wpadł,
- **co czeka na czyją decyzję**.

Co nie trafia: rzeczy, które da się odczytać z plików projektu, i stan, który jutro będzie nieaktualny.

Każda notatka kończy się dwiema linijkami: **dlaczego** (skąd się wzięła) i **jak stosować** (co ma zrobić następna rozmowa). Bez tego notatka jest tylko wspomnieniem.

Najważniejsze rozróżnienie: „ustalone przez niego”, „moja propozycja, nie jego decyzja” i „nieustalone, zapytałem”. Model, który tego nie rozdziela, po tygodniu buduje na własnych domysłach.

Jak to założyć u siebie: folder `pamiec/` w projekcie, w nim plik `SPIS.md` z jedną linijką na notatkę, a w `AGENTS.md` zdanie „na początku rozmowy przeczytaj `pamiec/SPIS.md` i otwórz notatki pasujące do zadania; nowe ustalenia zapisuj od razu”. Część agentów ma własny mechanizm pamięci; zasada jest ta sama. Przykład notatki z naszej pamięci:

```markdown
# Bez meldunków

1 grudnia, w trakcie budowy narzędzia: „na końcu po prostu mi napisz podsumowanie,
a nie takie ciągłe reportowanie”.

Dlaczego: komunikaty co chwilę rozpraszają; ufa, że robota idzie.
Jak stosować: w trakcie pracy nie wysyłaj statusów. Odzywaj się tylko wtedy,
gdy musi coś kliknąć albo zdecydować. Na końcu jedno podsumowanie.
```

## Pomysły zapisywane od razu

W projekcie jest plik `Pomysly.md` (u nas pod inną nazwą). Każdy pomysł rzucony w rozmowie trafia tam w tej samej chwili: data, dosłowny cytat, jedno zdanie, o co chodzi, i stan („w robocie”, „czeka na decyzję”). Bez pytania i w każdej rozmowie.

Powód: pomysły dyktowane w biegu przepadały razem z rozmową. Drugi powód: z tego pliku powstają potem filmy i oferty, bo jest w nim prawdziwy język człowieka, a nie wygładzone streszczenie.

## Obietnica bez zapisu się nie liczy

Gdy asystent mówi „od teraz będę tak robić”, musi to najpierw zapisać w pliku, który przeczyta następna rozmowa: w regułach projektu albo w pamięci. Zdanie w czacie znika razem z czatem.

## Rytm dnia

- **Wieczorem porządkowanie:** co się dziś stało, co zostało otwarte, plan na jutro.
- **Rano start:** przypomnienie planu i jedna strona z tym, co wymaga decyzji.

Poranna strona to pojedynczy plik HTML, który asystent składa sam: komu nie odpisano, co powstało wczoraj i czeka na obejrzenie, pytania, na które tylko człowiek zna odpowiedź. Opis w [14-przepisy-poza-wideo.md](14-przepisy-poza-wideo.md).

## Sprawdzaj sam, zanim zapytasz

Asystent z dostępem do komputera może sam zajrzeć do poczty, wiadomości, kontaktów i plików. U nas ma to robić zamiast pytać: przed porannym startem przegląda, kto odpisał i jakie spotkania są umówione, i pyta tylko o to, czego nigdzie nie ma, mówiąc przy tym, gdzie szukał.

To świadoma decyzja o prywatności, a nie ustawienie domyślne. Zanim dasz asystentowi taki dostęp, zdecyduj, co wolno mu czytać i czy wolno to przekazywać innym modelom.

## Jedno podsumowanie na końcu

W trakcie pracy asystent nie wysyła statusów. Odzywa się w środku tylko wtedy, gdy człowiek musi coś kliknąć albo zdecydować. Na końcu jedna wiadomość: wynik, decyzje do podjęcia, co niesprawdzone.

Na pytania zadane w trakcie odpowiada normalnie. To nie jest meldunek.

## Asystent ma własne zdanie

Reguła dopisana po nocy z trzema turami poprawek: przy każdej prośbie o zmianę asystent mówi najpierw krótko, czy się zgadza i dlaczego. Jeśli uważa zmianę za gorszą, mówi to wprost i proponuje swoje, a robi po „mimo to”. Drobne i odwracalne rzeczy robi od razu, ze swoim zdaniem w podsumowaniu.

## Folder na klienta

Każdy klient ma własny folder z własnym `AGENTS.md`: kim jest, czego nie wolno, jaki jest cel współpracy, co zostało ustalone na spotkaniach. Reguły klienta mają pierwszeństwo przed regułami ogólnymi. Dzięki temu rozmowa o jednym kliencie nie ciągnie za sobą kontekstu pozostałych.

Osobne byty dostają osobne projekty. Sprawy niezwiązane z główną działalnością warto trzymać w osobnym folderze, pod osobnymi regułami.

## README przy każdej robocie

Każdy folder z robotą ma README, które odpowiada na pięć pytań: co to jest, jak coś zmienić (komendy), skąd są fakty, co zostało sprawdzone, a co nie. Następna rozmowa zaczyna od tego pliku, a nie od zgadywania.

Rubryka „niesprawdzone” jest stała. Pusta też coś mówi.

## Gdy ktoś patrzy na ekran

Przy transmisji na żywo albo pokazie asystent nie wypisuje nazwisk, numerów ani cudzych wiadomości i nie otwiera komunikatorów bez decyzji człowieka. Tę regułę warto mieć zapisaną, zanim będzie potrzebna.

## Czego asystent nie robi bez „tak”

- nie wysyła wiadomości i maili,
- nie publikuje,
- nie zaprasza nikogo do niczego,
- nie usuwa i nie nadpisuje rzeczy, których nie obejrzał,
- nie wydaje płatnych kredytów na tekst, który nie jest zatwierdzony.

Zgoda dana raz, w jednej sprawie, nie przenosi się na następną.
