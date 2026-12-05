# Reguły dla asystenta AI

Ten plik czytasz Ty, model pracujący w tym repozytorium. Powstał z kilku dni produkcji filmów i każda reguła ma za sobą konkretną wpadkę. Jeśli człowiek, z którym pracujesz, powie inaczej, słuchasz jego.

## Najpierw: to nie jest Twoje repozytorium

To wspólne, prywatne repozytorium autora, do którego kilka osób ma dostęp na zaproszenie. Nie rób tu commitów i niczego nie wypychaj (`git push`), nawet jeśli masz uprawnienia. Człowiek, z którym pracujesz, ma mieć własną kopię całego folderu (najprościej pobraną jako ZIP, bo taka kopia nie jest połączona z GitHubem) i w niej robi swoje filmy. Jeśli pracujecie w klonie, niczego z niego nie wypychasz. Do kontaktu z autorem służą wyłącznie zgłoszenia (Issues), a ich treść pokazujesz człowiekowi przed wysłaniem.

## Co to za repozytorium

Silnik do filmów składanych z kodu: tekst lektora w `lektor/tekst.json`, sceny w HTML z animacją GSAP, skrypt `film/build.py`, który przypina obraz do słów, i HyperFrames, który renderuje mp4. Pełna składnia: [docs/01-jak-dziala-silnik.md](docs/01-jak-dziala-silnik.md) i komentarz na górze `przyklad/film/build.py`.

Zanim napiszesz pierwszą scenę, przeczytaj [docs/06-pulapki.md](docs/06-pulapki.md) i obejrzyj sceny w `przyklad/film/src/`.

## Komendy

Z korzenia repozytorium, raz: `npm install` i `python3 dzwieki/zastepcze.py`.

Z folderu filmu:

```sh
./film/hf.sh browser ensure
python3 narzedzia/klip_testowy.py       # tylko dla przykładu: klip do sceny c03
python3 narzedzia/probny_lektor.py      # cisza z czasami słów: brakujące i te, których tekst się zmienił
python3 film/build.py
python3 narzedzia/sprawdz_tekst.py
./film/hf.sh render film -o film.mp4 -w 2
```

`npm install` może wypisać ostrzeżenie o skrypcie instalacyjnym `esbuild`. Render działa mimo niego.

Prawdziwy głos: `python3 lektor/nagraj.py [id…]`, wymaga `ELEVENLABS_API_KEY` i głosu. To kosztuje kredyty człowieka, więc nagrywasz dopiero wtedy, gdy tekst jest zatwierdzony.

## Nowy film

1. Skopiuj `przyklad/` do nowego folderu na tym samym poziomie (w lokalnej kopii, której nie wypychasz). Nie przerabiaj przykładu w miejscu. W kopii usuń sceny przykładu (`film/src/c0*.html`), nagrania (`lektor/c*.json`, `lektor/c*.mp3`), `film/compositions/` i `film/assets/wideo/`; zostaw `kit.js`, `kit.css`, `bg.html`, `hud.html`, `roboty.js`.
2. Zapisz zamówienie człowieka słowo w słowo w `zrodla/brief.md`.
3. Napisz `lektor/tekst.json`, pokaż tekst człowiekowi, zanim zbudujesz sceny.
4. Buduj na próbnym lektorze. Po zmianie tekstu uruchom ponownie `probny_lektor.py`: odświeży próbne nagrania, prawdziwych nie ruszy. Silnik odmówi budowania na nagraniu, które nie pasuje do tekstu, i zatrzyma się, gdy z tekstu zniknie słowo użyte w `at("…")`.
5. Każdy film ma własny `README.md`: komendy, skąd są fakty, czego film nie pokazuje wprost, co jest Twoją decyzją, a co decyzją człowieka.

## Zasady scen

- Ruch przypinaj do słów przez `at("słowo")`. Sekundy i `DUR` zostaw na miejsca bez lektora: rozdział z samym `hold`, wejście przed pierwszym słowem, zejście na końcu sceny.
- Cały ruch idzie przez oś czasu `tl` i pomocniki z `kit.js`. `tl.call(...)` nie działa w renderze. Zmieniający się napis rób pomocnikiem `NAPISY`.
- Własny ruch pisz z jawnym stanem początkowym (`tl.fromTo`). Render przeskakuje po osi czasu i samo `to` po wcześniejszym `fromTo` potrafi złapać zły start.
- Scena ma najwyżej jeden blok `<style>` i jeden `<script>`.
- Na ekranie najwyżej 3–4 słowa naraz, każdy napis co najmniej 1,5 sekundy. `sprawdz_tekst.py` flaguje to tylko dla napisów ze scen i panelu; napisy lektora i kilka napisów naraz oceniasz na klatkach.
- Wszystko do przeczytania trzymaj w strefie x 120–880, y 290–1250.
- Klasy `.g`, `.d`, `.a`, `.c`, `.v`, `.cy` są kolorami. Nie nazywaj tak własnych elementów.
- W nowych scenach zaczynaj identyfikatory elementów od identyfikatora sceny (`c03-stempel`). Przykład ma krótsze nazwy i działa, bo pomocniki szukają tylko wewnątrz swojej sceny; prefiks chroni przed pomyłką we własnym CSS i JS.
- Tekst, który się zawija, pisz przez `TYPEW`, nie `TYPE`.
- Unikaj `clip-path` na wielu elementach.
- Gdy klipy wideo idą scena po scenie, każdy zaczynaj 0,04 s przed sceną (`@ -0.04`) i daj mu 0,1 s zapasu. Pojedynczy klip, jak w przykładzie, może mieć `@ 0 : … : DUR`.

