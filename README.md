<p align="center">
  <a href="intro/filmy-z-kodu-intro.mp4"><img src="docs/intro.gif" alt="Warsztat AI: intro" width="300"></a>
</p>

<h1 align="center">Warsztat AI</h1>

<p align="center">
  Jak pracujemy z AI na co dzień: podział pracy między modele, T3 Code, reguły, wpadki<br>
  i silnik, na którym powstają nasze filmy.<br><br>
  <a href="intro/filmy-z-kodu-intro.mp4"><b>▶ Obejrzyj intro z dźwiękiem (58 s)</b></a><br>
  <sub>Otworzy się plik w repozytorium. Jeśli nie ma odtwarzacza, pobierz go przyciskiem „Download”.</sub>
</p>

---

W środku są dwie rzeczy.

**Know-how.** Czternaście rozdziałów o tym, jak mamy ustawioną pracę z asystentami AI: który model do czego, jak zlecać i sprawdzać, jakie reguły trzymamy w jednym pliku, czego używamy zamiast 822 skilli, jak działa T3 Code, co robimy poza wideo i na czym się wyłożyliśmy. Do tego gotowe teksty zleceń i szablony.

**Silnik do filmów.** Film powstaje z tekstu lektora w jednym pliku, scen pisanych jako strony HTML i skryptu, który przypina obraz do słów i renderuje mp4. Edytora wideo nie ma. Intro powyżej jest zrobione dokładnie tak, a jego źródła leżą w folderze [`intro/`](intro/).

Nie musisz umieć programować. Musisz mieć asystenta AI, który działa na Twoim komputerze (Claude Code, Codex, Antigravity z Gemini albo T3 Code, które je spina), umieć powiedzieć, czego chcesz, i obejrzeć wynik. Zwykły czat w przeglądarce nie wystarczy do uruchomienia silnika, ale wszystkie rozdziały da się czytać bez niczego. Silnik sprawdzaliśmy tylko na Macu.

## Zacznij tutaj

**Masz 10 minut i chcesz zobaczyć, że to działa**

1. Zainstaluj agenta do kodu, jeśli go nie masz: Claude Code, Codex, Antigravity albo T3 Code, które je spina (różnica między agentem a czatem: [docs/04](docs/04-narzedzia-i-konta.md)).
2. Pobierz repozytorium na komputer: zielony przycisk Code → Download ZIP, potem rozpakuj plik dwuklikiem. Tak jest najbezpieczniej, bo kopia z ZIP-a nie jest połączona z GitHubem.
3. Otwórz rozpakowany folder w agencie (w T3 Code: dodaj projekt i wskaż folder).
4. Napisz mu: `Przeczytaj README i AGENTS.md. Zainstaluj, co trzeba, i zrenderuj film z folderu przyklad. Pokaż mi plik.`

Wynik to `przyklad/przyklad.mp4`: pół minuty technicznego filmu **bez głosu lektora**, z syntetycznymi piknięciami. Tak ma być; głos dochodzi później. Poza Twoim asystentem nie trzeba żadnego konta ani klucza.

Na czystym Macu pierwsze uruchomienie potrwa dłużej niż 10 minut, bo asystent doinstaluje kilka darmowych programów. Może poprosić o hasło do komputera i o zgodę na komendy. Silnik sprawdzaliśmy tylko na Macu.

**Chcesz zrobić własny film**

Przeczytaj [`szablony/zamowienie-filmu.md`](szablony/zamowienie-filmu.md) (dwie minuty) i wyślij asystentowi wiadomość z części „Wiadomość, od której można zacząć”.

**Nie interesują Cię filmy, tylko jak pracować z AI**

Cztery rozdziały w tej kolejności: [podejście na co dzień](docs/12-praca-z-ai-na-co-dzien.md), [modele](docs/03-modele-do-czego.md), [T3 Code](docs/13-t3-code-w-praktyce.md), [skille](docs/07-skille-i-wtyczki.md). Potem skopiuj [`szablony/AGENTS-startowy.md`](szablony/AGENTS-startowy.md) do swojego projektu.

**Chcesz, żeby Twoje AI pracowało jak nasze**

Powiedz mu: `Przeczytaj docs/09-bramki-jakosci.md, docs/12-praca-z-ai-na-co-dzien.md i folder szablony/ w tym repozytorium i zaproponuj, co z tego wpisać do reguł mojego projektu.`

## Co jest w środku

### Silnik i filmy

| Gdzie | Co |
|---|---|
| [`przyklad/`](przyklad/) | Cały silnik i mały film techniczny (około 30 s), który buduje się bez kluczy |
| [`intro/`](intro/) | Źródła filmu z góry tej strony: pełniejszy przykład z prawdziwym głosem |
| [`dzwieki/`](dzwieki/) | Generator efektów i muzyki oraz dźwięki zastępcze |

### Know-how

