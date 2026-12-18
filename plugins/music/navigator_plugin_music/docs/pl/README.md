# Muzyka

Wtyczka music odczytuje tagi utworów – MP3, FLAC, Ogg, Opus, M4A i innych – pokazuje je w panelach, zmienia według
nich nazwy utworów i pozwala je edytować.

## W panelach

Okno *Ustawienia kolumn* (`Alt+K`) ma dla widoku szczegółowego *Wykonawca*, *Album*, *Tytuł*, *Nr utworu* (`3/12`) i
*Długość* (`3:45`), na początku wszystkie wyłączone. `Alt+B` (kolejność sortowania) ma *wg albumu i utworu*: według
wykonawcy albumu, albumu, płyty i utworu, tak jak album jest odtwarzany.

Utwory są odczytywane tylko wtedy, gdy widać jedną z tych kolumn albo panel jest posortowany według albumu, więc
katalog, w którym się z nich nie korzysta, nic nie kosztuje.

## Zmiana nazw wg tagów

Zaznacz utwory i wybierz `Narzędzia > Wtyczki > Tagi muzyczne > Zmień nazwy wg tagów...` (także w
`Plik > Narzędzia nazw`). Otwiera to okno zmiany nazw grupy (`Alt+A`) z tagami każdego utworu jako polami maski
nazwy, zaczynając od `[F:track] - [F:title]`: `track01.mp3` staje się `01 - Hells Bells.mp3`. Maskę można dowolnie
zmienić:

| Pole | Co wstawia |
|---|---|
| `[F:artist]`, `[F:albumartist]` | Wykonawcę, wykonawcę albumu |
| `[F:album]`, `[F:title]`, `[F:genre]` | Album, tytuł utworu, jego gatunek |
| `[F:track]`, `[F:disc]` | Numer utworu, na dwie cyfry (`03`); numer płyty |
| `[F:year]` | Rok |

`/` w tagu (`AC/DC`) staje się `_`, a utwór bez danego tagu zostawia to pole puste. Wszystko, co robi okno, jest
dostępne: podgląd każdej nowej nazwy, kontrole i `Ctrl+Z`.

## Edycja tagów

`Narzędzia > Wtyczki > Tagi muzyczne > Edytuj tagi...` albo *Muzyka: edytuj tagi...* w menu prawego przycisku myszy
na utworze (pod *Wtyczki*) pokazuje tytuł, wykonawcę, album, wykonawcę albumu, rok, numer utworu, płytę i gatunek.
Gdy zaznaczonych jest kilka utworów, pole pokazuje to, co mają wszystkie, a jest puste tam, gdzie się różnią:
zapisywane są tylko zmienione pola, do każdego zaznaczonego utworu. Opróżnienie pola, które miały wszystkie, usuwa
ten tag.

Utwory są zapisywane w osobnym wątku, przy wielu z oknem postępu. `Plik > Cofnij` (`Ctrl+Z`) przywraca stare tagi.

Wtyczka potrzebuje pakietu Pythona `mutagen`; bez niego polecenia są wyszarzone i o tym informują.
