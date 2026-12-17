# Copii de rezervă

Pluginul backups deschide într-un panou depozite [restic](https://restic.net) și [BorgBackup](https://www.borgbackup.org).
Instantaneele unui depozit sunt afișate ca directoare, iar în fiecare se află ce a salvat. `F3` afișează un fișier așa
cum era atunci, iar `F5` copiază fișiere și directoare în celălalt panou: puteți restaura doar ce vă trebuie fără să
restaurați întregul instantaneu. Nimic dintr-un depozit nu poate fi modificat de aici.

Pluginul rulează el însuși `restic` sau `borg`, deci cel pe care îl folosiți trebuie să fie instalat. O comandă care
lipsește își face intrarea de meniu estompată, iar aceasta spune ce trebuie instalat.

## Deschiderea unui depozit

- `Utilitare > Legătură > Depozit restic...` sau `Depozit borg...`, ori aceleași intrări sub *Legătură* în lista
  `Alt+F1`/`Alt+F2`. Scrieți depozitul așa cum l-ați da unealtei: un director precum `/srv/backup` sau unul la
  distanță precum `sftp:ann@nas:/srv/restic`, `s3:s3.amazonaws.com/bucket` sau `ssh://ann@nas/./borg`.
- Pe directorul unui depozit dintr-un panou, în meniul de clic dreapta, *Pluginuri > Deschidere ca depozit de copii de
  rezervă*.

`Alt+H` (Deconectare) îl închide, ca pe orice legătură.

## Ce se afișează

| Unde | Ce |
|---|---|
| Rădăcina | restic: fiecare instantaneu, numit după momentul în care a fost făcut și după identificatorul său scurt (`2026-12-08_101500_ab12cd34`). borg: fiecare arhivă sub propriul nume |
| În interiorul unui instantaneu | Fișierele și directoarele pe care le-a salvat, cu dimensiunile, timpii și permisiunile lor; legăturile arată unde indicau |

restic listează câte un director, deci chiar și un instantaneu uriaș se deschide repede. borg poate lista o arhivă doar
în întregime, deci primul pas într-o arhivă borg citește toate numele de fișiere din ea (o singură dată: lista este
păstrată). O arhivă mare poate dura o vreme.

`F3` aduce mai întâi întregul fișier, deoarece niciuna dintre unelte nu poate citi doar o parte dintr-un fișier.

## Parole

Când depozitul este criptat, Navigator cere parola lui (borg o numește frază de acces), iar *Salvare în portchei* o
păstrează în portcheiul desktopului. Ea ajunge la unealtă prin mediul acesteia (`RESTIC_PASSWORD`, `BORG_PASSPHRASE`),
niciodată pe o linie de comandă pe care alte programe ar putea-o vedea.

Dacă mediul dumneavoastră îi dă deja unealtei parola (`RESTIC_PASSWORD_FILE`, `RESTIC_PASSWORD_COMMAND`,
`BORG_PASSCOMMAND` și altele asemenea), nu se cere nimic.

Pluginul citește depozitele restic fără să le blocheze (`--no-lock`), deci le poate răsfoi în timp ce rulează o copie
de rezervă. Pentru borg se folosește linia de comandă 1.x.
