# Kopie zapasowe

Wtyczka backups otwiera w panelu repozytoria [restic](https://restic.net) i [BorgBackup](https://www.borgbackup.org).
Migawki repozytorium są pokazane jako katalogi, a w każdej z nich jest to, co zapisała. `F3` pokazuje plik takim, jaki
był wtedy, a `F5` kopiuje pliki i katalogi do drugiego panelu: możesz odtworzyć tylko to, czego potrzebujesz, bez
odtwarzania całej migawki. Niczego w repozytorium nie można stąd zmienić.

Wtyczka sama uruchamia `restic` lub `borg`, więc ten, którego używasz, musi być zainstalowany. Gdy polecenia brakuje,
jego pozycja menu jest wyszarzona i podaje, co zainstalować.

## Otwieranie repozytorium

- `Narzędzia > Połączenie > Repozytorium restic...` lub `Repozytorium borg...`, albo te same pozycje w sekcji
  *Połączenie* listy `Alt+F1`/`Alt+F2`. Wpisz repozytorium tak, jak podałbyś je samemu narzędziu: katalog, na przykład
  `/srv/backup`, albo zdalne, na przykład `sftp:ann@nas:/srv/restic`, `s3:s3.amazonaws.com/bucket` lub
  `ssh://ann@nas/./borg`.
- Na katalogu repozytorium w panelu: w menu kontekstowym *Wtyczki > Otwórz jako repozytorium kopii*.

`Alt+H` (Rozłącz) zamyka je, tak jak każde połączenie.

## Co jest pokazywane

| Gdzie | Co |
|---|---|
| Katalog główny | restic: każda migawka, nazwana czasem jej wykonania i krótkim identyfikatorem (`2026-12-08_101500_ab12cd34`). borg: każde archiwum pod własną nazwą |
| Wewnątrz migawki | Pliki i katalogi, które zapisała, z rozmiarami, czasami i uprawnieniami; dowiązania pokazują, dokąd wskazywały |

restic wyświetla jeden katalog naraz, więc nawet ogromna migawka otwiera się szybko. borg potrafi wyświetlić archiwum
tylko w całości, więc pierwsze wejście do archiwum borg odczytuje wszystkie nazwy jego plików (jednorazowo: lista jest
zachowywana). Duże archiwum może to zająć chwilę.

`F3` najpierw pobiera cały plik, bo żadne z tych narzędzi nie potrafi odczytać części pliku.

## Hasła

Gdy repozytorium jest zaszyfrowane, Navigator pyta o jego hasło (borg nazywa je frazą hasła), a *Zapisz w pęku
kluczy* przechowuje je w pęku kluczy pulpitu. Do narzędzia trafia ono przez jego środowisko (`RESTIC_PASSWORD`,
`BORG_PASSPHRASE`), nigdy przez wiersz poleceń, który mogłyby zobaczyć inne programy.

Jeśli twoje środowisko już podaje narzędziu hasło (`RESTIC_PASSWORD_FILE`, `RESTIC_PASSWORD_COMMAND`,
`BORG_PASSCOMMAND` i podobne), o nic nie jest pytane.

Wtyczka czyta repozytoria restic bez ich blokowania (`--no-lock`), więc może je przeglądać w trakcie tworzenia kopii
zapasowej. Dla borg używany jest wiersz poleceń 1.x.
