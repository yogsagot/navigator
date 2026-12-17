# Back-ups

De backups-plugin opent [restic](https://restic.net)- en [BorgBackup](https://www.borgbackup.org)-repository's in een
paneel. De snapshots van een repository worden als mappen getoond, en in elk staat wat het heeft bewaard. `F3` toont
een bestand zoals het toen was, en `F5` kopieert bestanden en mappen naar het andere paneel: u kunt precies terugzetten
wat u nodig hebt zonder de hele snapshot terug te zetten. Niets in een repository kan van hieruit worden gewijzigd.

De plugin start zelf `restic` of `borg`, dus het programma dat u gebruikt moet geïnstalleerd zijn. Ontbreekt een
opdracht, dan is het menu-item ervan grijs en zegt het wat u moet installeren.

## Een repository openen

- `Hulpmiddelen > Link > restic-repository...` of `borg-repository...`, of dezelfde items onder *Link* in de lijst van
  `Alt+F1`/`Alt+F2`. Typ de repository zoals u die aan het programma zou geven: een map zoals `/srv/backup`, of een
  externe zoals `sftp:ann@nas:/srv/restic`, `s3:s3.amazonaws.com/bucket` of `ssh://ann@nas/./borg`.
- Op de map van een repository in een paneel, in het rechtsklikmenu, *Plugins > Openen als back-uprepository*.

`Alt+H` (Verbinding verbreken) sluit hem, zoals elke link.

## Wat er getoond wordt

| Waar | Wat |
|---|---|
| De hoofdmap | restic: elke snapshot, genoemd naar het moment waarop hij werd gemaakt en zijn korte id (`2026-12-08_101500_ab12cd34`). borg: elk archief onder zijn eigen naam |
| In een snapshot | De bestanden en mappen die hij bewaard heeft, met hun grootte, tijden en rechten; koppelingen tonen waarnaar ze verwezen |

restic toont één map tegelijk, dus zelfs een enorme snapshot opent snel. borg kan een archief alleen in zijn geheel
opsommen, dus de eerste stap in een borg-archief leest alle bestandsnamen ervan (één keer: de lijst wordt bewaard). Een
groot archief kan even duren.

`F3` haalt eerst het hele bestand op, omdat geen van beide programma's een deel van een bestand kan lezen.

## Wachtwoorden

Is de repository versleuteld, dan vraagt Navigator om het wachtwoord ervan (borg noemt het een wachtzin), en *Opslaan
in sleutelbos* bewaart het in de sleutelbos van het bureaublad. Het bereikt het programma via diens omgeving
(`RESTIC_PASSWORD`, `BORG_PASSPHRASE`), nooit via een opdrachtregel die andere programma's zouden kunnen zien.

Geeft uw omgeving het programma al zijn wachtwoord (`RESTIC_PASSWORD_FILE`, `RESTIC_PASSWORD_COMMAND`,
`BORG_PASSCOMMAND` en dergelijke), dan wordt er niets gevraagd.

De plugin leest restic-repository's zonder ze te vergrendelen (`--no-lock`), dus hij kan erin bladeren terwijl er een
back-up loopt. Voor borg wordt de opdrachtregel van 1.x gebruikt.
