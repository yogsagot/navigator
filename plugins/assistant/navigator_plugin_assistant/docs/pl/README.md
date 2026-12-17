# Asystent

Wtyczka assistant prosi Claude, model AI firmy Anthropic, o wyjaśnianie plików, napisanie polecenia powłoki do tego,
co opiszesz, i pisanie opisów commitów. Wysyła coś tylko wtedy, gdy wybierzesz jedno z jej poleceń, a przed pierwszym
zapytaniem sesji mówi, co wyśle.

Potrzebny jest klucz API Anthropic z Claude Console (`console.anthropic.com`). Ustaw go w
`Opcje > Ustawienia > Asystent` pozycją *Klucz API...* albo w zmiennej środowiskowej `ANTHROPIC_API_KEY`. Jeśli
narzędzie wiersza poleceń Anthropic jest zalogowane (`ant auth login`), jest używane, gdy żaden klucz nie jest
ustawiony. Zapytania są rozliczane na koncie, do którego należy klucz.

## Polecenia

| Polecenie | Gdzie | Co robi |
|---|---|---|
| *Wyjaśnij ten plik* | `Narzędzia > Wtyczki > Asystent`, menu kontekstowe pliku (w sekcji *Wtyczki*) | Wysyła plik pod kursorem i otwiera wyjaśnienie Claude w podglądzie: czym jest plik, jak jest zbudowany, co się w nim wyróżnia |
| *Streść tego pliku* | Tak samo | Sedno pliku w kilku zdaniach i jego główne punkty |
| *Polecenie z opisu...* | `Narzędzia > Wtyczki > Asystent` | Pyta, co polecenie ma robić, i wstawia polecenie napisane przez Claude do wiersza poleceń, z notką mówiącą, co robi. **Nie jest uruchamiane**: przeczytaj je, w razie potrzeby zmień i sam naciśnij `Enter` |
| *Zaproponuj opis (Asystent)...* | Okno commitu wtyczki git, menu `Git` | Wysyła to, co jest w poczekalni (`git diff --cached`), i wstawia opis napisany przez Claude do wiersza opisu. Popraw go przed commitem |

Odpowiedzi *Wyjaśnij* i *Streść* to strony Markdown przechowywane w katalogu pamięci podręcznej Navigatora, więc można
je otworzyć ponownie z `Historia podglądu`.

## Co jest wysyłane

- *Wyjaśnij* i *Streść*: nazwa pliku i jego tekst. O plik większy niż limit w ustawieniach (początkowo 256 KiB)
  Navigator pyta: można wysłać jego początkową część albo nic. Pliki binarne nie są wysyłane.
- *Polecenie z opisu*: to, co wpisano, ścieżka katalogu aktywnego panelu, nazwa powłoki i systemu operacyjnego. Żadnych
  nazw plików ani zawartości plików.
- *Zaproponuj opis*: zmiany w poczekalni, do tego samego limitu.

Pierwsze zapytanie każdej sesji Navigatora pyta przed wysłaniem, podając, co zostanie wysłane, i model. Nic nie jest
wysyłane przy starcie Navigatora, przy wyświetlaniu katalogu ani przy podglądzie pliku.

Gdy model odmawia odpowiedzi, Navigator o tym informuje. Z Opus i Sonnet zapytanie zawiera mechanizm zastępczy po
stronie serwera Anthropic: jeśli jeden model odmówi ze względów bezpieczeństwa, odpowiada zamiast niego inny, wybrany
przez Anthropic, w ramach tego samego zapytania.

## Ustawienia

`Opcje > Ustawienia > Asystent`:

| Ustawienie | Co robi |
|---|---|
| *Model* | Claude Opus 5.5 (najbardziej zaawansowany, początkowo), Sonnet 5.5 (szybszy, za połowę ceny) albo Haiku 5.5 (najszybszy i najtańszy) |
| *Wysiłek* | Jak długo model myśli, zanim odpowie. Początkowo *Średni*; *Wysoki* jest wolniejszy i kosztuje więcej, *Niski* jest szybszy |
| *Limit wysyłki pliku* | Limit w KiB, powyżej którego Navigator pyta o plik |
| *Pytaj przed pierwszym zapytaniem sesji* | Wyłączone: o nic nie pyta, chyba że plik jest za duży |
| *Klucz API...* | Ustawia klucz, przechowywany w pęku kluczy pulpitu, gdy zaznaczono *Zapisz w pęku kluczy*, a w przeciwnym razie jawnym tekstem w `navigator.ini`. Pusty klucz go usuwa. Wiersz obok mówi, skąd pochodzi używany klucz |