| Rozdział | O czym | Dla kogo |
|---|---|---|
| [01 Jak działa silnik](docs/01-jak-dziala-silnik.md) | Składnia: tekst lektora, sceny, pomocniki animacji | dla Twojego AI |
| [02 Proces produkcji](docs/02-proces-produkcji.md) | Dziesięć kroków od zamówienia do gotowego filmu | dla Ciebie |
| [03 Modele: który do czego](docs/03-modele-do-czego.md) | Podział ról, panel trzech modeli, ceny | dla Ciebie |
| [04 Narzędzia i konta](docs/04-narzedzia-i-konta.md) | Co zainstalować, co jest płatne | dla Ciebie |
| [05 Głos, efekty, muzyka](docs/05-glos-dzwiek-muzyka.md) | Lektor, głosy postaci, głośność, licencje | dla obu |
| [06 Pułapki](docs/06-pulapki.md) | Lista rzeczy, na których się wyłożyliśmy | dla obu |
| [07 Skille i wtyczki](docs/07-skille-i-wtyczki.md) | Z 822 zostało zero: co było używane i dlaczego | dla Ciebie |
| [08 Strony i animacje](docs/08-strony-i-animacje.md) | Ładniejsze strony, ruch na stronach, strona wyboru | dla obu |
| [09 Bramki jakości](docs/09-bramki-jakosci.md) | Dwie procedury: zanim zaczniesz i zanim oddasz | dla Twojego AI |
| [10 Jak pytać](docs/10-jak-pytac.md) | Zgłoszenia: jak Ty albo Twoje AI zadajecie pytania | dla obu |
| [11 Co z czym łączyć](docs/11-co-z-czym-laczyc.md) | Osiem przepisów na wideo i audio: awatar, prawdziwe nagrania, klip z rozmowy, reklama 15 s i inne | dla Ciebie |
| [12 Praca z AI na co dzień](docs/12-praca-z-ai-na-co-dzien.md) | Jeden plik reguł, pamięć w plikach, rytm dnia, start od zera | dla Ciebie |
| [13 T3 Code w praktyce](docs/13-t3-code-w-praktyce.md) | Wątki, zlecanie pracy innym modelom, zadania cykliczne, narzędzia | dla Ciebie |
| [14 Przepisy poza wideo](docs/14-przepisy-poza-wideo.md) | Poranna strona decyzji, codzienny przegląd rynku, nagrania spotkań, folder klienta i inne | dla Ciebie |

### Gotowe teksty

| Plik | Co |
|---|---|
| [`AGENTS.md`](AGENTS.md) | Reguły, które Twój asystent czyta sam, gdy otworzysz go w tym folderze |
| [`szablony/zamowienie-filmu.md`](szablony/zamowienie-filmu.md) | Jak zamówić film i jak dawać uwagi |
| [`szablony/zlecenia-dla-modeli.md`](szablony/zlecenia-dla-modeli.md) | Sześć zleceń: research, pomysły, krytyka, wykonanie, test od zera, ocena filmu |
| [`szablony/README-filmu.md`](szablony/README-filmu.md) | Opis filmu: fakty, materiały, decyzje, niesprawdzone |
| [`szablony/AGENTS-startowy.md`](szablony/AGENTS-startowy.md) | Punkt wyjścia do pliku reguł w Twoim własnym projekcie |

## Pięć rzeczy, które warto wynieść, nawet jeśli nie zrobisz żadnego filmu

1. **Jeden model prowadzi, inny wykonuje, trzeci ogląda i słucha.** Kod jednego sprawdza drugi, który nie zna jego uzasadnień. [03](docs/03-modele-do-czego.md)
2. **Dowodem jest wynik obejrzany w docelowej postaci**, a nie „zrobione”. [09](docs/09-bramki-jakosci.md)
3. **Z 822 zainstalowanych skilli realnie używanych było kilkanaście**, a filmy powstały bez żadnego. Więcej dała krótka lista własnych reguł dopisywanych po wpadkach. [07](docs/07-skille-i-wtyczki.md)
4. **Model dopowiada i zapomina, że dopowiedział.** Każda jego decyzja ma być oznaczona jako jego. [06](docs/06-pulapki.md)
5. **Limit dwóch tur poprawek** i asystent, który mówi „to pogorszy film”, zanim zrobi zmianę. [02](docs/02-proces-produkcji.md)

## Uruchom przykład ręcznie

Potrzebujesz: Node.js 22 lub nowszego, Pythona 3.9 lub nowszego i FFmpeg (z `ffprobe`). Na Macu wszystkie trzy instaluje `brew install node python ffmpeg`. Sprawdzone tylko na Macu.

Komendy wpisuje się w Terminalu, w folderze repozytorium. Jeśli nie wiesz, co to znaczy, poproś o to asystenta, jak w „Zacznij tutaj”.

