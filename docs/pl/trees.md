# Drzewa katalogów

Drzewo pokazuje katalogi, a pod nimi, z wcięciem, katalogi, które się w nich znajdują.

| Klawisz | Co robi |
|---|---|
| `Up`, `Down` | Przesuwa kursor |
| `Right` | Rozwija katalog i wchodzi do niego |
| `Left` | Przechodzi do katalogu, w którym się znajduje |
| `+`, `-` lub `Space` | Rozwija lub zwija katalog |
| `*` | Rozwija wszystkie katalogi |
| `Enter` | Wybiera katalog |
| `Ctrl+S` | Wyszukiwanie: wpisz początek nazwy; `/` szuka dalej wewnątrz znalezionego katalogu |

Drzewo pokazuje ukryte katalogi, gdy pokazuje je panel (`Ctrl+H`).

## Drzewo obok panelu

`Ctrl+T` umieszcza drzewo w miejscu panelu, który nie jest aktywny. Drzewo podąża za aktywnym panelem, a panel za
drzewem: zatrzymanie kursora na katalogu w drzewie pokazuje ten katalog w panelu. Gdy pole *Autozmiana katalogu*
na stronie [Panele plików](settings.md#panele-plików) w ustawieniach jest odznaczone, robi to tylko `Enter`.

![Drzewo katalogów w miejscu panelu, a pod nim ścieżka katalogu i liczba jego plików](shots/tree-panel.svg)

## Zmiana katalogu

`Alt+T` otwiera drzewo w oknie, w którym wybiera się katalog aktywnego panelu. *Utwórz* tworzy katalog pod
kursorem, a *Odśwież* odczytuje drzewo ponownie.

![Okno Wybierz katalog: po lewej drzewo z kursorem na src, po prawej jego przyciski](shots/change-directory.svg)

## Okno drzewa

![Okno Drzewo katalogów: katalogi projektu, src rozwinięty i pod kursorem, a na dole liczba plików w nim i ich rozmiar](shots/tree-window.svg)

*Dysk > Drzewo katalogów* otwiera drzewo we własnym oknie na pulpicie, które pozostaje otwarte, gdy pracujesz
gdzie indziej. `Enter` na katalogu przenosi tam aktywny panel aktywnego menedżera plików. Okno ma własne menu
*Drzewo* z pozycjami *Odśwież* (`Ctrl+R`), *Szybkie szukanie* (`Ctrl+S`) i *Zamknij*; zamyka je też `Esc`.

## Rozmiary katalogów

*Dysk > Rozmiary katalogów* mierzy katalog aktywnego panelu i wyświetla jego zawartość według rozmiaru, dzięki
czemu widać, co zajmuje miejsce.

![Okno Rozmiary katalogów: rozmiar każdej pozycji, jej udział jako pasek i liczba zawartych w niej pozycji, od największej](shots/directory-sizes.svg)

| Klawisz | Co robi |
|---|---|
| `Enter`, `Right` | Wchodzi do katalogu |
| `Backspace`, `Left` | Wraca na zewnątrz |
| `Ctrl+N`, `Ctrl+S`, `Ctrl+E` | Sortuje według nazwy, rozmiaru, liczby pozycji; ponowne naciśnięcie odwraca kolejność |
| `Ctrl+A` | Przełącza między rozmiarem zawartości a miejscem zajętym na dysku |
| `F8`, `Del` | Usuwa, tak jak w panelu |
| `Ctrl+R` | Mierzy ponownie |
