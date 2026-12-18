# Kluizen

De plugin vaults opent versleutelde kluizen in een paneel: u geeft het wachtwoord, en het paneel toont de bestanden
erin, ontsleuteld, om mee te werken zoals in elke andere map. Het vergrendelen van de kluis sluit haar weer.

| Soort | Wat een kluis is | Vereist |
|---|---|---|
| gocryptfs | Een map met `gocryptfs.conf` | `gocryptfs` en FUSE |
| CryFS | Een map met `cryfs.config` | `cryfs` en FUSE |
| VeraCrypt | Een volumebestand, `.hc` (of `.tc` van TrueCrypt) | `veracrypt`, en toestemming om te koppelen (die vraagt het via sudo) |

Een soort waarvan het programma niet is geïnstalleerd, zegt wat u moet installeren.

## Openen

- `Enter` op de `gocryptfs.conf` of `cryfs.config` van een kluis, of op een VeraCrypt-volume.
- `Schijf > Plugins > Versleutelde kluizen > Kluis openen...`: de kluis onder de cursor, of de kluismap waarin het paneel
  staat.
- *Kluis openen...* in het rechtsklikmenu (onder *Plugins*) van een kluis.

Het wachtwoord wordt gevraagd in een venster (opnieuw, als het fout was) en privé aan het programma doorgegeven: het
verschijnt nooit op een opdrachtregel die andere gebruikers kunnen zien. De kluis wordt geopend in een eigen map van
Navigator, en het paneel gaat daarheen. Open kluizen staan in het venster van `Alt+F1`/`Alt+F2`.

## Vergrendelen

`Schijf > Plugins > Versleutelde kluizen > Kluis vergrendelen` vergrendelt de kluis waarin het paneel staat (of vraagt
welke, als er meerdere open zijn), en *Alles vergrendelen* vergrendelt ze allemaal. Elk paneel dat erin staat, gaat eerst
terug naar de map waarin de kluis ligt, zodat niets haar openhoudt; een kluis die nog even bezet is, wordt opnieuw
geprobeerd.

Als Navigator afsluit, worden de kluizen die het heeft geopend vergrendeld. Een kluis die openbleef na een sessie die
niet normaal eindigde, wordt bij de volgende start opgeruimd.

## Instellingen

In `navigator.ini`, onder `[plugin_vaults]`:

| Instelling | Wat het doet |
|---|---|
| `enter_opens_vault` | `Enter` op het configuratiebestand of volume van een kluis opent de kluis (aanvankelijk aan); uit opent `Enter` het als elk ander bestand |
| `lock_on_exit` | De open kluizen vergrendelen als Navigator afsluit (aanvankelijk aan) |
