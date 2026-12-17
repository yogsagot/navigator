# Sikkerhedskopier

Backups-pluginnet åbner depoter fra [restic](https://restic.net) og [BorgBackup](https://www.borgbackup.org) i et
panel. Et depots øjebliksbilleder vises som mapper, og i hver af dem ligger det, som blev gemt. `F3` viser en fil, som
den var dengang, og `F5` kopierer filer og mapper ud til det andet panel: du kan gendanne netop det, du har brug for,
uden at gendanne hele øjebliksbilledet. Intet i et depot kan ændres herfra.

Pluginnet kører selv `restic` eller `borg`, så den, du bruger, skal være installeret. Mangler en kommando, bliver dens
menupunkt gråt, og det fortæller, hvad der skal installeres.

## Åbne et depot

- `Værktøjer > Link > restic-depot...` eller `borg-depot...`, eller de samme punkter under *Link* i listen fra
  `Alt+F1`/`Alt+F2`. Skriv depotet, som du ville give det til værktøjet: en mappe som `/srv/backup` eller et
  fjerndepot som `sftp:ann@nas:/srv/restic`, `s3:s3.amazonaws.com/bucket` eller `ssh://ann@nas/./borg`.
- På et depots mappe i et panel højrekliksmenuens *Plugins > Åbn som backup-depot*.

`Alt+H` (Afbryd forbindelse) lukker det, ligesom ethvert link.

## Hvad der vises

| Hvor | Hvad |
|---|---|
| Roden | restic: hvert øjebliksbillede, navngivet efter hvornår det blev taget og dets korte id (`2026-12-08_101500_ab12cd34`). borg: hvert arkiv under sit eget navn |
| Inde i et øjebliksbillede | De filer og mapper, det gemte, med deres størrelser, tider og rettigheder; links viser, hvor de pegede hen |

restic viser én mappe ad gangen, så selv et enormt øjebliksbillede åbner hurtigt. borg kan kun vise et arkiv i sin
helhed, så det første skridt ind i et borg-arkiv læser alle dets filnavne (én gang: listen gemmes). Et stort arkiv kan
tage et stykke tid.

`F3` henter først hele filen, fordi ingen af værktøjerne kan læse en del af en fil.

## Adgangskoder

Når depotet er krypteret, spørger Navigator om dets adgangskode (borg kalder den en adgangsfrase), og *Gem i
nøglering* gemmer den i skrivebordets nøglering. Den når frem til værktøjet gennem dets miljø (`RESTIC_PASSWORD`,
`BORG_PASSPHRASE`), aldrig på en kommandolinje, som andre programmer kunne se.

Hvis dit miljø allerede giver værktøjet dets adgangskode (`RESTIC_PASSWORD_FILE`, `RESTIC_PASSWORD_COMMAND`,
`BORG_PASSCOMMAND` og lignende), bliver der ikke spurgt om noget.

Pluginnet læser restic-depoter uden at låse dem (`--no-lock`), så det kan gennemse dem, mens en sikkerhedskopiering
kører. Til borg bruges kommandolinjen fra 1.x.
