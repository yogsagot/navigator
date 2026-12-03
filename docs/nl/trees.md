# Mappenbomen

Een boom toont mappen, met de mappen die erin staan ingesprongen eronder.

| Toets | Wat deze doet |
|---|---|
| `Up`, `Down` | De cursor verplaatsen |
| `Right` | De map openen en erin gaan |
| `Left` | Naar de map gaan waarin deze staat |
| `+`, `-` of `Space` | De map openen of sluiten |
| `*` | Elke map openen |
| `Enter` | De map kiezen |
| `Ctrl+S` | Zoeken: typ het begin van een naam; `/` gaat verder binnen de gevonden map |

Een boom toont verborgen mappen wanneer het paneel dat doet (`Ctrl+H`).

## De boom naast een paneel

`Ctrl+T` zet een boom op de plaats van het paneel dat niet actief is. De boom volgt het actieve paneel, en het
paneel volgt de boom: als de cursor op een map in de boom blijft staan, toont het paneel die map. Als *Automatisch
map wisselen* niet is aangevinkt op de pagina [Bestandspanelen](settings.md#bestandspanelen) van de instellingen, doet
alleen `Enter` dat.

![De mappenboom op de plaats van een paneel, met het pad van de map en het aantal bestanden eronder](shots/tree-panel.svg)

## Van map wisselen

`Alt+T` opent een boom in een venster om daaruit de map van het actieve paneel te kiezen. *NieuwMap* maakt een map
aan onder de cursor, en *Opnieuw lezen* leest de boom opnieuw.

![Het venster Map kiezen: de boom links met de cursor op src, en de knoppen rechts](shots/change-directory.svg)

## Het boomvenster

![Het venster Mappenboom: de mappen van het project, src geopend en onder de cursor, en onderaan het aantal bestanden erin en hun grootte](shots/tree-window.svg)

*Schijf > Mappenboom* opent de boom in een eigen venster op het bureaublad, dat open blijft terwijl u elders werkt.
`Enter` op een map stuurt het actieve paneel van de actieve bestandsbeheerder daarheen. Het venster heeft een eigen
menu *Boom*, met *Opnieuw lezen* (`Ctrl+R`), *Snel zoeken* (`Ctrl+S`) en *Sluiten*; `Esc` sluit het ook.

## Mapgroottes

*Schijf > Mapgroottes* meet de map van het actieve paneel en toont de inhoud ervan op grootte, zodat u ziet wat de
ruimte inneemt.

![Het venster Mapgroottes: de grootte van elk item, zijn aandeel als balk, en hoeveel items het bevat, de grootste eerst](shots/directory-sizes.svg)

| Toets | Wat deze doet |
|---|---|
| `Enter`, `Right` | Een map binnengaan |
| `Backspace`, `Left` | Weer teruggaan |
| `Ctrl+N`, `Ctrl+S`, `Ctrl+E` | Sorteren op naam, grootte, aantal items; nogmaals keert om |
| `Ctrl+A` | Wisselen tussen de grootte van de inhoud en de ruimte die op de schijf wordt ingenomen |
| `F8`, `Del` | Wissen, zoals in een paneel |
| `Ctrl+R` | Opnieuw meten |
