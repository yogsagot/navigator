# Znaczniki

Wtyczka tags pozwala oznaczać pliki i katalogi własnymi słowami („praca”, „faktury”, „do przeczytania”) i znajdować
je potem według znacznika. Znaczniki są te same, których używa Dolphin z KDE: przechowuje się je przy każdym pliku w
jego atrybucie rozszerzonym `user.xdg.tags`, więc znacznik nadany w Navigatorze widać w Dolphinie i na odwrót, a przy
kopiowaniu lub przenoszeniu na dysk tego samego rodzaju wędrują razem z plikiem.

## Wyświetlanie znaczników

- Nazwa ze znacznikami ma w panelach `•` za sobą.
- Okno *Ustawienia kolumn* (`Alt+K`) ma dla widoku szczegółowego kolumnę *Znaczniki*, początkowo wyłączoną, która
  wymienia znaczniki każdego pliku.
- `Alt+B` (kolejność sortowania) ma *wg znaczników*: najpierw pliki ze znacznikami, pogrupowane według znaczników,
  pliki bez znaczników na końcu.

## Oznacz pliki

Zaznacz pliki (albo ustaw kursor na jednym) i wybierz `Narzędzia > Wtyczki > Znaczniki > Oznacz...` albo
*Znaczniki...* w menu prawego przycisku myszy panelu (pod *Wtyczki*). Okno pokazuje znaczniki wspólne dla wszystkich
plików, rozdzielone przecinkami. Zmień je i naciśnij `Enter`:

- dodany znacznik zostaje dodany do każdego zaznaczonego pliku;
- usunięty znacznik zostaje zdjęty z każdego zaznaczonego pliku;
- pozostałe znaczniki każdego pliku zostają bez zmian.

Wyczyszczenie wiersza zdejmuje wspólne znaczniki. Znacznik nie może zawierać przecinka.

Znaczniki są zapisywane tak jak atrybuty plików (`Alt+E`), więc wtyczka strzegąca plików może na to nie pozwolić, a
tam, gdzie brakuje uprawnień, proponowane jest *Jako root*. `Plik > Cofnij` (`Ctrl+Z`) przywraca znaczniki do
poprzedniego stanu.

## Szukaj wg znacznika

`Narzędzia > Wtyczki > Znaczniki > Szukaj wg znacznika...` pyta o znacznik i wyświetla każdy plik i katalog w
katalogu panelu i poniżej, który go ma, bez względu na wielkość liter (`Red` znajduje `red`). Lista jest listą
wyników wyszukiwania, jak w *Znajdź plik*: pracuj z plikami jak w każdym panelu, a `..` prowadzi z powrotem.

## Gdzie działają znaczniki

Tylko w plikach na dysku tego komputera i tylko tam, gdzie system plików przechowuje atrybuty rozszerzone. Typowe
systemy plików Linuksa to robią (ext4, Btrfs, XFS oraz tmpfs w nowszych jądrach); dyski FAT i exFAT nie, a niektóre
udziały sieciowe również nie. Plik w takim miejscu po prostu nie ma znaczników. Nie mają ich też archiwa ani
panele zdalne.
