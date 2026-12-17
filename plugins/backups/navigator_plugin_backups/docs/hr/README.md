# Sigurnosne kopije

Dodatak backups otvara repozitorije alata [restic](https://restic.net) i [BorgBackup](https://www.borgbackup.org) na
ploči. Snimke repozitorija prikazuju se kao mape, a u svakoj je ono što je spremila. `F3` prikazuje datoteku onakvu
kakva je tada bila, a `F5` kopira datoteke i mape na drugu ploču: možete vratiti samo ono što vam treba, bez vraćanja
cijele snimke. Odavde se u repozitoriju ništa ne može promijeniti.

Dodatak sam pokreće `restic` ili `borg`, pa onaj koji koristite mora biti instaliran. Ako naredba nedostaje, njezina je
stavka izbornika zasivljena i kaže što treba instalirati.

## Otvaranje repozitorija

- `Alati > Veza > Repozitorij restic...` ili `Repozitorij borg...`, ili iste stavke pod *Veza* u popisu
  `Alt+F1`/`Alt+F2`. Upišite repozitorij onako kako biste ga dali alatu: mapu kao što je `/srv/backup` ili udaljeni
  repozitorij kao što je `sftp:ann@nas:/srv/restic`, `s3:s3.amazonaws.com/bucket` ili `ssh://ann@nas/./borg`.
- Na mapi repozitorija na ploči, stavka *Dodaci > Otvori kao repozitorij sigurnosnih kopija* u izborniku desnog klika.

`Alt+H` (Prekini vezu) zatvara ga, kao i svaku vezu.

## Što se prikazuje

| Gdje | Što |
|---|---|
| Korijen | restic: svaka snimka, nazvana po trenutku kad je napravljena i svom kratkom id-u (`2026-12-08_101500_ab12cd34`). borg: svaka arhiva pod svojim imenom |
| Unutar snimke | Datoteke i mape koje je spremila, s njihovim veličinama, vremenima i dozvolama; veze pokazuju kamo su upućivale |

restic ispisuje jednu po jednu mapu, pa se i golema snimka brzo otvara. borg može ispisati arhivu samo u cijelosti, pa
prvi korak u arhivu borg čita sva njezina imena datoteka (jednom: popis se zadržava). Velika arhiva može potrajati.

`F3` najprije dohvaća cijelu datoteku jer nijedan od dvaju alata ne može pročitati samo dio datoteke.

## Lozinke

Kada je repozitorij šifriran, Navigator traži njegovu lozinku (borg je zove zaporka), a *Spremi u privjesak ključeva*
čuva je u privjesku ključeva radne površine. Do alata dolazi kroz njegovo okruženje (`RESTIC_PASSWORD`,
`BORG_PASSPHRASE`), nikad u naredbenom retku koji bi drugi programi mogli vidjeti.

Ako vaše okruženje već daje alatu lozinku (`RESTIC_PASSWORD_FILE`, `RESTIC_PASSWORD_COMMAND`, `BORG_PASSCOMMAND` i
slično), ništa se ne pita.

Dodatak čita repozitorije restic bez zaključavanja (`--no-lock`), pa ih može pregledavati dok sigurnosno kopiranje
traje. Za borg se koristi naredbeni redak inačice 1.x.
