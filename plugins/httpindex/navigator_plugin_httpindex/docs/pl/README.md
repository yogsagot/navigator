# Katalogi HTTP

Wtyczka Katalogi HTTP otwiera w panelu listę katalogu serwera WWW: strony, które Apache, nginx, lighttpd, Caddy lub `python -m http.server` tworzą z katalogu, takie jak serwer lustrzany dystrybucji, pliki do pobrania z serwera budowania czy udostępniony folder kolegi. Ich pliki są wyświetlane tak jak pliki katalogu. `F3` wyświetla jeden z nich, `F5` kopiuje pliki na zewnątrz do drugiego panelu, a `Enter` wchodzi do katalogu.

## Otwieranie

- `Narzędzia > Połączenie > Katalog HTTP...` lub *Katalog HTTP...* w sekcji *Połączenie* listy `Alt+F1`/`Alt+F2`: wpisz adres, na przykład `https://mirror.example.org/pub/`.
- Z wiersza poleceń przy uruchamianiu: `nav https://mirror.example.org/pub/`.

`Alt+H` (Rozłącz) zamyka je, tak jak każde połączenie.

## Co jest wyświetlane

Nazwy pochodzą z odnośników na stronie: każdy odnośnik do czegoś w tym katalogu jest pozycją, a odnośnik kończący się na `/` jest katalogiem. Odnośniki prowadzące gdzie indziej, odnośniki sortujące strony i jej katalog nadrzędny są pomijane. Czas i rozmiar są takie, jak pokazuje strona. Wiele serwerów zaokrągla rozmiar (`12K`), więc rozmiary w panelu mogą być przybliżone; przy wyświetlaniu lub kopiowaniu używany jest dokładny rozmiar podany przez serwer.

`F3` odczytuje duży plik po kawałku, jeśli serwer na to pozwala, więc duży plik otwiera się od razu. W przeciwnym razie plik jest najpierw pobierany w całości. Nic nie można zapisać: kopiowanie do panelu, usuwanie, zmiana nazw i tworzenie katalogów są wyszarzone.

## Hasła

Serwer, który prosi o hasło, wymaga loginu w adresie: `https://ann@files.example.org/private/`. Navigator pyta wtedy o hasło, a *Zapisz w pęku kluczy* przechowuje je w pęku kluczy pulpitu. Jest ono wysyłane tylko do tego serwera i nie jest przekazywane tam, dokąd serwer przekierowuje.

Do wszystkiego, co wymaga hasła, wybieraj adresy `https://`: przez `http://` hasło jest przesyłane bez szyfrowania.
