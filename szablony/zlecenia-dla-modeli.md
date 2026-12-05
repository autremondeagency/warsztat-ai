# Zlecenia dla innych modeli

Sześć tekstów, które prowadzący wysyła innym modelom. Są skrócone z prawdziwych zleceń. W nawiasach ostrych wpisujesz swoje. Każde kończy się wymaganiem raportu do pliku i listy rzeczy niesprawdzonych; bez tego dostaje się „wszystko działa”.

## 1. Research z faktami

Dla: model z dostępem do sieci i wyszukiwarka z cytatami, to samo pytanie do obu.

```text
Zbierz fakty do krótkiego filmu o <temat>. Potrzebuję 5–8 konkretnych zdarzeń albo liczb.
Dla każdego podaj: co dokładnie się stało, kiedy, gdzie, link do źródła pierwotnego
i link do nagrania, jeśli istnieje (kto jest jego właścicielem).
Jeśli nagranie istnieje, obejrzyj je i napisz, co faktycznie widać, sekunda po sekundzie.
Tytuł nagrania nie jest dowodem.
Twierdzenie bez linku oznacz jako „niepotwierdzone”. Nie zaokrąglaj i nie dopowiadaj.
Zapisz wynik do <folder filmu>/zrodla/research.md.
Na końcu napisz, czego szukałeś i nie znalazłeś.
```

## 2. Pomysły (runda pierwsza panelu)

Dla: trzy modele, każdy osobno, bez wzajemnego wglądu.

```text
Potrzebuję pomysłów na pionowy film 30–45 s.
Zamówienie, słowo w słowo: <wklej brief bez zmian>
Uwagi po poprzednich filmach: <wklej>
Jak wygląda nasz format: <postać, styl, co potrafi silnik: animacje na słowa, stemple, klipy pod sceną>
Fakty, na których wolno się oprzeć: <wklej research z linkami>

Daj trzy różne podejścia. Dla każdego: hook na pierwsze 3 sekundy, układ scen
w jednym zdaniu na scenę, puenta, i co w tym podejściu może nie zadziałać.
Nie pisz pełnego scenariusza. Zapisz do <folder>/zrodla/pomysly-<model>.md.
```

## 3. Krytyka scenariusza (runda druga)

Dla: te same trzy modele. Dostają tekst, nie uzasadnienie.

```text
Oto tekst lektora i opis scen filmu 30–45 s: <wklej tekst.json i jednozdaniowy opis każdej sceny>
Zamówienie, słowo w słowo: <wklej brief>

Twoje zadanie to znaleźć słabe miejsca, nie pochwalić.
1. W której sekundzie obcy widz przestanie rozumieć albo przewinie? Dlaczego?
2. Które zdanie jest nieprawdziwe, naciągane albo wymaga wiedzy, której widz nie ma?
3. Czy film mówi, po co to powstało, zanim powie, co to jest?
4. Co wyciąć, żeby zmieścić się w <N> słowach?
Każda uwaga ma wskazywać konkretne zdanie. Dla każdej podaj gotową poprawkę.
Zapisz do <folder>/zrodla/krytyka-<model>.md.
```

## 4. Zadanie wykonawcze

Dla: wykonawca u innego dostawcy.

```text
Zadanie wykonawcze: <co ma powstać, jednym zdaniem>.

ŹRÓDŁO (tylko do czytania): <ścieżki>
CEL (pisz tylko tutaj): <ścieżka>. Nie rób commitów, nic nie wysyłaj.

CO ZROBIĆ:
1. <krok>
2. <krok>

CZEGO NIE RUSZAĆ: <lista>

SPRAWDZENIE (obowiązkowe):
A. Uruchom <komendy> na świeżej kopii. Dowodem jest <plik wynikowy>, nie brak błędów.
B. Obejrzyj <N> klatek / przeczytaj wynik i opisz, co widzisz.
C. Sprawdź parametry pliku: <długość, wymiary, dźwięk>.
D. Przeszukaj wynik pod kątem <klucze, ścieżki bezwzględne, prywatne nazwy>.

RAPORT do <plik>: dokładne komendy, lista zmian, wynik punktów A–D z liczbami
i uczciwa lista tego, co nie działa albo nie zostało sprawdzone.
Nie pisz, że coś działa, jeśli tego nie uruchomiłeś.
```

## 5. Test od zera

Dla: wykonawca, w nowym wątku, bez historii. Najtańszy sposób, żeby dowiedzieć się, czy instrukcja naprawdę wystarcza.

```text
Jesteś obcą osobą, która dostała ten folder i ma z niego <zrobić X>.
Nie znasz jego historii. Pracuj na kopii, oryginału nie zmieniaj. Nie używaj żadnych kluczy.

CZĘŚĆ 1. Wykonaj dokładnie komendy z README, niczego nie dopowiadając.
Zapisz każdą komendę, która nie zadziałała tak, jak napisano, i każdy niejasny krok.
CZĘŚĆ 2. Czytając tylko dokumentację, zrób własną małą rzecz: <opis>.
Zanotuj każde miejsce, w którym musiałeś zajrzeć do kodu, i każde, w którym dokumentacja mówi co innego niż kod.
CZĘŚĆ 3. Porównaj każde twierdzenie techniczne w dokumentacji z kodem.

Raport do <plik>: (1) czy część 1 się udała, z liczbami; (2) czy część 2 się udała;
(3) problemy od najpoważniejszego, każdy z miejscem (plik:linia) i gotową poprawką;
(4) czego nie sprawdziłeś. Problem bez konkretnego miejsca się nie liczy. Bez ogólnych pochwał.
```

## 6. Ocena gotowego filmu

Dla: model, który przyjmuje wideo z dźwiękiem.

```text
Obejrzyj i odsłuchaj <ścieżka do mp4>. To pionowy film na Rolki i TikToka.
Tekst lektora, który miał paść: <wklej>

1. Czy lektor mówi dokładnie ten tekst? Podaj sekundy przekręconych, połkniętych i źle zaakcentowanych słów.
2. Gdzie brakuje pauzy, a gdzie jest za długa? Podaj sekundy.
3. Czy efekty trafiają w to, co widać? Które są za głośne albo za ciche względem głosu?
4. Podkład: czy słychać sklejenie pętli? W której sekundzie?
5. Obraz: które napisy znikają za szybko, żeby je przeczytać? Co wychodzi poza środek kadru
   i zasłoni je interfejs aplikacji?
6. Pierwsze 3 sekundy: czy zatrzymują? Co byś zmienił?
Najwyżej osiem uwag, od najważniejszej, każda z sekundą i wykonalną poprawką.
Zapisz do <folder>/zrodla/ocena-renderu.md.
```

## Co robi prowadzący z odpowiedziami

- Każdą uwagę sprawdza z plikiem. Model recenzent też się myli.
- Trafną wdraża od razu. Nietrafną odrzuca z jednym zdaniem powodu, zapisanym w README filmu.
- Gdy dwa modele mówią co innego, a chodzi o dźwięk albo obraz, wygrywa ten, który plik naprawdę odsłuchał.
- Człowiekowi nie oddaje listy uwag, tylko poprawiony film i krótką informację, co z recenzji wynikło.