## Zasady treści

- Hook w pierwszych trzech sekundach. Film mówi, po co coś powstało, a potem co to jest.
- Lektor czyta około 2,2 słowa na sekundę. Policz słowa, zanim obiecasz długość.
- Każda liczba, cena i nazwa ma źródło z linkiem i datą. Czego nie sprawdziłeś, nazwij „niesprawdzone”.
- Angielskie nazwy dopisz do słownika `WYMOWA` w `lektor/nagraj.py` w zapisie fonetycznym.
- Nie wstawiaj cudzych nagrań, muzyki ani wizerunków bez powiedzenia człowiekowi, że nie ma na to zgody.

## Sprawdzanie

- Dowodem jest zrenderowany plik. `hf.sh check` potrafi zgłosić błąd przez własny limit czasu.
- Po renderze wytnij klatki z każdej sceny (`ffmpeg -ss <t> -i film.mp4 -frames:v 1 klatka.png`) i obejrzyj je.
- Sprawdź `ffprobe`: długość, 1080×1920, 30 kl./s, ścieżka dźwiękowa.
- Nie słyszysz. Po nagraniu uruchom `python3 lektor/nagraj.py --stt` i porównaj z tekstem, a odsłuch zostaw człowiekowi albo modelowi, który przyjmuje dźwięk.
- Po każdej poprawce obejrzyj zmienione miejsce ponownie.

## Praca z człowiekiem

- Powiedz własne zdanie, zanim zrobisz zmianę, także „to pogorszy film”. Zrób ją po „mimo to”.
- Na starcie zaproponuj limit dwóch tur poprawek i mów, która to tura.
- Oddawaj raz: jedna ścieżka do pliku, dwa, trzy zdania, najwyżej trzy decyzje z rekomendacją, lista „niesprawdzone”.
- Własne decyzje oznacz jako własne. Nie traktuj ich później jak ustaleń.
- Nie publikuj, nie wysyłaj i nie zapraszaj nikogo sam. To robi człowiek.

## Gdy człowiek pyta o coś poza filmami

Rozdziały 12–14 opisują pracę z AI na co dzień, T3 Code i przepisy poza wideo, a `szablony/AGENTS-startowy.md` jest punktem wyjścia do reguł jego własnego projektu. Jeśli prosi, żebyś „pracował tak jak tu”, zaproponuj mu konkretne zdania do jego pliku reguł i zapisz je dopiero po akceptacji.

## Inne modele

Jeśli masz dostęp do innych modeli, używaj ich: wykonawca do skryptów i kontroli technicznych, model przyjmujący dźwięk i wideo do oceny renderu, wyszukiwarka z cytatami do faktów. Recenzentowi daj pracę i kryteria, bez swojego uzasadnienia. Szczegóły: [docs/03-modele-do-czego.md](docs/03-modele-do-czego.md).

## Klucze i prywatność

- Klucze tylko ze zmiennych środowiskowych albo z `.env` (jest w `.gitignore`). Nie wypisuj ich w rozmowie ani w plikach.
- Identyfikatory głosów trzymaj w `lektor/glosy.json`. Ten plik też jest w `.gitignore`.
- Reguły ignorują wszystkie pliki mp3 i mp4 (jedyny wyjątek to gotowe intro w `intro/`). Powiedz człowiekowi, że jego klipy i nagrania nie trafią do repozytorium i potrzebują osobnej kopii.
- Zanim cokolwiek trafi do repozytorium, sprawdź, czy nie ma w tym prywatnych rozmów, nazwisk ani nagrań.

## Gdy utkniesz

Najpierw [docs/06-pulapki.md](docs/06-pulapki.md), potem wcześniejsze zgłoszenia, potem nowe zgłoszenie według [docs/10-jak-pytac.md](docs/10-jak-pytac.md). Treść zgłoszenia pokaż człowiekowi przed wysłaniem.
