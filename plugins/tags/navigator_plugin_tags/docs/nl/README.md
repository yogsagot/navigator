# Tags

Met de tags-plugin geeft u bestanden en mappen tags met woorden van uzelf ("werk", "facturen", "nog lezen") en vindt
u ze per tag terug. De tags zijn die van KDE's Dolphin: ze worden bij elk bestand bewaard in het uitgebreide kenmerk
`user.xdg.tags`, dus een tag die in Navigator is gegeven verschijnt in Dolphin en omgekeerd, en ze reizen mee met het
bestand wanneer het op hetzelfde soort schijf wordt gekopieerd of verplaatst.

## Tags zien

- Een getagde naam heeft in de panelen een `•` erachter.
- Het venster *Kolommen instellen* (`Alt+K`) heeft voor de gedetailleerde weergave een kolom *Tags*, eerst uit, die
  de tags van elk bestand toont.
- `Alt+B` (sorteervolgorde) heeft *op tags*: getagde bestanden eerst, gegroepeerd per tags, bestanden zonder tags
  als laatste.

## Bestanden taggen

Selecteer de bestanden (of zet de cursor op één ervan) en kies `Hulpmiddelen > Plugins > Tags > Taggen...`, of
*Tags...* in het rechtsklikmenu van het paneel (onder *Plugins*). Het venster toont de tags die alle bestanden
gemeen hebben, gescheiden door komma's. Wijzig ze en druk op `Enter`:

- een tag die u toevoegt, wordt aan elk geselecteerd bestand toegevoegd;
- een tag die u verwijdert, wordt van elk geselecteerd bestand gehaald;
- de overige tags van elk bestand blijven ongemoeid.

Maakt u de regel leeg, dan worden de gemeenschappelijke tags verwijderd. Een tag kan geen komma bevatten.

Tags worden geschreven zoals bestandskenmerken (`Alt+E`), dus een plugin die uw bestanden bewaakt kan het weigeren,
en *Als root* wordt aangeboden waar u geen toestemming hebt. `Bestand > Ongedaan maken` (`Ctrl+Z`) zet de tags terug
zoals ze waren.

## Zoeken op tag

`Hulpmiddelen > Plugins > Tags > Zoeken op tag...` vraagt om een tag en toont elk bestand en elke map onder de map
van het paneel die hem heeft, ongeacht hoofdletters (`Red` vindt `red`). De lijst is een zoeklijst zoals die van
*Bestand zoeken*: werk met de bestanden zoals in elk paneel, en `..` brengt u terug.

## Waar tags werken

Alleen bij bestanden op de schijf van deze computer, en alleen waar het bestandssysteem uitgebreide kenmerken
bewaart. De gangbare bestandssystemen van Linux doen dat (ext4, Btrfs, XFS, en tmpfs op recente kernels); FAT- en
exFAT-schijven niet, en sommige netwerkshares ook niet. Een bestand daar heeft gewoon geen tags. Archieven en
externe panelen hebben er ook geen.
