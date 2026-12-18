# FTP

Wtyczka FTP otwiera w panelu pliki serwera FTP lub FTPS: możesz je przeglądać, wyświetlać i edytować oraz kopiować do środka i na zewnątrz klawiszem `F5`. Nie wymaga instalowania niczego: FTP jest częścią Pythona.

## Otwieranie serwera

`Narzędzia > Połączenie > FTP...` (lub *FTP* w sekcji *Połączenie* listy `Alt+F1`/`Alt+F2`) otwiera menedżer połączeń taki jak dla innych protokołów (strona pomocy *Połączenia*), z jednym dodatkowym wierszem:

- *Szyfruj przez TLS (FTPS)*: gdy jest zaznaczone, sesja i dane idą przez TLS (`ftps://`); gdy nie jest, przez zwykłe FTP (`ftp://`). W nowym połączeniu pole jest niezaznaczone.

Puste pole *Login* oznacza logowanie jako użytkownik anonimowy. O hasło program pyta, gdy serwer go wymaga; można je przechować w pęku kluczy pulpitu.

Z wiersza poleceń: `nav ftp://user@host/dir` lub `nav ftps://host/`.

## Co działa

Wyświetlanie listy plików, przeglądanie, edycja, kopiowanie do środka i na zewnątrz, tworzenie katalogów, zmiana nazw, usuwanie i zmiana uprawnień działają jak na dysku. Serwer, który wymienia swoje pliki poleceniem `MLSD`, podaje ich dokładne czasy; odpowiedź `LIST` starszego serwera jest odczytywana najlepiej, jak się da. Połączenie zerwane przez serwer jest nawiązywane ponownie.
