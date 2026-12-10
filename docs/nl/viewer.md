# De viewer

`F3` toont het bestand onder de cursor zonder het te wijzigen. Hij opent meteen, hoe groot het bestand ook is.

![De viewer met een Python-bestand, de tekst ingekleurd, met de plaats in het bestand op het onderste kader](shots/viewer.svg)

## Toetsen

| Toets | Wat hij doet |
|---|---|
| `Up`, `Down`, `PgUp`, `PgDn` | Schuiven |
| `F2` | Lange regels afbreken, of het afbreken stoppen |
| `F4` | Wisselen tussen tekst, hex en dump |
| `F5` | Naar een adres gaan |
| `F6` | Het tekenfilter wijzigen |
| `F7` | Zoeken; `Shift+F7` zoekt opnieuw, `Ctrl+F7` achteruit |
| `Shift+F3` | Een Markdown-, HTML- of vergelijkbaar bestand opgemaakt tonen, of als broncode |
| `Shift+F4` | Het bestand bewerken |
| `Shift+F5` | Het bestand onder een andere naam opslaan |
| `Shift+F6` | De codering kiezen waarin de tekst wordt gelezen |
| `Ctrl+T` | Het einde volgen van een bestand dat groeit |
| `Ctrl+G` | Alleen de regels tonen die een tekst bevatten |
| `Alt+PgDn` | De eerder bekeken bestanden opsommen |
| `Esc`, `F3` | De viewer sluiten |

![Hetzelfde bestand in hex-modus: de positie, de bytes en de tekens die ze voorstellen](shots/viewer-hex.svg)

Dezelfde opdrachten staan in het menu *Bekijken*, dat op de menubalk staat zolang er een viewer open is.

In hex-modus kunt u bytes wijzigen: typ er hexadecimale cijfers overheen, of druk op `Tab` en typ tekens.
`Shift+F2` schrijft de wijzigingen naar het bestand.

## Een bestand openen

