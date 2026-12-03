# Archiwa

Navigator pokazuje archiwum jak katalog: `Enter` na pliku zip lub tar wchodzi do jego wnętrza, a znajdujące się
w nim pliki można przeglądać i kopiować na zewnątrz jak wszystkie inne. Ta strona opisuje otwieranie, tworzenie i
rozpakowywanie archiwów.

## Otwieranie archiwum

![Plik zip otwarty w panelu w widoku szczegółowym: jego katalogi i pliki z rozmiarem, rozmiarem po spakowaniu, stopniem kompresji i datą oraz rozmiar po spakowaniu i stopień kompresji pliku pod kursorem](shots/open-archive.svg)

`Enter` lub `Ctrl+PgDn` na archiwum wchodzi do jego wnętrza; `..` na jego szczycie wychodzi z powrotem. `Enter`
rozpoznaje archiwum po nazwie: `.zip`, `.tar.gz`, `.7z`, `.deb` i podobnych. *Plik > Archiwum > Otwórz archiwum*
albo `Ctrl+PgDn` otwiera plik pod kursorem jako archiwum bez względu na jego nazwę; w ten sposób można zajrzeć do
biblioteki statycznej (`.a`) albo do AppImage, który `Enter` by uruchomił. Gdy na stronie [Panele
plików](settings.md#panele-plików) ustawień pole *ENTER otwiera archiwa* nie jest zaznaczone, robi to tylko
`Ctrl+PgDn`.

Wewnątrz archiwum `F5` kopiuje pliki na zewnątrz. Tam, gdzie format pozwala na zmiany, `F8` usuwa pliki, a pliki
można też kopiować do środka. Widok szczegółowy pokazuje rozmiar każdego pliku po spakowaniu i stopień jego
kompresji.

| Format | Czego wymaga | Czy można zmieniać |
|---|---|---|
| ZIP, TAR oraz TAR spakowany gzip, bzip2 lub xz | Niczego | Tak |
| Pojedynczy plik spakowany gzip, bzip2, xz lub lzma | Niczego | Tylko ten jeden plik |
| TAR lub pojedynczy plik spakowany zstd | Programu `zstd`, przed Pythonem 3.14 | Tak; pojedynczy plik — tylko ten plik |
| 7Z | 7-Zip (`7z`, `7zz` lub `7za`) | Tak |
| RAR | `unrar` albo `7z` lub `7zz` z 7-Zip | Tylko z `rar` firmy RARLAB |
| Pakiety Debiana i RPM, CPIO, biblioteki statyczne (`.a`) | Niczego | Nie |
| Obrazy SquashFS i AppImage | `unsquashfs` z squashfs-tools | Nie |

Gdy brakuje programu, `Enter` podaje, który należy zainstalować, zamiast uruchamiać plik. Archiwum chronione
hasłem pyta o nie.

## Testowanie archiwum

*Plik > Archiwum > Testuj archiwum* wewnątrz archiwum odczytuje do końca wybrane pliki i sprawdza każdy z nich,
albo całe archiwum, gdy kursor jest na `..` i nic nie jest zaznaczone. Plik, który nie przejdzie sprawdzenia,
zostaje wymieniony z nazwy. *Tylko testuj* w oknie [Rozpakuj pliki](#rozpakowywanie-plików) robi to samo z zewnątrz.

## Tworzenie archiwum

`Shift+F1` albo *Plik > Archiwum > Utwórz archiwum* pakuje wybór do nowego archiwum.

![Okno Utwórz archiwum: nazwa archiwum, jego typ, kompresja i trzy opcje](shots/create-archive.svg)

- *Do archiwum* to nazwa archiwum. Wiersz otwiera się z katalogiem drugiego panelu; nazwa bez katalogu tworzy
  archiwum w bieżącym. *Drzewo* wybiera katalog z drzewa. Jeśli archiwum już istnieje, program pyta, czy do niego
  dodać, czy je zastąpić.
- *Typ archiwum* wybiera format. Końcówka nazwy podąża za typem, a wpisanie końcówki wybiera typ. Typ, który
  wymaga niezainstalowanego programu, jest wyszarzony, a wiersz nad przyciskami mówi, którego.
- *Kompresja* wymienia czas na rozmiar, od *Żadna* do *Ultra*. Poziomy, których format nie ma, są wyszarzone;
  zwykły TAR nie ma żadnego.
- *Hasło* szyfruje archiwum. Jest dostępne dla ZIP i 7Z, gdy zainstalowany jest 7-Zip, oraz dla RAR. Hasło
  trzeba wpisać drugi raz.

Opcje:

- *Zapisuj ścieżki* zachowuje w archiwum katalogi każdego pliku, a nie tylko jego nazwę.
- *Przenieś pliki* usuwa pliki, gdy tylko znajdą się w archiwum.
- *Idź za symlinkami* pakuje to, na co wskazuje dowiązanie, a nie samo dowiązanie.

## Rozpakowywanie plików

![Okno Rozpakuj pliki: dokąd rozpakować, zaznaczone pole Rozpakuj ze ścieżkami, Tylko testuj oraz przyciski OK, Anuluj, Drzewo i Pomoc](shots/extract.svg)

`Shift+F2` na archiwum albo *Plik > Archiwum > Rozpakuj archiwum* rozpakowuje je do podanego katalogu. Wewnątrz
archiwum *Rozpakuj do* rozpakowuje wybór.

- *Rozpakuj ze ścieżkami* tworzy katalogi archiwum. Bez tego każdy plik trafia bezpośrednio do katalogu
  docelowego.
- *Tylko testuj* sprawdza archiwum pod kątem błędów i niczego nie zapisuje.

*Drzewo* wybiera katalog docelowy z drzewa.
