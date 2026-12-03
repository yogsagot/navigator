# Archieven

Navigator toont een archief als een map: `Enter` op een zip- of tar-bestand gaat erin, en de bestanden erin kunnen
worden bekeken en eruit worden gekopieerd zoals alle andere. Deze pagina gaat over het openen, maken en uitpakken van
archieven.

## Een archief openen

![Een zip-bestand geopend in een paneel in de gedetailleerde weergave: de mappen en bestanden met hun grootte, ingepakte grootte, verhouding en datum, en de ingepakte grootte en verhouding van het bestand onder de cursor](shots/open-archive.svg)

`Enter` of `Ctrl+PgDn` op een archief gaat erin; `..` bovenaan gaat er weer uit. `Enter` herkent een archief aan
zijn naam: `.zip`, `.tar.gz`, `.7z`, `.deb` en dergelijke. *Bestand > Archief > Archief openen*, of `Ctrl+PgDn`,
opent het bestand onder de cursor als archief, wat zijn naam ook is; zo kijkt u in een statische bibliotheek (`.a`),
of in een AppImage, die `Enter` zou uitvoeren. Met *ENTER opent archief* niet aangevinkt op de pagina
[Bestandspanelen](settings.md#bestandspanelen) van de instellingen doet alleen `Ctrl+PgDn` dat.

Binnenin kopieert `F5` bestanden eruit. Waar het formaat kan worden gewijzigd, wist `F8` bestanden en kunnen ook
bestanden erin worden gekopieerd. De gedetailleerde weergave toont van elk bestand de ingepakte grootte en hoeveel
het is ingepakt.

| Formaat | Wat het nodig heeft | Kan worden gewijzigd |
|---|---|---|
| ZIP, TAR, en TAR ingepakt met gzip, bzip2 of xz | Niets | Ja |
| Een enkel bestand ingepakt met gzip, bzip2, xz of lzma | Niets | Alleen dat ene bestand |
| TAR of een enkel bestand ingepakt met zstd | Het programma `zstd`, vóór Python 3.14 | Ja; een enkel bestand, alleen dat bestand |
| 7Z | 7-Zip (`7z`, `7zz` of `7za`) | Ja |
| RAR | `unrar`, of `7z` of `7zz` van 7-Zip | Alleen met `rar` van RARLAB |
| Debian- en RPM-pakketten, CPIO, statische bibliotheken (`.a`) | Niets | Nee |
| SquashFS-images en AppImages | `unsquashfs`, uit squashfs-tools | Nee |

Als een programma ontbreekt, zegt `Enter` welk programma u moet installeren in plaats van het bestand uit te voeren.
Een archief met een wachtwoord vraagt erom.

## Een archief testen

*Bestand > Archief > Archief testen*, binnen een archief, leest de geselecteerde bestanden helemaal en controleert
elk ervan, of het hele archief als de cursor op `..` staat en niets gemarkeerd is. Een bestand dat de controle niet
doorstaat, wordt genoemd. *Alleen testen* in het venster [Uitpakken](#bestanden-uitpakken) doet hetzelfde van buitenaf.

## Een archief maken

`Shift+F1`, of *Bestand > Archief > Archief maken*, pakt de selectie in een nieuw archief in.

![Het venster Archief maken: de naam van het archief, het type, de compressie en drie opties](shots/create-archive.svg)

- *Archiveren naar* is de naam van het archief. De regel opent met de map van het andere paneel; een naam zonder map
  maakt het archief in de huidige map. *Boom* kiest de map uit een boom. Bestaat het archief al, dan wordt u gevraagd
  of u eraan wilt toevoegen of het wilt vervangen.
- *Archieftype* kiest het formaat. De uitgang van de naam volgt het type, en het typen van een uitgang kiest het
  type. Een type dat een programma nodig heeft dat u niet hebt geïnstalleerd, is grijs, en de regel boven de knoppen
  zegt welk.
- *Compressie* ruilt tijd tegen grootte, van *Geen* tot *Ultra*. Niveaus die een formaat niet kent, zijn grijs; een
  gewone TAR heeft er geen.
- *Wachtwoord* versleutelt het archief. Het is beschikbaar voor ZIP en 7Z als 7-Zip is geïnstalleerd, en voor RAR. U
  wordt gevraagd het een tweede keer te typen.

Opties:

- *Padnamen opslaan* bewaart de mappen van elk bestand in het archief, niet alleen zijn naam.
- *Verplaatsen* verwijdert de bestanden zodra ze in het archief staan.
- *Symlinks volgen* pakt in waar een koppeling naar wijst, niet de koppeling zelf.

## Bestanden uitpakken

![Het venster Bestanden uitpakken: waarheen uit te pakken, Uitpakken met padnamen aangevinkt, Alleen testen, en de knoppen OK, Annuleren, Boom en Help](shots/extract.svg)

`Shift+F2` op een archief, of *Bestand > Archief > Archief uitpakken*, pakt het uit in de map die u opgeeft. Binnen
een archief pakt *Uitpakken naar* de selectie uit.

- *Uitpakken met padnamen* maakt de mappen van het archief. Zonder deze optie gaat elk bestand direct naar de
  doelmap.
- *Alleen testen* controleert het archief op fouten en schrijft niets.

*Boom* kiest de doelmap uit een boom.
