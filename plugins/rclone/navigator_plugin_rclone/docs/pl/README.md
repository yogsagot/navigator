# rclone

Wtyczka rclone otwiera w panelu dowolny zasób zdalny znany poleceniu `rclone` — Google Drive, OneDrive, Dropbox, Box, pCloud, Mega, Backblaze B2, serwer WebDAV i około siedemdziesięciu innych: możesz je przeglądać, wyświetlać i edytować pliki oraz kopiować je do środka i na zewnątrz klawiszem `F5`. Wymaga polecenia `rclone`; bez niego jej pozycja jest wyszarzona.

## Otwieranie zasobu zdalnego

`Narzędzia > Połączenie > Zdalny rclone...` (lub *Zdalny rclone* w sekcji *Połączenie* listy `Alt+F1`/`Alt+F2`) otwiera menedżer połączeń taki jak dla innych protokołów (strona pomocy *Połączenia*). Pod zapisanymi połączeniami wymienia każdy zasób zdalny skonfigurowany przez `rclone config`, wraz z jego rodzajem; wybierz jeden i *Połącz*. `Ctrl+R` odczytuje listę ponownie.

- *Zdalny* to nazwa zasobu zdalnego, dokładnie taka, jaką nadało mu `rclone config`.
- *Katalog* to miejsce, w którym startuje panel; puste oznacza katalog główny zasobu.
- *Konfiguruj...* uruchamia `rclone config` w oknie, aby skonfigurować zasoby zdalne, zmienić je lub usunąć.

Konfiguracja rclone przechowywana w postaci zaszyfrowanej pyta o swoje hasło raz; można je przechować w pęku kluczy pulpitu.

Z wiersza poleceń: `nav rclone://REMOTE/dir`.

## Co działa

Wyświetlanie listy plików, przeglądanie, edycja, kopiowanie do środka i na zewnątrz, tworzenie katalogów, zmiana nazw i usuwanie działają jak na dysku, o ile usługa na to pozwala: w zasobie zdalnym, który nie potrafi zmienić nazwy katalogu, katalog jest kopiowany, a oryginał usuwany.