| Toets of menu-item | Wat het doet |
|---|---|
| `F3`, *Bestand > Bekijken > Zoals het is* | Toont het bestand onder de cursor op de manier die het best bij zijn soort past, zie hieronder |
| `Alt+F3`, *Bestand > Bekijken > Andere viewer* | Toont het in de viewer van Navigator, nooit als tabel, als archief of met het programma uit `viewers.ini` |
| *Bestand > Bekijken > Als tekst*, *Als hex* | Opent de viewer in tekst- of in hex-modus |
| *Bestand > Bekijken > Als database* | Opent een dBase- of SQLite-bestand als [tabel](#tabellen), wat de naam ook is |
| *Bestand > Bekijken > Als spreadsheet* | Opent een CSV- of TSV-bestand als tabel |
| *Bestand > Bekijken > Openen* | Toont een bestand dat u kiest in een [bestandsvenster](dialogs.md#een-bestand-kiezen), zonder dat er een bestandsbeheerder nodig is |
| `Alt+PgDn` | Toont een bestand uit de lijst van eerder bekeken bestanden |

`F3` opent een dBase-, SQLite- of CSV-bestand als tabel en gaat een archief binnen, zoals `Enter` doet. Anders
toont het programma dat `viewers.ini` voor het bestand noemt het bestand
([bestandskoppelingen](user-menu.md#bestandskoppelingen)); en anders doet de viewer van Navigator dat. Is
*Interne viewer* uitgevinkt op de pagina [Systeem](settings.md#systeem) van de instellingen, dan start `F3` het
programma uit `viewers.ini`, en anders `$PAGER`.

`F3` op een map telt de grootte van alles wat erin staat.

## Wat bijzonder wordt getoond

Sommige bestanden worden getoond als iets anders dan hun tekst. `Shift+F3`, of *Bekijken > Opgemaakte weergave*,
wisselt tussen die weergave en de eigen tekst van het bestand; een teken op het onderste kader, zoals `{Markdown}`,
is doorgestreept zolang u de tekst ziet, en een klik erop wisselt ook.

![Een Markdown-bestand getoond als pagina: een onderstreepte kop, een alinea, een lijst met opsommingstekens en een tabel, en {Markdown} op het onderste kader](shots/markup-view.svg)

- **Markdown en HTML** worden als pagina getoond: koppen, lijsten, tabellen, citaten en
  codeblokken opgemaakt, en alinea's doorlopend tot de breedte van het venster. Uw terminal kan een koppeling
  op de pagina openen. Zoeken met `F7` doorzoekt de tekst van het bestand zelf en toont de plaats op de pagina.
- Met de [plug-in](plugins.md) *documents* worden ook **reStructuredText-, EPUB-, Word- en OpenDocument-bestanden** als pagina
  getoond, en **een PDF** als zijn tekst, pagina voor pagina: afbeeldingen erin worden weggelaten, en `F7` vindt de
  tekst van een PDF niet, omdat die in het bestand ingepakt zit.
- **ANSI-art** (`.ans`) wordt in zijn eigen kleuren getekend, zoals een DOS-scherm of een BBS het tekende: de blokken
  en lijnen van codepagina 437, de zestien VGA-kleuren en de bewegingen van de cursor. `Shift+F3` toont in plaats
  daarvan de escapecodes.
- **Een afbeelding** wordt als afbeelding getekend op een terminal die er een kan tekenen, via het
  grafische protocol van kitty of via sixel. De meeste soorten afbeeldingen hebben het Python-pakket Pillow nodig
  (`pip install navigator-fm[images]`); zonder dat wordt alleen een PNG op kitty getekend. Elders worden de bytes
  van de afbeelding getoond. `--graphics` op de [opdrachtregel](command-line.md#kleuren-en-tekens) zegt wat
  de terminal kan wanneer het navragen misgaat.
- **JSON, YAML, TOML, XML en property lists** openen als tekst, en `Shift+F3` toont ze als een
  [gegevensboom](#de-gegevensboom).
- **dBase-, SQLite- en CSV-bestanden** openen als een [tabel](#tabellen) met records in een eigen venster.

Een bestand groter dan 4 MB, of een afbeelding groter dan 64 MB, wordt als zijn tekst getoond. De
instellingen [Viewertypen](settings.md#viewertypen) bepalen welke soorten bijzonder worden getoond, en bij welke
bestandsmaskers.

## Snelle weergave

`Ctrl+Q` toont het bestand onder de cursor op de plaats van het andere paneel, en volgt de cursor als die beweegt.
`Tab` brengt het toetsenbord naar de weergave, waar de toetsen van de viewer werken.

![Snelle weergave op de plaats van het rechterpaneel: de tekst van het bestand LICENSE onder de cursor van het linkerpaneel](shots/quick-view.svg)

## Zoeken

`F7` doorzoekt het bestand. `Shift+F7` zoekt opnieuw en `Ctrl+F7` zoekt achteruit.

![Het zoekvenster van de viewer: de tekst, dezelfde tekst als hexadecimale bytes, opties en de richting](shots/viewer-find.svg)

- *Zoeken naar* is de tekst die gezocht wordt. *Hex* is dezelfde zoekopdracht geschreven als bytes in
  hexadecimale cijfers; typ in de regel die het best past bij wat u zoekt.
- *Hoofdlettergevoelig* maakt onderscheid tussen hoofdletters en kleine letters.
- *Hele woorden* slaat de tekst over waar die deel is van een langer woord.
- *Richting*: *Vooruit* naar het einde van het bestand, of *Achteruit* naar het begin.

Bij het doorzoeken van een groot bestand wordt de voortgang getoond, en *Stoppen*, `Esc` of `Enter` beëindigt het.

## Naar een adres gaan

`F5` in hex-modus vraagt om een *Adres*, een positie in het bestand in hexadecimale schrijfwijze, en toont het
bestand vanaf daar.

## Regels filteren

`Ctrl+G`, of *Bekijken > Regels filteren*, toont alleen de regels die een tekst bevatten.

![Het venster Regels filteren: de tekst error, en de opties Reguliere expressie, Hoofdlettergevoelig en Omkeren](shots/filter-lines.svg)

- *Reguliere expressie* vat de tekst op als een reguliere expressie.
- *Hoofdlettergevoelig* maakt onderscheid tussen hoofdletters en kleine letters.
- *Omkeren (niet-passende regels)* toont de regels die de tekst niet bevatten.

## De gegevensboom

`Shift+F3` op een JSON-, YAML-, TOML-, XML- of property-list-bestand toont de gegevens ervan als een boom, en
`Shift+F3` nogmaals gaat terug naar de tekst. De onderste regel is het pad van het knooppunt onder de cursor.

![De gegevensboom van een JSON-bestand: de sleutels en waarden, de takken panels en servers open, en onderaan .panels, het pad van het knooppunt onder de cursor](shots/data-tree.svg)

| Toets | Wat hij doet |
|---|---|
| `F7` | De sleutels en waarden doorzoeken; `Shift+F7` zoekt opnieuw |
| `Ctrl+S` | Een sleutel vinden terwijl u hem typt |
| `Ctrl+Ins` | Het pad van het knooppunt naar het klembord kopiëren |
| `Ctrl+Shift+C` | De waarde van het knooppunt naar het klembord kopiëren |
| `Shift+F4` | Het bestand bewerken |
| `Esc` | Het venster sluiten |

Het menu *Gegevens* heeft dezelfde opdrachten, en *Alles uitvouwen*.

## Een tabel doorzoeken

`F7` in de tabel doorzoekt de records naar een tekst. `Shift+F7` herhaalt de zoekopdracht.

- *Zoektekst* is de tekst die gezocht wordt.
- *Hoofdlettergevoelig* maakt onderscheid tussen hoofdletters en kleine letters.
- *Bereik*: *In cursorveld* zoekt alleen in de kolom waarin de cursor staat, *Alle velden* in elke kolom.
- *Richting*: *Vooruit* vanaf de cursor naar het laatste record, *Achteruit* naar het eerste, of *Hele bereik*
  vanaf het eerste record.

## Tabellen

Een dBase-, SQLite- of CSV-bestand opent als een tabel met records.

![Een CSV-bestand als tabel: een koprij met vijf kolommen en acht records, en 1/8 op het onderste kader](shots/table-view.svg)

- `F2` toont de structuur van de tabel: de velden en hun typen.
- `F3` op een memoveld toont de tekst van de memo in een venster, waar de toetsen van de viewer werken.
- `F6` op een SQLite-bestand vraagt om een query. Alleen een query die leest wordt uitgevoerd; het bestand wordt
  nooit gewijzigd.
- `Shift+F6` op een CSV- of TSV-bestand bepaalt hoe het in cellen wordt verdeeld: het *Scheidingsteken*
  (*Komma*, *Puntkomma*, *Tab*, *Sluisteken*, of *Ander* met het teken dat ernaast is getypt), of de *Eerste rij is
  een koprij*, en de *Codering*.
