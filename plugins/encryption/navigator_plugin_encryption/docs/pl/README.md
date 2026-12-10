# Szyfrowanie

*Plik > Kodowanie > Szyfrowanie* szyfruje i odszyfrowuje pliki za pomocą GnuPG (`gpg`) lub `age`. Program, który
nie jest zainstalowany, jest wyszarzony.

![Okno Szyfruj pliki: program, hasło lub klucze odbiorców i dwie opcje](shots/encryption.svg)

*Zaszyfruj* działa na zaznaczonych plikach i wszystkim wewnątrz zaznaczonych katalogów. Każdy plik jest
zapisywany obok siebie jako `NAME.gpg` lub `NAME.age`.

- *Program* to *GnuPG (gpg)* lub *age*.
- *Szyfruj dla*: *Hasło*, wpisywane dwukrotnie, albo *Klucze odbiorców*. Odbiorców rozdziela się spacjami:
  identyfikatory kluczy lub odciski dla gpg, klucze lub pliki kluczy dla age. *Klucze* wybiera spośród kluczy gpg.
- *ASCII armor* zapisuje zaszyfrowane pliki jako tekst; gpg nadaje im nazwy `NAME.asc`.
- *Usuń oryginały* usuwa każdy plik, gdy tylko zostanie zapisana jego zaszyfrowana kopia.

*Odszyfruj* działa na zaznaczonych zaszyfrowanych plikach albo na pliku pod kursorem i zapisuje każdy z powrotem
obok siebie pod nazwą bez końcówki. O hasło program pyta tylko wtedy, gdy plik go wymaga, i tylko raz dla
wszystkich.
