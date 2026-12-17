# Cron

Dodatak cron u jednom prozoru prikazuje sve što se na ovom računalu pokreće po rasporedu: vaš vlastiti crontab, crontabove sustava (`/etc/crontab` i `/etc/cron.d`) te mjerače vremena (timere) sustava systemd, one sustava i vaše.

## Prozor

`Alati > Dodaci > Cron poslovi i mjerači vremena...` otvara ga. Svaki je redak posao ili mjerač, a prvi je onaj koji se sljedeći pokreće:

| Stupac | Što prikazuje |
|---|---|
| *Sljedeće* | Kada se sljedeći put pokreće, izračunato iz rasporeda (za mjerač, kako kaže systemd); `@reboot` za posao koji se pokreće pri pokretanju sustava |
| *Raspored* | Raspored crona (`*/15 * * * *`, `@daily`) ili *mjerač* |
| *Korisnik* | Kao tko se pokreće |
| *Izvor* | `crontab` za vaše, ime datoteke sustava ili jedinica mjerača (*(vaš)* za vaše vlastite) |
| *Naredba* | Što se pokreće ili usluga koju mjerač pokreće |

Opis alata retka kaže kada se mjerač zadnji put pokrenuo te u kojem je retku koje datoteke posao. Posao koji se po svom rasporedu više neće pokrenuti prikazan je zatamnjeno. `Ctrl+R` ponovno čita sve.

## Tipke

| Tipka | Što radi |
|---|---|
| `F4`, `Enter` | *Uredi*: vaš crontab ili datoteku sustava u kojoj je posao, u Navigatorovu uređivaču |
| `Ins` | *Nova*: vaš crontab u uređivaču, s retkom koji objašnjava kako se posao piše |
| `F3` | *Dnevnik*: dnevnik usluge mjerača, praćen u pregledniku (cron izlaz svojih poslova piše u zapisnik sustava ili ga šalje poštom) |
| `F5` | *Pokreni sada*: usluga mjerača pokreće se odmah; naredba cron posla stavlja se u naredbeni redak da je pročitate i pokrenete |

## Uređivanje vašeg crontaba

`F4` na jednom od vaših poslova (ili `Ins`) otvara vaš crontab u uređivaču. Kada ga spremite (`F2`), instalira se naredbom `crontab` i prozor ga ponovno čita. Ako ga cron odbije -- pogreška u rasporedu --, prikazuje se što je cron rekao i ništa se ne mijenja: ispravite redak i spremite ponovno.

Crontabovi sustava otvaraju se kakvi jesu; za njihovo spremanje treba root, što uređivač nudi (*Kao root*). Mjerač je jedinica sustava systemd: uredite ga u `Alati > Dodaci > Usluge` (`F4`).
