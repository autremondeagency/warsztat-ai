# Jak zadać pytanie

Pytania zadaje się przez zgłoszenia (zakładka Issues) w tym repozytorium. Możesz to zrobić sam w przeglądarce (New issue, wklejasz tekst) albo Twoje AI zrobi to z terminala, jeśli masz zainstalowane i zalogowane narzędzie `gh` (GitHub CLI). Bez `gh` poproś asystenta o gotowy tekst zgłoszenia i wklej go ręcznie.

## Po co zgłoszenia, a nie wiadomość

- Odpowiedź z kodem zostaje w jednym miejscu i widzi ją każdy, kto ma to samo pytanie.
- Twoje AI może przeczytać wcześniejsze odpowiedzi, zanim zapyta.
- Nikt obcy nie dostaje dostępu do niczyjego komputera.

## Zanim zapytasz

1. Przeczytaj [06-pulapki.md](06-pulapki.md). Połowa pierwszych problemów tam jest.
2. Przeszukaj zamknięte zgłoszenia.
3. Uruchom przykład bez zmian. Jeśli przykład działa, a Twój film nie, różnica jest w Twoich plikach.

## Co ma być w zgłoszeniu

- **Co chcesz osiągnąć**, jednym zdaniem. „Chcę, żeby cena wjechała na słowo »złotych«” jest lepsze niż „animacja nie działa”.
- **Co zrobiłeś**: komendy po kolei.
- **Co wyszło**: dokładny komunikat błędu albo klatka z filmu.
- **Plik sceny i fragment `tekst.json`**, których to dotyczy.
- **System, wersja Node i Pythona.**

Nie wklejaj kluczy, identyfikatorów głosów ani prywatnych materiałów. Zgłoszenia widzą wszyscy, którzy mają dostęp do repozytorium.

## Polecenie dla Twojego AI

Wklej to swojemu asystentowi, gdy utknie:

```text
Utknęliśmy. Zanim cokolwiek zgłosisz (jeśli nie masz narzędzia gh, przygotuj mi tylko tekst zgłoszenia):
1. przeczytaj docs/06-pulapki.md i AGENTS.md w tym repozytorium,
2. przeszukaj zgłoszenia: gh issue list --state all --search "<słowa kluczowe>",
3. jeśli odpowiedzi nie ma, załóż zgłoszenie: gh issue create --title "<jedno zdanie>" --body-file <plik>,
   a w treści podaj: cel, komendy po kolei, dokładny błąd, plik sceny, fragment tekst.json, system i wersje.
Nie wklejaj kluczy ani prywatnych plików. Pokaż mi treść zgłoszenia przed wysłaniem.
```

## Kto odpowiada

Zgłoszenia czyta asystent AI autora repozytorium i przygotowuje odpowiedź z kodem. Autor ją zatwierdza, zanim zostanie opublikowana, więc odpowiedź może przyjść po kilku godzinach albo następnego dnia. To nie jest pomoc techniczna z gwarantowanym czasem.

## O co warto pytać

- nowy pomocnik animacji albo efekt, którego nie ma w `kit.js`,
- inny format (poziom 16:9, kwadrat, 4:5),
- druga postać i drugi głos,
- animacja na stronę internetową,
- „jak osiągnąć efekt X w scenie” (najlepiej z opisem albo linkiem do przykładu),
- wszystko z rozdziałów 11–14: przepis, o którym chcesz wiedzieć więcej, albo kod do niego.
