# Projekty

![Projekt: drzewo jego folderu po lewej, dwa pliki w kartach i tekst drugiego z nich](shots/project.svg)

*Plik > Projekty > Otwórz* wybiera folder z [drzewa](../trees.md#zmiana-katalogu) i otwiera go jako projekt: okno
edytora z plikami folderu w drzewie po lewej i kartą dla każdego otwartego pliku nad tekstem. Folder może być na
dysku albo gdziekolwiek, dokąd sięga panel, na przykład na serwerze SFTP, w archiwum lub w kontenerze; plik z innego
napędu jest pobierany i odsyłany z powrotem przy zapisie, tak jak robi tam `F4`.

| Klawisz lub mysz | Co robi |
|---|---|
| `Enter` lub dwukrotne kliknięcie pliku w drzewie | Otwiera go w karcie albo wysuwa jego kartę na wierzch |
| `Enter` na katalogu, `+`, `-` | Otwiera lub zamyka gałąź |
| `Alt+F1` | Przechodzi między drzewem a tekstem |
| `Ctrl+Tab`, `Ctrl+Shift+Tab` | Następna karta, poprzednia |
| Kliknięcie karty | Pokazuje jej plik |
| Kliknięcie `×` karty | Zamyka ją; jeśli tekst zmieniono, najpierw pyta |
| Przeciąganie karty | Przesuwa ją wzdłuż paska |
| Kliknięcie karty prawym przyciskiem | *Zamknij*, *Zamknij wszystkie*, *Zamknij pozostałe* |
| Przeciąganie linii między drzewem a tekstem | Poszerza lub zwęża drzewo; dwukrotne kliknięcie przywraca je |
| `Ctrl+R`, `Ctrl+H` w drzewie | Ponownie wczytuje drzewo; pokazuje lub ukrywa pliki z kropką |

Każda karta ma własny kursor, blok, znaczniki i historię cofania, a `F2`, szukanie i menu *Edytor* działają na
pokazanej karcie. `Ctrl+F2` zapisuje każdą zmienioną kartę. Zamknięcie okna pyta po kolei o każdy zmieniony plik.

*Plik > Projekty > Lista* wypisuje wcześniej otwierane projekty, od najnowszego, tak jak lista plików edytowanych
wcześniej (`Space` przypina jeden, `Delete` go zapomina). Projekt otwiera się ponownie tak, jak go zostawiono: jego
karty, ta pokazana, miejsce w każdym pliku, szerokość drzewa i jego otwarte gałęzie. Pięć ostatnio otwartych
projektów jest też wymienionych na końcu samego menu *Projekty*, ponumerowanych od `1` do `5`.
