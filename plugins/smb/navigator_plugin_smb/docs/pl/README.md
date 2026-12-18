# SMB (udział Windows)

Wtyczka SMB otwiera w panelu pliki udziału Windows lub Samba: możesz je przeglądać, wyświetlać i edytować oraz kopiować do środka i na zewnątrz klawiszem `F5`. Wymaga pakietu Pythona `smbprotocol`, który instaluje się razem z wtyczką.

## Otwieranie udziału

`Narzędzia > Połączenie > SMB (udział Windows)...` (lub *SMB* w sekcji *Połączenie* listy `Alt+F1`/`Alt+F2`) otwiera menedżer połączeń taki jak dla innych protokołów (strona pomocy *Połączenia*). Pierwsza nazwa w wierszu *Udział/katalog* to udział, a to, co po niej następuje, to katalog w jego wnętrzu: `public/docs`. Gdy wiersz zostanie pusty, panel wyświetla udziały serwera.

O hasło program pyta, gdy serwer go wymaga; można je przechować w pęku kluczy pulpitu. Bez pola *Login* Navigator łączy się jako gość albo z biletem Kerberos, który już masz.

Z wiersza poleceń: `nav smb://user@server/share/dir`.

## Co działa

Wyświetlanie listy plików, przeglądanie, edycja, kopiowanie do środka i na zewnątrz, tworzenie katalogów, zmiana nazw i usuwanie działają jak na dysku. Uprawnienia Windows nie są pokazywane ani zmieniane.
