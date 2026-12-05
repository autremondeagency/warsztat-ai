# Głos, efekty i muzyka

Wszystko, co słychać w naszych filmach, powstało na jednym koncie ElevenLabs: lektor, zaprojektowane głosy postaci, efekty i podkłady. W repozytorium nie ma tych nagrań. Przykład buduje się na dźwiękach zastępczych, a swoje generujesz na własnym koncie.

## Lektor

- Tekst idzie do syntezatora z `lektor/tekst.json`. Skrypt `lektor/nagraj.py` zapisuje dla każdego rozdziału plik mp3 i plik json z czasem każdego słowa. Z tych czasów silnik układa obraz i napisy.
- Używaliśmy modelu głosu `eleven_v4` i on jest tu ustawiony domyślnie. W naszych próbach nie reagował na ustawienie szybkości (próbka z szybkością 0,8 i 1,0 miała tę samą długość co do setnej sekundy) i nie reagował na znaczniki pauz w stylu `<break>`. Według dokumentacji ElevenLabs rozumie za to wskazówki w nawiasach kwadratowych, także `[pause]`; tego akurat nie testowaliśmy, bo pauzy wstawiamy w montażu, gdzie mają dokładną długość. Inny model wybierzesz zmienną `ELEVENLABS_MODEL_ID`; według dokumentacji ElevenLabs starszy `eleven_multilingual_v2` obsługuje ustawienie tempa, ale tego nie sprawdzaliśmy.
- **Tempo robi się w montażu.** Silnik przyspiesza nagranie (stała `TEMPO`, u nas 1,1–1,15) i wstawia ciszę przed wskazanym słowem (pole `pauzy` w tekście). Nagranie zostaje bez zmian, a czasy słów, napisy i sceny przesuwają się same.
- Syntezator zlewa krótkie zdania bez oddechu. Trzy zdania po dwa słowa brzmią jak jedno, dopóki nie dostaną pauz.
- „Hehe.” bywa czytane jako prawdziwy śmiech. Czasem o to chodzi, czasem nie.
- Nazwy angielskie zapisuje się dla syntezatora fonetycznie (słownik `WYMOWA` w `nagraj.py`, np. „AI” jako „ej-aj”). Na ekranie i w napisach zostają w oryginale.
- Wskazówka w nawiasie kwadratowym przed tekstem, np. `[calm, slow, soft narration]`, nie była czytana na głos, a zmieniała sposób czytania.

## Głos postaci

Głos postaci projektuje się opisem (funkcja projektowania głosu w ElevenLabs): kilka wariantów z różnych opisów, krótka próbka z każdego, wybór, zapis na koncie. Identyfikator wybranego głosu trzymaj w pliku konfiguracji, nie w kodzie.

Dwie rzeczy, które nam to uporządkowały:

- wybiera człowiek albo model, który słyszy; model piszący kod nie ma tu głosu,
- nie klonujemy głosu prawdziwej osoby bez jej wyraźnej prośby.

## Kontrola nagrania

Po każdym nagraniu idzie kontrolna transkrypcja (`nagraj.py --stt`). Porównanie z tekstem łapie połknięte i przekręcone słowa.

Transkrypcja pokazuje też intonację. Tam, gdzie słyszy przecinek zamiast kropki, głos zawiesił zdanie. Długa pauza w takim miejscu brzmi jak urwane zdanie, więc pauza ma być krótka albo zdanie trzeba nagrać ponownie.

## Efekty i muzyka

- `dzwieki/dzwieki.py` generuje efekty i podkłady z opisów tekstowych (opisy są na górze skryptu), mierzy, w której milisekundzie pada uderzenie każdego efektu, i wyrównuje głośność.
- Miejsce uderzenia zapisuje się w `dzwieki/sfx.json`. Dzięki temu efekt wstawiony „na słowo” trafia uderzeniem w słowo, a nie początkiem pliku (z dokładnością do jednej klatki).
- Skrypt bez argumentów niczego nie generuje, tylko wypisuje dostępne nazwy. Podajesz nazwy plików do wygenerowania (zastępcze zostaną nadpisane) albo `--brakujace`.
- W scenie efekt to jedna linijka w bloku `SFX`: nazwa i czas.
- Podkład jest zapętlany. Miejsca sklejenia pętli trzeba odsłuchać, bo pomiar ich nie wychwyci.
- Podkład gra pod lektorem ze stałą, niską głośnością (u nas 0,22). Blok `DUCK` w scenie wycisza go do zera na wskazany przedział, np. na chwilę ciszy przed puentą albo pod dźwięk z klipu.

## Głośność

Cel, który trzymaliśmy we wszystkich filmach: około −16 LUFS, szczyt poniżej −1 dBTP. LUFS to miara średniej głośności całego pliku (im bliżej zera, tym głośniej), a dBTP to najwyższy szczyt; poniżej −1 znaczy, że nic nie trzeszczy. Mierzy to FFmpeg, wystarczy poprosić asystenta o „pomiar głośności pliku”. To są pomiary, a nie ocena „brzmi dobrze”. Ocena należy do tego, kto słucha.

## Licencje

- Muzyka i efekty z katalogu HeyGen były w pierwszych wersjach naszych lekcji. Film wyeksportowany z HeyGen na płatnym planie wolno publikować komercyjnie. Nasza wątpliwość dotyczyła czego innego: wyjęcia samych plików muzyki i efektów z ich katalogu i użycia w filmie składanym poza HeyGen. Na to nie znaleźliśmy w regulaminie wyraźnej zgody (sprawdzane 2 grudnia 2026), więc do publikacji poszły tylko wersje z dźwiękiem wygenerowanym na ElevenLabs.
- Cudze nagrania wideo w filmie to osobna sprawa. Podpis źródła nie jest zgodą na publikację. W README filmu zapisujemy właściciela każdego klipu i to, że zgody nie ma, a decyzję podejmuje człowiek.
- O muzyce z ElevenLabs zapisaliśmy sobie 2 grudnia 2026: wolno jej używać komercyjnie w sieci i w reklamach, nie wolno w kinie, telewizji, radiu i grach. To notatka z naszej lektury warunków, nie porada prawna.
- Zanim opublikujesz film z dźwiękiem z dowolnego generatora, przeczytaj warunki swojego planu. Platformy mają też własne zasady oznaczania treści z AI.

## Koszty

Liczby z naszych rachunków, czyli z licznika kosztu, który API zwraca przy każdym pliku:

| Co | Kredyty ElevenLabs |
|---|---|
| Lektor filmu przykładowego (6 krótkich rozdziałów, 163 znaki) | około 70 |
| Lektor intra tego repozytorium (8 rozdziałów, 508 znaków) | 224 |
| Jeden efekt dźwiękowy 0,5 s | 6 |
| Dwudziestominutowe nagranie z próbami i transkrypcjami | około 10 tysięcy |

Lektor kosztował nas więc mniej niż pół kredytu za znak. Muzyka jest wielokrotnie droższa od efektów i nie mamy dla niej własnej liczby z tej wersji skryptu; sprawdź cennik, zanim wygenerujesz dwuminutowy podkład. Dlatego `dzwieki/dzwieki.py` uruchomiony bez nazw niczego nie generuje, tylko wypisuje listę.

Próbny lektor istnieje po to, żeby nie płacić za tekst, który jeszcze się zmieni. Który plan daje prawo do użytku komercyjnego, sprawdź w cenniku ElevenLabs; plany się zmieniają.
