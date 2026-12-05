> To pierwsze zlecenie, które dostał model wykonawca, zostawione jako przykład pełnego zlecenia. Po nim doszły zmiany: 14 rozdziałów zamiast 11, napis „słucha i ogląda”, tytuł „Warsztat AI” na planszy końcowej i poprawki po odsłuchu (patrz README obok).


Zadanie wykonawcze: zbuduj sceny filmu-intro do repozytorium „Filmy z kodu”, na silniku z tego repozytorium. Film ma być wizytówką: dopracowany, gęsty w ruch, czytelny. Pisz po polsku.

REPOZYTORIUM: <repozytorium> (git, dwa commity). Przeczytaj najpierw AGENTS.md, docs/01-jak-dziala-silnik.md, docs/06-pulapki.md oraz sceny w przyklad/film/src/. Trzymaj się reguł z AGENTS.md.

CEL: nowy folder filmu intro/ (kopia przyklad/ wyczyszczona ze scen i nagrań przykładu, tak jak każe AGENTS.md). Pisz tylko w intro/. Nie zmieniaj przyklad/, docs/, dzwieki/ ani plików w korzeniu. Nie rób commitów, nic nie wysyłaj. Nie używaj kluczy API: budujesz na próbnym lektorze (narzedzia/probny_lektor.py) i zastępczych dźwiękach (python3 dzwieki/zastepcze.py z korzenia, jeśli ich nie ma). Prawdziwy głos i prawdziwe dźwięki podmieni ktoś inny po Tobie, więc WSZYSTKIE momenty animacji i efektów przypinaj do słów przez at("słowo"), a sekund używaj tylko tam, gdzie lektor milczy.

TEKST LEKTORA (ostateczny, nie zmieniaj słów; możesz dobrać „pauzy”, „lead”, „hold” i podział na kwestie). Osiem rozdziałów:

c00  „Ten film nie widział edytora wideo. Powstał z tekstu i kodu.”
c01  „Piszesz, co ma powiedzieć lektor. Sceny to zwykłe strony. A obraz rusza dokładnie na słowo.”
c02  „W środku: silnik, działający przykład i jedenaście rozdziałów know-how.”
c03  „Który model do czego. Jeden prowadzi. Drugi wykonuje. Trzeci słucha i ogląda.”
c04  „Z ośmiuset dwudziestu dwóch skilli zostało zero. I wystarczyło.”
c05  „Do tego lista wpadek, żebyś nie powtarzał naszych.”
c06  „Sklonuj. Otwórz swojego asystenta. Powiedz: zrób mi film.”
c07  „A jak utkniesz, twoje AI zapyta moje.”

Do słownika WYMOWA w intro/lektor/nagraj.py dopisz: „know-how” → „noł-hał”, „AI” → „ej-aj” (sprawdź, jak słownik traktuje słowo ze znakiem w środku i z interpunkcją na końcu, i dopasuj wpisy tak, żeby zadziałały dla „know-how.” i „AI”). Na ekranie i w napisach zostaje pisownia oryginalna.

SCENY (kierunek; dopracuj sam, ale trzymaj treść):
c00 Hook. Na „edytora wideo” pojawia się atrapa okna programu montażowego (ścieżki, suwaki, narysowane w HTML/CSS), która na „Powstał” rozpada się albo zostaje przekreślona stemplem; na „tekstu i kodu” wchodzi tytuł FILMY Z KODU. To pierwsze 3 sekundy, mają zatrzymać.
c01 Trzy takty. „lektor”: wypisuje się linijka pliku tekst.json. „strony”: obok/poniżej linijka HTML sceny. „na słowo”: ten sam napis podświetla się słowo po słowie zgodnie z lektorem, a znacznik skacze po słowach; stempel NA SŁOWO.
c02 Trzy karty wjeżdżają kolejno na słowa „silnik”, „przykład”, „jedenaście”: SILNIK, PRZYKŁAD, 11 ROZDZIAŁÓW (licznik do 11 pomocnikiem NAPISY).
c03 Trzy role, każda na swoje słowo: PROWADZI, WYKONUJE, OGLĄDA I SŁUCHA, jako trzy pikselowe postacie albo ikony w różnych kolorach akcentu (możesz użyć rysunków z roboty.js i portretów {{SVG_BOT_…}}). Bez nazw firm i modeli.
c04 Duży licznik 822 spada do 0 (NAPISY, kilka kroków, przypięte do słów „skilli”/„zostało”/„zero”), na „zero” stempel; na „wystarczyło” postać w panelu robi minę smug i mówi w dymku „Serio.”
c05 Lista trzech krótkich wpadek wypisywana jak log błędów (każda najwyżej 3 słowa, np. „Czarne klatki”, „Tekst za szybko”, „Lektor bez pauz”), każda odhaczana.
c06 Trzy kroki 1–2–3 na słowa „Sklonuj”, „Otwórz”, „Powiedz”: przy pierwszym wypisuje się „git clone”, przy drugim ikona/okno czatu, przy trzecim dymek z tekstem „zrób mi film”.
c07 Finał: dwie postacie (dwa portrety w różnych kolorach) i dymek pytania lecący od jednej do drugiej na „zapyta”; potem plansza końcowa: FILMY Z KODU i pod spodem „czytaj README” (stoi co najmniej 2,5 s). Osiągnięcie (ach) na końcu jest w porządku.

WYMAGANIA:
- Pion 1080×1920. Tekst do czytania tylko w strefie x 120–880, y 290–1250. Najwyżej 3–4 słowa naraz, każdy napis co najmniej 1,5 s (z wyjątkiem liczb w liczniku).
- Każda scena ma mieć ruch co 1–2 sekundy; żadnych martwych, pustych okien (w obecnym przykładzie ostatnia scena jest prawie pusta: tak nie rób).
- Bloki SFX przypięte do słów, różne efekty (klik, świst, stempel, pop), bez przesady: 1–3 na scenę. HUD: miny zmieniają się ze znaczeniem zdań.
- Identyfikatory elementów z prefiksem sceny. Ruch tylko przez tl i pomocniki; własny ruch przez fromTo. Bez tl.call, bez clip-path na wielu elementach.
- Jeśli potrzebujesz nowego pomocnika albo klasy, dopisz je w intro/film/src/kit.js i kit.css (kopii tego filmu), nie w przyklad/.
- Stałe w intro/film/build.py: TYTUL = "Filmy z kodu"; MUZYKA zostaw na zastępczym podkładzie.
- intro/README.md według szablony/README-filmu.md (krótko: układ, komendy, co jest decyzją Twoją).

SPRAWDZENIE (obowiązkowe): probny_lektor.py, build.py, sprawdz_tekst.py (0 flag), render do intro/intro-proba.mp4 przez ./film/hf.sh render film -o … -w 2. Wytnij ffmpegiem po 2 klatki z każdej sceny (16 klatek), obejrzyj KAŻDĄ i popraw to, co źle wygląda: nachodzące na siebie elementy, tekst poza strefą, puste okno, nieczytelny kontrast, elementy wystające poza okno. Powtarzaj render i oględziny, aż wszystkie klatki będą dobre. Sprawdź ffprobe.

RAPORT: zapisz do <plik raportu> i oddaj jako odpowiedź: długość filmu, lista scen z jednym zdaniem o każdej, ścieżka do mp4 i do mozaiki klatek, co dopisałeś do kit.js/kit.css, które słowa są kotwicami (żeby nikt ich nie zmienił), i uczciwa lista tego, co nie wyszło albo nie zostało sprawdzone.
