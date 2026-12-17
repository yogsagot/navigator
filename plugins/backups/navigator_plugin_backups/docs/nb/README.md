# Sikkerhetskopier

Backups-utvidelsen åpner [restic](https://restic.net)- og [BorgBackup](https://www.borgbackup.org)-lagre i et panel.
Et lagers øyeblikksbilder vises som mapper, og inni hvert ligger det det lagret. `F3` viser en fil slik den var da, og
`F5` kopierer filer og mapper ut til det andre panelet: du kan gjenopprette bare det du trenger, uten å gjenopprette
hele øyeblikksbildet. Ingenting i et lager kan endres herfra.

Utvidelsen kjører `restic` eller `borg` selv, så den du bruker, må være installert. Mangler en kommando, er
menypunktet dens grått, og det sier hva som må installeres.

## Åpne et lager

- `Verktøy > Kobling > restic-lager...` eller `borg-lager...`, eller de samme punktene under *Kobling* i
  `Alt+F1`/`Alt+F2`-listen. Skriv lageret slik du ville gitt det til verktøyet: en mappe som `/srv/backup`, eller et
  eksternt som `sftp:ann@nas:/srv/restic`, `s3:s3.amazonaws.com/bucket` eller `ssh://ann@nas/./borg`.
- På mappen til et lager i et panel, i høyreklikkmenyen, *Utvidelser > Åpne som sikkerhetskopilager*.

`Alt+H` (Koble fra) lukker det, slik det gjør med enhver kobling.

## Hva som vises

| Hvor | Hva |
|---|---|
| Roten | restic: hvert øyeblikksbilde, navngitt etter når det ble tatt og den korte id-en (`2026-12-08_101500_ab12cd34`). borg: hvert arkiv under sitt eget navn |
| Inni et øyeblikksbilde | Filene og mappene det lagret, med størrelse, tider og rettigheter; lenker viser hvor de pekte |

restic lister én mappe om gangen, så selv et enormt øyeblikksbilde åpnes raskt. borg kan bare liste et arkiv i sin
helhet, så det første steget inn i et borg-arkiv leser alle filnavnene i det (én gang: listen beholdes). Et stort
arkiv kan ta en stund.

`F3` henter hele filen først, fordi ingen av verktøyene kan lese en del av en fil.

## Passord

Når lageret er kryptert, spør Navigator etter passordet (borg kaller det en passordfrase), og *Lagre i nøkkelring*
tar vare på det i skrivebordets nøkkelring. Det når verktøyet gjennom miljøet dets (`RESTIC_PASSWORD`,
`BORG_PASSPHRASE`), aldri på en kommandolinje som andre programmer kunne se.

Gir miljøet ditt allerede verktøyet passordet (`RESTIC_PASSWORD_FILE`, `RESTIC_PASSWORD_COMMAND`, `BORG_PASSCOMMAND`
og lignende), blir ingenting spurt om.

Utvidelsen leser restic-lagre uten å låse dem (`--no-lock`), så den kan bla i dem mens en sikkerhetskopiering pågår.
For borg brukes kommandolinjen til 1.x.
