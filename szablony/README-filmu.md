# <Tytuł filmu>

<Format, np. pion 1080×1920, 30 kl./s, długość.> Zamówiony <data> (zamówienie słowo w słowo: `zrodla/brief.md`). Stan: wersja <N>, tura poprawek <X> z 2.

| Plik | Co to jest |
|---|---|
| `<nazwa>-v1.mp4` | gotowy film |
| `lektor/tekst.json` | tekst (<N> słów), głos <który> |
| `film/src/cNN.html` | sceny |
| `zrodla/` | brief, research, krytyki scenariusza, ocena renderu |

## Układ

1. **Hook:** <co widać i słychać w pierwszych 3 sekundach>
2. <scena>
3. <scena>
4. **Finał:** <puenta i wezwanie>

## Skąd są fakty

Sprawdzone <data>.

- <twierdzenie>: [źródło](<link>)
- <twierdzenie>: [źródło](<link>)

## Skąd są materiały

| Klip, zdjęcie, dźwięk | Źródło | Właściciel | Zgoda |
|---|---|---|---|
| <nazwa> | <link> | <kto> | <jest / nie ma> |

## Czego film nie pokazuje wprost

- <co zostało odtworzone, narysowane, zwolnione, wykadrowane albo zmontowane inaczej, niż wyglądało naprawdę>

## Decyzje

**Człowieka** (jego słowa albo wyraźne „tak”):

- <decyzja>

**Modelu, niepotwierdzone:**

- <decyzja i dlaczego>

## Jak coś zmienić

```sh
python3 lektor/nagraj.py <id>        # nagrywa wskazany rozdział od nowa
python3 film/build.py
python3 narzedzia/sprawdz_tekst.py
./film/hf.sh render film -o "$PWD/<nazwa>-v2.mp4" -w 2
```

## Co mówiły recenzje i co z tego zrobiliśmy

- Zrobione: <uwaga → zmiana>
- Odrzucone: <uwaga → powód w jednym zdaniu>

## Niesprawdzone

- <np. nikt poza modelem nie słuchał nowej muzyki; miejsca sklejenia pętli: 0:38, 1:16>
