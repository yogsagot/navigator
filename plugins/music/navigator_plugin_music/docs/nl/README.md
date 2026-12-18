# Muziek

De plugin music leest de tags van uw nummers – MP3, FLAC, Ogg, Opus, M4A en andere –, toont ze in de panelen,
hernoemt nummers ernaar en bewerkt ze.

## In de panelen

Het venster *Kolommen instellen* (`Alt+K`) heeft voor de gedetailleerde weergave *Artiest*, *Album*, *Titel*, *Nummer*
(`3/12`) en *Lengte* (`3:45`), aanvankelijk alle uit. `Alt+B` (sorteervolgorde) heeft *op album en nummer*: op
albumartiest, album, schijf en nummer, zoals een album speelt.

De nummers worden alleen gelezen zolang een van deze kolommen getoond wordt of het paneel op album gesorteerd is, dus
een map waar u ze niet gebruikt kost niets.

## Hernoemen op tags

Selecteer nummers en kies `Hulpmiddelen > Plugins > Muziektags > Hernoemen op tags...` (ook in
`Bestand > Hernoemhulpmiddelen`). Dat opent het venster Meervoudig hernoemen (`Alt+A`) met de tags van elk nummer als
velden van het naammasker, te beginnen met `[F:track] - [F:title]`: `track01.mp3` wordt `01 - Hells Bells.mp3`. Pas
het masker naar wens aan:

| Veld | Wat het invult |
|---|---|
| `[F:artist]`, `[F:albumartist]` | De artiest, de artiest van het album |
| `[F:album]`, `[F:title]`, `[F:genre]` | Het album, de titel van het nummer, het genre |
| `[F:track]`, `[F:disc]` | Het tracknummer, twee cijfers breed (`03`); het schijfnummer |
| `[F:year]` | Het jaar |

Een `/` in een tag (`AC/DC`) wordt `_`, en een nummer zonder die tag laat dat veld leeg. Alles wat het venster doet,
is er: de voorvertoning van elke nieuwe naam, de controles en `Ctrl+Z`.

## Tags bewerken

`Hulpmiddelen > Plugins > Muziektags > Tags bewerken...`, of *Muziek: tags bewerken...* in het rechtsklikmenu van
een nummer (onder *Plugins*), toont titel, artiest, album, albumartiest, jaar, nummer, schijf en genre. Met meerdere
nummers geselecteerd toont een veld wat ze allemaal hebben, en is het leeg waar ze verschillen: alleen de velden die
u wijzigt worden geschreven, naar elk geselecteerd nummer. Een veld leegmaken dat ze allemaal hadden, verwijdert die
tag.

De nummers worden op een aparte thread geschreven, met een voortgangsvenster als het er veel zijn.
`Bestand > Ongedaan maken` (`Ctrl+Z`) zet de oude tags terug.

De plugin heeft het Python-pakket `mutagen` nodig; zonder dat zijn de opdrachten grijs en zeggen ze dat.
