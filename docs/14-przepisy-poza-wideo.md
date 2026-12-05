# Przepisy poza wideo

Dziewięć rzeczy niezwiązanych z filmami, które zrobiliśmy z asystentem w tym samym czasie. Kodu do nich tu nie ma. Każdą odtworzysz, dając swojemu asystentowi ten opis; o szczegóły pytaj przez zgłoszenie ([10-jak-pytac.md](10-jak-pytac.md)).

Jak zacząć z dowolnym przepisem: skopiuj wybrany punkt i wyślij asystentowi wiadomość:

```text
Zbuduj dla mnie narzędzie z tego opisu jako osobny folder, poza repozytorium Warsztat AI.
Zanim zaczniesz, podaj najprostszy zestaw darmowych narzędzi działających na moim komputerze,
pokaż krótki plan i zapytaj tylko o to, czego naprawdę nie możesz sprawdzić sam.
```

## 1. Poranna strona decyzji

**Problem:** rano nie wiadomo, od czego zacząć, a wczorajsza robota asystenta leży nieobejrzana.

**Jak:** asystent wieczorem albo rano składa jedną stronę HTML:

- komu nie odpisano i co wisi w wiadomościach (sprawdza sam, jeśli ma dostęp),
- co powstało wczoraj i czeka na obejrzenie, z linkami do plików,
- pytania, na które tylko człowiek zna odpowiedź, każde z polem na odpowiedź,
- plan dnia z godzinami.

Strona ma przycisk, który składa odpowiedzi w tekst do wklejenia w rozmowie. Bez bazy i logowania.

**Lekcja:** strona pytań działa lepiej niż lista pytań w czacie, bo widać wszystkie naraz i można odpowiadać w dowolnej kolejności.

## 2. Codzienny przegląd rynku

**Problem:** szukanie ofert (ogłoszenia, przetargi, zlecenia) to praca codzienna i nudna.

**Jak:** zadanie cykliczne uruchamiane rano.

- Kryteria w pliku: widełki cenowe, obszar, lista rzeczy, które ofertę wykluczają.
- Każdy przebieg sprawdza źródła, pomija to, co już było, i dopisuje nowe pozycje do tego samego folderu.
- Raz na jakiś czas powstaje strona wyboru z ponumerowanymi pozycjami (wzór w [08](08-strony-i-animacje.md)).
- Lista „na co czekamy”: pytania, na które ktoś ma jeszcze odpowiedzieć.
- Osobna rubryka na perełki spoza kryteriów, żeby sztywny filtr nie wycinał ciekawych wyjątków.

**Lekcja:** portale potrafią blokować automatyczne pobieranie. Asystent ma to zgłosić i przejść do innego źródła, a nie próbować w kółko.

## 3. Strona, na której ktoś wybiera

Pojedynczy plik HTML z ponumerowanymi propozycjami, na którym druga osoba typuje trzy miejsca i kopiuje odpowiedź. Opis we wzorze w [08-strony-i-animacje.md](08-strony-i-animacje.md). Używaliśmy jej, gdy ktoś inny miał wybrać faworytów z kilkunastu propozycji. Zastępuje dziesięć wiadomości ze zdjęciami.

## 4. Nagrania spotkań zamiast notatek

**Problem:** po trzech spotkaniach jednego dnia nikt nie pamięta, kto co obiecał.

**Jak:**

1. Dyktafon nagrywa spotkanie (za zgodą uczestników).
2. Transkrypcja robiona lokalnie na komputerze (model z rodziny Whisper plus rozpoznawanie, kto mówi), więc nagranie nie wychodzi poza komputer. Konkretny program dobierze asystent.
3. Asystent wyciąga ustalenia: kto, co, do kiedy. Przy każdym podaje minutę nagrania.
4. Ustalenia trafiają do pliku klienta.

**Lekcja:** podział na głosy daje „Osoba A, Osoba B”. Kto jest kim, asystent ustala z treści i pyta, gdy nie jest pewien. Transkrypcja to nie zapis: przy liczbach i nazwiskach trzeba odsłuchać fragment.

## 5. Uwagi do pracy nagrane z ekranu

**Problem:** pisanie uwag do filmu albo strony zajmuje więcej czasu niż ich powiedzenie.

**Jak:** małe narzędzie, które nagrywa ekran i mikrofon jednym kliknięciem, a po zatrzymaniu robi z nagrania przewodnik dla asystenta:

- transkrypcja z czasami,
- tekst widoczny na ekranie, zapisany przy każdej zmianie,
- klatki wycięte w momentach, w których coś się zmieniło.

Asystent czyta przewodnik i ogląda tylko wybrane klatki. Całego nagrania nie musi przetwarzać.

**Lekcja:** człowiek mówi „tu się zgubiłem” w konkretnej sekundzie, a asystent wie, co wtedy było na ekranie. To najtańszy sposób dawania uwag do wideo.

## 6. Folder klienta

**Problem:** asystent miesza ustalenia różnych klientów albo ich nie zna.

**Jak:** `klienci/<nazwa>/` z własnym `AGENTS.md`:

- kim jest klient i jaki jest cel współpracy,
- czego nie wolno (słowa, tematy, kanały),
- ustalenia ze spotkań z datą,
- gdzie są materiały.

Do tego pliki robocze: scenariusze, status, przeglądy.

**Lekcja:** dla powtarzalnej roboty u jednego klienta warto spisać stałą procedurę. Przykład dla cyklicznego przeglądu kampanii: tabela „poprzednio i teraz”, najwyżej dwie propozycje zmian i wdrożenie dopiero po akceptacji każdej pozycji.

## 7. Debata modeli nad decyzją

**Problem:** jedna opinia modelu brzmi przekonująco niezależnie od tego, czy jest dobra.

**Jak:** to samo pytanie i te same materiały dostają trzy modele, osobno. W drugiej rundzie każdy widzi odpowiedzi pozostałych i ma się do nich odnieść. Prowadzący pisze werdykt do pliku: co wybrano, kto to zaproponował, co odrzucono i dlaczego, co zostaje do decyzji człowieka.

Używaliśmy tego do pomysłów na serie wideo, układu profilu w mediach społecznościowych i krytyki scenariuszy.

**Lekcja:** w debacie o nowej serii wideo wygrał pomysł innego modelu niż prowadzący, a drugie miejsce zajął pomysł trzeciego. Wzory zleceń: [`szablony/zlecenia-dla-modeli.md`](../szablony/zlecenia-dla-modeli.md).

## 8. Narzędzie zamiast aplikacji

**Problem:** potrzebna jest mała rzecz, której nie ma gotowej: nagrywarka ekranu z jednym przyciskiem albo odtwarzacz dźwięków w przeglądarce pod konkretny kontroler.

**Jak:** jedna rozmowa, jeden folder, README z tym, jak uruchomić i co sprawdzone.

**Lekcje:**

- Dźwięki syntezowane w przeglądarce brzmiały sztucznie i płasko. Zamiana na prawdziwe nagrane próbki zmieniła wszystko. Przy dźwięku prawdziwy materiał wygrywa z generowanym w kodzie.
- Rzeczy zależnej od sprzętu (kontroler, mikrofon, kamera) asystent nie sprawdzi sam. W README ma stać wprost: „niesprawdzone na urządzeniu”.
- Przed budową nowego produktu bramka sensu z [09](09-bramki-jakosci.md). Przy małym narzędziu dla siebie wystarczy jedno zdanie.

## 9. Research z dwóch źródeł

**Problem:** model odpowiada pewnie także wtedy, gdy zmyśla.

**Jak:** każde pytanie o świat (ceny, regulaminy, przepisy, co potrafi narzędzie) idzie równolegle do wyszukiwarki z cytatami i do drugiego modelu z dostępem do sieci. Asystent robi to bez pytania, zanim zacznie budować.

- Odpowiedź bez linku to hipoteza.
- Przy rozbieżności asystent otwiera stronę źródłową.
- Fakty trafiają do README roboty z datą sprawdzenia.

**Lekcja:** research jednego modelu poprawił u nas błędną notatkę prowadzącego o istniejącym produkcie. Bez drugiego źródła błąd trafiłby do filmu.

## Wspólny mianownik

W każdym przepisie powtarzają się cztery rzeczy:

1. **Kryteria i reguły leżą w pliku**, nie w głowie i nie w jednej rozmowie.
2. **Wynik jest stroną albo plikiem**, który da się otworzyć, a nie odpowiedzią w czacie.
3. **Asystent sprawdza sam** to, co da się sprawdzić, i mówi, czego nie sprawdził.
4. **Człowiek decyduje raz**, na końcu, mając wszystko na jednej stronie.