```sh
npm install                           # może wypisać ostrzeżenie o esbuild; nie przeszkadza
python3 dzwieki/zastepcze.py          # zastępcze efekty i podkład
cd przyklad
./film/hf.sh browser ensure           # znajduje albo pobiera przeglądarkę do renderu
python3 narzedzia/klip_testowy.py     # wzór testowy do sceny z wideo
python3 narzedzia/probny_lektor.py    # „lektor” z ciszy, z czasami słów
python3 film/build.py                 # składa projekt
python3 narzedzia/sprawdz_tekst.py    # kontrola napisów
./film/hf.sh render film -o przyklad.mp4 -w 2
```

Wynik: `przyklad/przyklad.mp4`, pion 1080×1920. Render trwa u nas około pół minuty.

HyperFrames zbiera anonimowe statystyki użycia. Wyłącza je `export HYPERFRAMES_NO_TELEMETRY=1` przed komendami.

## Z prawdziwym głosem

Potrzebne jest konto ElevenLabs z kluczem API i identyfikator wybranego głosu.

```sh
export ELEVENLABS_API_KEY=...         # albo obie linijki w pliku .env w głównym folderze repozytorium
export ELEVENLABS_VOICE_ID=...        # skąd wziąć klucz i identyfikator głosu: docs/04-narzedzia-i-konta.md
cd przyklad
python3 lektor/nagraj.py              # nagrywa brakujące rozdziały
python3 lektor/nagraj.py c01          # nagrywa wskazany rozdział od nowa
python3 lektor/nagraj.py --stt        # kontrolna transkrypcja nagrań
python3 film/build.py && ./film/hf.sh render film -o przyklad.mp4 -w 2
```

Próbne nagrania trzeba najpierw usunąć (`rm lektor/c*.json lektor/c*.mp3`) albo podać identyfikatory rozdziałów, bo `nagraj.py` bez argumentów nagrywa tylko brakujące. Sześć krótkich rozdziałów przykładu (163 znaki) kosztowało nas około 70 kredytów.

Prawdziwe efekty i muzykę generuje `dzwieki/dzwieki.py` (z głównego folderu repozytorium, na tym samym kluczu):

```sh
python3 dzwieki/dzwieki.py                       # nic nie generuje, wypisuje listę nazw
python3 dzwieki/dzwieki.py click-a whoosh-c      # te dwa efekty od nowa (zastąpią zastępcze)
python3 dzwieki/dzwieki.py podklad               # podkład muzyczny, dwie minuty
```

To kosztuje kredyty, a muzyka dużo więcej niż efekty, dlatego skrypt bez nazw niczego nie generuje. Opisy dźwięków są na górze skryptu i tam się je zmienia. Sprawdziliśmy generowanie jednego efektu; muzyki w tej wersji repozytorium nie generowaliśmy.

## Własny film

1. Skopiuj folder `przyklad/` i wklej go pod nową nazwą w tym samym głównym folderze (obok `przyklad/` i `dzwieki/`), inaczej silnik nie znajdzie dźwięków. Usuń z kopii sceny i nagrania przykładu.
2. Napisz `lektor/tekst.json`.
3. Zbuduj obraz na próbnym lektorze, scena po scenie w `film/src/`.
4. Nagraj głos dopiero, gdy tekst przestał się zmieniać.
5. Zrenderuj i obejrzyj plik.

W praktyce robi to asystent. Ty piszesz zamówienie i oglądasz.

## Czego tu nie ma

- Naszych postaci, głosów, scenariuszy i gotowych filmów (poza intrem). Przykład ma neutralnego robota i jest techniczny: pokazuje mechanizmy silnika, a nie gotową rolkę. Jak wygląda dopracowany film, widać w `intro/`.
- Kodu do przepisów z rozdziałów 11 i 14. Są opisane tak, żeby dało się je odtworzyć; o kod pytaj przez zgłoszenia.
- Nagranych dźwięków. Efekty w przykładzie są syntetyczne i brzmią jak piknięcia; prawdziwe generujesz na swoim koncie.
- Formatów innych niż pion 1080×1920.
- Gwarancji, że zadziała poza Makiem. Nie sprawdzaliśmy.

## Pytania

Przez zgłoszenia (zakładka Issues) w tym repozytorium. Zasady i gotowe polecenie dla Twojego AI: [`docs/10-jak-pytac.md`](docs/10-jak-pytac.md).

## Licencje i zasady

- To repozytorium jest prywatne i dostępne na zaproszenie. Nie przekazuj dostępu ani kopii dalej bez pytania.
- Pracuj na własnej kopii na swoim komputerze. Nie zapisuj swoich filmów ani zmian z powrotem na GitHubie; powiedz asystentowi wprost: „niczego nie wysyłaj na GitHuba”. Do rozmowy służą zgłoszenia.
- Kod i teksty możesz używać i przerabiać we własnych filmach i projektach, także komercyjnych. Jeśli chcesz je publikować albo sprzedawać jako materiał szkoleniowy, zapytaj autora.
- HyperFrames: Apache 2.0. GSAP: darmowa licencja GSAP (także do użytku komercyjnego, z zastrzeżeniem dotyczącym narzędzi konkurujących z Webflow), instalowany z npm. Czcionki w folderach `assets/fonts/`: SIL OFL, pliki licencji są obok.
