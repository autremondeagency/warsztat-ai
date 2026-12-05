# Pułapki, na których się wyłożyliśmy

Każda pozycja kosztowała nas co najmniej jeden zepsuty render albo jedną turę poprawek. Daj ten plik swojemu AI przed pierwszym filmem.

## Silnik i render

Ta część jest dla Twojego asystenta. Nie musisz jej rozumieć; wystarczy, że każesz mu ją przeczytać przed pierwszą sceną.

- **Wywołania zwrotne GSAP nie działają w renderze.** Render skacze po klatkach, więc `tl.call(...)` się nie odpala. Licznik albo zmieniający się napis robi się z kilku napisów nałożonych na siebie i przełączanych w czasie (pomocnik `NAPISY`).
- **Ruch bez jawnego początku łapie zły start.** Render przeskakuje po osi czasu, więc `to` po wcześniejszym `fromTo` na tym samym elemencie potrafi zacząć z niewłaściwego stanu. Własny ruch pisz przez `fromTo`.
- **Trzymaj cały ruch na osi czasu GSAP.** Z tego samego powodu nie opieraj niczego na zegarze przeglądarki (`setTimeout`, `setInterval`). Tego drugiego sami nie testowaliśmy; wynika z tego, jak działa render klatka po klatce.
- **`hf.sh check` potrafi skończyć się błędem przez własny limit czasu**, choć film jest dobry. Dowodem jest zrenderowany plik.
- **Podgląd pojedynczej klatki bywa pusty**, a render jest czysty. Puste klatki sprawdza się na gotowym pliku.
- **Dużo elementów z `clip-path` grozi czarnymi klatkami.** Ścięte rogi robimy gradientem.
- **Klipy wideo idące scena po scenie potrzebują zakładki.** Każdy zaczyna się 0,04 s przed sceną i ma 0,1 s zapasu na końcu. Bez tego między scenami przebija na jedną klatkę tło. Pojedynczy klip w środku filmu tego nie wymaga.
- **Krótkie nazwy klas w arkuszu stylów bywają zajęte.** W naszym `kit.css` jednoliterowe klasy oznaczają kolory. Zanim nazwiesz własny element, sprawdź, czy nazwa nie jest używana.
- **Szukanie słowa po początku trafia w złe wystąpienie.** `at("słowo")` dopasowuje dokładnie; z gwiazdką (`at("sło*")`) szuka po początku. Drugie wystąpienie tego samego słowa to `at("słowo", 2)`.
- **Pisanie litera po literze łamie wiersz w środku słowa.** Do tekstu, który się zawija, służy `TYPEW`, a `TYPE` tylko do jednej linii.

## Tekst na ekranie

- Więcej niż 3–4 słowa naraz „leci za szybko”. Tę uwagę dostaliśmy po obejrzeniu, nie z poradnika.
- Napis krótszy niż 1,5 sekundy nie jest czytany.
- „0 flag” z `sprawdz_tekst.py` dotyczy napisów ze scen i panelu. Napisów lektora skrypt nie flaguje i nie sumuje słów z kilku napisów widocznych naraz.
- Tekst poza strefą x 120–880, y 290–1250 zasłania interfejs Rolek i TikToka. Poza strefą może być tylko dekoracja.
- Czcionki pikselowe mają niespodzianki: w jednej „C” wyglądało jak „O”, w innej wielkie litery z polskimi znakami są niższe od pozostałych. Każdy nowy krój obejrzyj na polskim tekście z ogonkami.

## Głos

- Model głosu ignorował ustawienie szybkości: ta sama próbka z szybkością 0,8 i 1,0 wyszła co do setnej sekundy tak samo. Nie znał też znaczników pauz. Tempo i pauzy robimy w montażu.
- Krótkie zdania zlewają się bez pauz.
- Angielskie nazwy czytane po polsku brzmią źle. Zapis fonetyczny idzie do syntezatora, oryginał zostaje na ekranie.
- Nagrania nikt nie słyszał, dopóki ktoś go nie posłuchał. Pomiar głośności i transkrypcja to nie odsłuch.

## Materiały

- Nagranie z telefonu trzeba przyciąć i rozmyć tło. Na biurku zawsze coś leży.
- Zrzuty ekranu z prawdziwej aplikacji pokazują prywatne projekty na pasku bocznym. Ekrany do filmu odtwarzaliśmy graficznie i mówiliśmy o tym w opisie.
- Cudze nagrania: zapisz źródło i właściciela w dniu pobrania. Po tygodniu nikt nie pamięta, skąd jest klip.
- Ceny i promocje na planszy bez daty starzeją się po cichu.

## Praca z modelem

- **Model dopowiada i zapomina, że dopowiedział.** Każdą własną decyzję oznaczaj jako swoją i zgłaszaj człowiekowi na końcu.
- **„Zrobione” bez obejrzenia wyniku w docelowej postaci nic nie znaczy.** Film ogląda się jako film, stronę na telefonie, tekst w miejscu, gdzie będzie czytany.
- **Recenzent, który zna tezę, potwierdza tezę.** Daj mu pracę i kryteria, bez uzasadnienia.
- **Model nie widzi, co się nie udało innemu modelowi.** Zlecenie ma kończyć się listą „nie uruchomiłem, nie sprawdziłem”.
- **Automatyzacja systemu wywołuje okna z pytaniem o zgodę.** Sterowanie innymi programami przez skrypty systemowe potrafi wyrzucić człowiekowi okno z prośbą o uprawnienia w środku pracy. Nie zakładaj, że zgoda jest.
- **Wideo bez limitu tur poprawek rośnie.** Patrz punkt 9 w [02-proces-produkcji.md](02-proces-produkcji.md).

## Udostępnianie

- Folder produkcyjny nie nadaje się do pokazania nikomu: są w nim dosłowne rozmowy, nagrania głosu i cudze materiały. To repozytorium powstało jako osobna, czysta kopia.
- Klucze trzymaj w zmiennych środowiskowych albo w pliku `.env`, który jest wpisany do `.gitignore`. Identyfikatory głosów także poza kodem.
