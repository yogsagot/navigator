# Migawki

Wtyczka migawek pokazuje wcześniejsze wersje katalogu lub pliku, z migawek, które system plików już przechowuje:

| Rodzaj | Skąd pochodzą |
|---|---|
| snapper | Migawki Btrfs wykonane przez snapper (openSUSE, Fedora i inne), z ich datami i opisami |
| Timeshift | Migawki Timeshift, w trybie Btrfs i w trybie rsync (także na innym dysku) |
| ZFS | Migawki zbioru danych (dataset) ZFS |
| `.snapshot` | Migawki, które NetApp lub inny serwer plików udostępnia przez NFS lub SMB |

Nic nie jest zmieniane: migawki są tylko odczytywane, a odzyskanie czegoś to zwykłe kopiowanie.

## Poprzednie wersje

`Dysk > Wtyczki > Poprzednie wersje...` wyświetla migawki zawierające katalog aktywnego panelu, od najnowszej, z datą,
rodzajem, nazwą i opisem. Migawka wykonana, zanim katalog powstał, ma opis *(wtedy nie istniał)*. Wybierz jedną:
aktywny panel przechodzi do katalogu takiego, jaki był w tej migawce, a drugi panel do katalogu takiego, jaki jest
teraz. Aby przywrócić plik, skopiuj go na drugą stronę klawiszem `F5`.

Gdy panel jest już wewnątrz migawki, lista zaczyna się od *Bieżąca wersja*, co przenosi go z powrotem do katalogu
takiego, jaki jest teraz.

## Porównaj z migawką

`Dysk > Wtyczki > Porównaj z migawką...` pyta o migawkę w ten sam sposób, ustawia panele obok siebie i otwiera okno
*Synchronizacja*: każdy plik, który różni się między migawką a stanem obecnym, w głąb obu drzew. Jego `F5` kopiuje
wybraną stronę na drugą, jak w `Porównaj katalogi`.

## Wersje pliku

*Wersje tego pliku*, w menu prawego przycisku myszy pliku (pod *Wtyczki*), wyświetla kopię tego pliku w każdej
migawce, która ją ma, od najnowszej. Rozmiary i daty pokazują, które się różnią. `F3` wyświetla jedną, `F5` kopiuje ją
z powrotem, a `..` wraca do katalogu.

## Gdy nic nie zostanie znalezione

- Katalog leży w systemie plików bez migawek (ext4, XFS bez migawek LVM): nie ma czego pokazać.
- Migawki należą do użytkownika root. W openSUSE `/.snapshots` może czytać tylko root, i wtyczka to mówi, zamiast niczego nie
  znaleźć. Aby je zobaczyć, uruchom Navigator jako root albo pozwól swojemu użytkownikowi czytać migawki.
- Migawki ZFS są wyświetlane według nazwy bez zaglądania do nich, więc migawka wykonana, zanim katalog powstał, wychodzi
  na jaw dopiero, gdy ją otworzysz.
