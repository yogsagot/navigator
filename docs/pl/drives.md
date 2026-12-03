# Miejsca inne niż dysk

Panel może pokazywać więcej niż katalogi dysku. Gdziekolwiek się znajduje, pliki wyświetla się, edytuje, kopiuje i
usuwa w ten sam sposób.

## Archiwa

`Enter` na archiwum, na przykład pliku zip lub tar, wchodzi do niego tak, jakby było katalogiem. Pliki kopiuje się
z niego lub do niego klawiszem `F5`. Tworzenie i wypakowywanie opisuje strona [Archiwa](archives.md).

## Serwery, kontenery i urządzenia

*Narzędzia > Połączenie* otwiera panel na innej maszynie lub usłudze. Każda pozycja przechowuje listę nawiązanych
połączeń, aby można było połączyć się ponownie; jej okno opisuje strona [Połączenia](connections.md).

| Pozycja | Do czego daje dostęp |
|---|---|
| *SSH (SFTP)*, `Alt+F11` | Serwer przez SSH |
| *FTP* | Serwer FTP lub FTPS |
| *SMB* | Udział Windows |
| *S3* | Zasobnik (bucket) w S3 lub w zgodnej usłudze |
| *Kontener Docker*, *Kontener Podman* | Pliki wewnątrz działającego kontenera |
| *Urządzenie Android* | Telefon lub tablet, przez `adb` |
| *Zdalny rclone* | Dowolne zdalne miejsce skonfigurowane w `rclone`, na przykład Google Drive lub Dropbox |
| *Połączenie GVfs/KIO* | Wszystko, do czego sięga pulpit, na przykład telefon przez MTP lub serwer WebDAV |

Pozycja jest wyszarzona, gdy potrzebny jej program nie jest zainstalowany; jej podpowiedź podaje nazwę programu.

Tam, gdzie wymagany jest katalog, można też wpisać adres, na przykład `sftp://user@host/dir` lub
`smb://host/share`.

*Narzędzia > Zdalna powłoka* otwiera powłokę na serwerze, w kontenerze lub na urządzeniu. *Narzędzia > Rozłącz*,
`Alt+H`, zamyka połączenie; panel, który je pokazywał, wraca na dysk.

## Woluminy

*Dysk > Woluminy* wyświetla dyski i nośniki wymienne oraz montuje, odmontowuje i wysuwa je.

![Okno Woluminy: trzy woluminy z ich typem, stopniem zapełnienia, wolnym miejscem i rozmiarem](shots/volumes.svg)

### Obrazy dysków

`Enter` na obrazie dysku, pliku `.iso` lub `.img`, albo *Dysk > Montuj obraz* z kursorem na takim pliku montuje go
tylko do odczytu i otwiera w panelu. *Dysk > Odmontuj obraz*, wewnątrz obrazu lub na nim, odmontowuje go
z powrotem i przenosi panele, które były w jego wnętrzu, z powrotem do pliku obrazu. Wymaga to udisks2, które
działa na większości pulpitów; pole *ENTER montuje obrazy* na stronie [Panele plików](settings.md#panele-plików)
w ustawieniach wyłącza tę rolę klawisza `Enter`.

## Kosz

![Kosz w panelu: katalog i cztery usunięte pliki oraz skąd pochodzi plik pod kursorem i kiedy został usunięty](shots/trash.svg)

`F8` przenosi pliki z dysku do Kosza zamiast je usuwać, gdy na stronie [Panele plików](settings.md#panele-plików)
w ustawieniach zaznaczone jest pole *F8 przenosi do Kosza*. W oknie [Usuwanie](file-operations.md#usuwanie) zaznaczone
jest wtedy pole *Przenieś do Kosza*; odznacz je, aby usunąć pliki na dobre. [Cofnij](file-operations.md#cofanie),
`Ctrl+Z`, wycofuje ostatnie przeniesienie do Kosza.

*Dysk > Kosz* lub dwukrotne kliknięcie ikony kosza pokazuje pliki w Koszu w aktywnym panelu. Wiersz pod panelem
podaje, skąd pochodzi plik pod kursorem i kiedy został usunięty.

- *Plik > Przywróć z Kosza* odkłada wybrane pliki tam, skąd pochodzą.
- `F8` usuwa je tam na dobre.
- `F5` kopiuje je na zewnątrz, jak z każdego katalogu.

*Dysk > Opróżnij Kosz* usuwa na dobre wszystko, co jest w Koszu, po zadaniu pytania.

## Zakładki

`Alt+F1` i `Alt+F2` otwierają listę katalogów z zakładkami dla lewego i prawego panelu, a `Alt+C` dla aktywnego.
Klawisze listy opisuje strona [Zakładki](bookmarks.md).
