# Panelen

De bestandsbeheerder toont twee panelen naast elkaar, elk met de bestanden van één map. Eén ervan is actief: het
heeft de cursorbalk, opdrachten werken op de bestanden ervan en bieden meestal de map van het andere paneel aan als
plaats voor het resultaat.

![Een paneel: eerst de mappen, dan de bestanden met hun grootte, en drie regels over het bestand onder de cursor](shots/panel.svg)

## Verplaatsen

| Toets | Wat deze doet |
|---|---|
| `Tab` | Naar het andere paneel gaan |
| `Up`, `Down`, `PgUp`, `PgDn`, `Home`, `End` | De cursor verplaatsen |
| `Enter` | Een map of archief binnengaan, een programma uitvoeren of een bestand openen |
| `Backspace`, `Ctrl+PgUp` | Naar de bovenliggende map gaan |
| `Ctrl+\` | Naar de hoofdmap gaan |
| `Ctrl+R` | De map opnieuw lezen |
| `Alt+Backspace` | De mappen tonen waarin u bent geweest |
| `Alt+=` | Dezelfde map in het andere paneel tonen |
| `Ctrl+U` | De twee panelen omwisselen |

Letters die u typt komen op de opdrachtregel onder de panelen; zie [de opdrachtregel](console.md).

Een paneel leest zijn map vanzelf opnieuw wanneer er iets in verandert.

## Weergaven

`Ctrl+Y` doorloopt drie weergaven van een paneel:

![Een paneel in de gedetailleerde weergave: naam, grootte, kenmerken en datum van elk bestand in kolommen](shots/panel-detailed.svg)

- *Eenvoudig*: namen en groottes.
- *Gedetailleerd*: namen met grootte, kenmerken, eigenaar en datum in kolommen. `Alt+K` kiest de kolommen.
- *Lijst*: alleen namen, in meerdere kolommen.

In de eenvoudige en de gedetailleerde weergave schuiven `Left` en `Right` lange namen op. In de gedetailleerde
weergave sorteert een klik op de kop van een kolom op die kolom, en een tweede klik keert de volgorde om.

`Ctrl+H` toont of verbergt verborgen bestanden, en `Alt+I` toont of verbergt de regels onder de lijst.

## Sorteren

`Alt+B` kiest de volgorde van een paneel: op naam, extensie, grootte, tijd, kenmerken, eigenaar of type, telkens in
beide richtingen, of ongesorteerd. Mappen staan vóór bestanden.

## Bestanden markeren

Opdrachten werken op de gemarkeerde bestanden, of op het bestand onder de cursor als er geen gemarkeerd is.

| Toets | Wat deze doet |
|---|---|
| `Ins`, of `Space` bij een lege opdrachtregel | Het bestand markeren of de markering opheffen en omlaag gaan |
| `Gray +` | De bestanden markeren die bij een masker passen |
| `Gray -` | De markering opheffen van de bestanden die bij een masker passen |
| `Gray *` | De markeringen omkeren |
| `Ctrl+A` | Alles markeren |

Met de muis markeert de middelste knop een bestand, en slepen met die knop markeert elk bestand waar u langs komt.
`Shift` of `Ctrl` met een linkerklik markeert van de cursor tot het aangeklikte bestand.

De regels onder de lijst vermelden hoeveel bestanden gemarkeerd zijn en hun totale grootte.

## Snel zoeken

`Ctrl+S` begint zoeken op naam: typ de eerste letters en de cursor gaat naar de eerste naam die ermee begint.
Opnieuw `Ctrl+S` gaat naar de volgende. `Esc` beëindigt het zoeken; elke andere toets beëindigt het en doet wat
die normaal doet, zodat `Enter` meteen de gevonden map binnengaat.

## Kopiëren via het klembord

`Ctrl+C` kopieert de selectie en `Ctrl+X` knipt die; `Ctrl+V` in een andere map plakt de bestanden daar, met
dezelfde vragen als [Kopiëren en verplaatsen](file-operations.md#kopiëren-en-verplaatsen). `Esc` vergeet de bestanden. Deze
toetsen werken op het paneel zolang de opdrachtregel leeg is.

## De andere kant

De kant die niet actief is, kan op de plaats van het paneel iets anders tonen:

| Toets | Wat deze toont |
|---|---|
| `Ctrl+T` | Een mappenboom |
| `Ctrl+Q` | Een snelle weergave van het bestand onder de cursor |
| `Ctrl+L` | [Informatie](#het-infopaneel) over de map, de schijf en het bestand onder de cursor |

Dezelfde toets zet het paneel terug. `Ctrl+F1` en `Ctrl+F2` verbergen de linker- en de rechterkant, `Ctrl+P`
verbergt de kant die niet actief is, en `Alt+Left` en `Alt+Right` verschuiven de scheidingslijn tussen de kanten.

`Alt+F12` schakelt over op Miller-kolommen: een rij smalle kolommen, één voor elke map op het pad, met een
voorbeeld van wat onder de cursor staat.

![Miller-kolommen: de map src, de map navkit daarin met widget.py onder de cursor, en het begin van de tekst van widget.py](shots/miller.svg)

## Het infopaneel

`Ctrl+L` zet informatie over het actieve paneel op de plaats van het andere paneel, en opnieuw `Ctrl+L` zet het
paneel terug. De informatie volgt het actieve paneel terwijl u zich verplaatst:

![Het infopaneel: de map en haar totalen, het bestand onder de cursor met type, grootte, tijden, kenmerken, eigenaar en koppelingen, de grootte, vrije ruimte en het label van de schijf, en het geheugen](shots/info-panel.svg)

- de naam van de map, en hoeveel bestanden ze bevat en hun grootte;
- het bestand onder de cursor: type, grootte, tijden, kenmerken, eigenaar, aantal koppelingen en inode. Een
  afbeelding, een geluid, een video, een PDF en een programma krijgen meer: hun afmetingen in pixels, lengte,
  streams, pagina's of de bibliotheken die een programma nodig heeft. Wat een geluid of een video krijgt, vereist
  `ffprobe` van FFmpeg;
- het bestandssysteem waarop de map staat: de grootte, de vrije ruimte, en het apparaat of label. Op een server de
  server en hoe de verbinding wordt gemaakt; in een archief het archief;
- het geheugen van de computer, wat programma's nog kunnen gebruiken, en wat Navigator zelf inneemt;
- het informatiebestand van de map, `DirInfo` of `File_ID.DIZ`, als dat er is.

Als er meer is dan er past, brengt `Tab` het toetsenbord erin om het te schuiven met de pijltjes, `PgUp` en `PgDn`;
het muiswiel schuift het ook. De pagina [Infopaneel](settings.md#infopaneel) van de instellingen kiest welke regels
worden getoond.

## Meer dan één bestandsbeheerder

`Ctrl+F3` opent nog een bestandsbeheervenster. Zie [Vensters](windows.md) voor het wisselen tussen vensters.

## Bestandsmaskers

Verschillende vensters vragen om een bestandsmasker. Een masker is een of meer patronen gescheiden door `;`, waarbij
`*` staat voor willekeurige tekst en `?` voor één willekeurig teken. Een patroon dat begint met `-` sluit uit wat
erbij past, en het laatste patroon dat bij een naam past, beslist: `*;-*.bak` is elk bestand behalve back-ups.

## Paneelopties

`Alt+S`, of *Paneel > Paneel instellen*, bepaalt hoe het actieve paneel zijn bestanden toont. Dezelfde keuzes voor
elk nieuw paneel staan op de pagina *Paneelstandaard* van de [instellingen](settings.md#paneelstandaard).

- *Sorteren op* kiest de volgorde: op naam, extensie, grootte, tijd, kenmerken, eigenaar of type, of
  ongesorteerd. *Omgekeerd* keert die om.
- *Mapgrootte* telt de grootte van elke map en toont die.
- *Huidig bestand*, *Geselecteerde bestanden*, *Totalen* en *Vrije ruimte* kiezen de regels die onder de lijst
  worden getoond.
- *Bestanden kleuren* kleurt bestanden naar hun type.
- *Uitvoerbare eerst* en *Archieven eerst* tonen die bestanden vóór de andere.
- *Masker* beperkt het paneel tot de bestanden die bij een [masker](#bestandsmaskers) passen.

## Filter

`Alt+Del`, of *Paneel > Selectie > Uitgebreid filter*, kiest aan de hand van hun extensies welke bestanden het
paneel toont. Het venster toont `*` en één masker voor elke extensie die in de map voorkomt.

![Het venster Filter: één masker voor elke extensie in de map, waarvan er twee gemarkeerd zijn](shots/filter.svg)

- `Space` of `Ins` markeert een masker en gaat naar het volgende. `+` markeert ze allemaal, `-` geen enkele, en `*`
  keert de markeringen om.
- *Tonen* laat het paneel de gemarkeerde maskers tonen, of het masker onder de cursor als er geen gemarkeerd is.
- *Verbergen* laat het paneel ze weglaten.
- *Sluiten* sluit het venster. Na *Tonen* en *Verbergen* blijft het open, zodat u verder kunt kiezen.

Kiezen van `*` toont weer alles.

## Bestand zoeken

`Alt+F7`, of *Bestand > Zoeken*, zoekt bestanden op naam en op inhoud.

![Het venster Bestand zoeken: een bestandsmasker, de te zoeken tekst, opties en het bereik](shots/find-file.svg)

- *Masker* bepaalt naar welke namen gezocht wordt. Een gewoon woord zonder `*` en zonder punt vindt elke naam die
  ermee begint.
- *Zoektekst* beperkt het zoeken tot bestanden die de tekst bevatten. Laat het leeg om alleen op naam te zoeken.

### Opties

- *Uitgebreid zoeken* past ook de beperkingen toe die met de knop *Uitgebreid* zijn ingesteld.
- *Hoofdlettergevoelig* onderscheidt hoofdletters van kleine letters in de tekst.
- *Recursief zoeken* zoekt ook in de submappen.
- *Hele woorden* slaat tekst over die deel is van een langer woord.
- *Reguliere expressie* leest de tekst als een reguliere expressie, die over regels heen wordt gezocht.

### Bereik

- *Hele schijf* doorzoekt de hele schijf waarop het paneel staat.
- *Huidige map* doorzoekt de map van het paneel.
- *Alle stations* doorzoekt elke schijf.

### De resultaten

De gevonden bestanden worden in het paneel getoond, met als titel *Zoeken:* en het masker. U kunt ze daar bekijken,
bewerken, kopiëren en verwijderen zoals andere bestanden; de regel onder het paneel vermeldt in welke map elk
bestand staat. `Enter` op `..` gaat terug naar de map van waaruit u zocht.

### Uitgebreid zoeken

De knop *Uitgebreid* stelt beperkingen in die gelden zolang *Uitgebreid zoeken* is aangevinkt:

- *Datum is na* en *Datum is vóór* beperken de bestanden naar het moment waarop ze zijn gewijzigd. Datums worden
  geschreven als jaar-maand-dag, bijvoorbeeld `2026-01-31`.
- *Grootte is groter dan* en *Grootte is kleiner dan* beperken ze naar grootte.
- *Soort* beperkt ze tot uitvoerbare bestanden, symbolische koppelingen, verborgen bestanden, alleen-lezen
  bestanden of verbroken koppelingen.

*Alles wissen* verwijdert alle beperkingen.

### Vervangen in bestanden

`Alt+Shift+F7` opent hetzelfde venster met één regel meer, *Vervangen door*. Het vindt de bestanden op dezelfde
manier en vervangt de tekst in elk ervan.

## Een lijstbestand maken

`Alt+L`, of *Paneel > Lijstbestand maken*, schrijft de namen van de gemarkeerde bestanden naar een tekstbestand.

![Het venster Lijstbestand maken: de naam van de lijst, een actie voor elk bestand en twee opties](shots/make-list.svg)

- *Naam* is het bestand dat geschreven wordt. Als het al bestaat, wordt gevraagd of het vervangen moet worden of
  dat er aan het einde aan toegevoegd moet worden.
- *Actie* maakt van de lijst een script als u het invult: één regel per bestand, met de naam van het bestand in de
  tekst die u opgeeft. Meerdere regels per bestand worden gescheiden door `;`.
- *Padnamen in lijstbestand opslaan* schrijft het volledige pad van elk bestand, niet alleen de naam.
- *Noodzaak van padnamen zelf bepalen* schrijft alleen een pad voor een bestand dat niet in de eigen map van het
  lijstbestand staat.

In een actie staan deze tekens voor delen van de naam van elk bestand:

| U schrijft | Het wordt |
|---|---|
| `!` | De naam zonder extensie |
| `.!` | De extensie, met de punt |
| `!\` | De map van het bestand, eindigend op `/` |
| `!/` | De map van het bestand, zonder de laatste `/` |
| `!!` | Een `!` |

Aan een actie zonder een van deze wordt de naam van het bestand aan het einde toegevoegd: `cp` wordt `cp naam`.

## Groep selecteren

`Gray +` markeert de bestanden van het paneel die bij een [bestandsmasker](#bestandsmaskers) passen, en `Gray -` heft
hun markering op. In het menu *Paneel* zijn dit ook *Groep selecteren* en *Groep deselecteren*.

![Het venster Selecteren, met een bestandsmasker en de optie Behalve masker](shots/select-group.svg)

*Behalve masker* keert het masker om: de bestanden die er niet bij passen, worden gemarkeerd of gedemarkeerd.

## Kolommen instellen

`Alt+K`, of *Paneel > Kolommen instellen*, kiest wat de gedetailleerde weergave naast elke naam toont: *Grootte*,
*Kenmerken*, *Koppelingen*, *Eigenaar* en *Datum*.

![Het venster Kolommen instellen, met Grootte en Datum aangevinkt](shots/columns-setup.svg)

- *OK* toont de kolommen die zijn aangevinkt.
- *Beknopt* toont alleen namen.
- *Volledig* toont elke kolom behalve *Koppelingen*.

De kolommen waarmee een nieuw paneel begint, staan op de pagina [Kolommen](settings.md#kolommen) van de
instellingen.

## Duplicaten zoeken

*Paneel > Duplicaten zoeken* zoekt onder de map van het paneel naar bestanden met dezelfde inhoud en toont ze in
het paneel, zoals een zoekopdracht dat doet.

![Het venster Duplicaten zoeken: een bestandsmasker voor afbeeldingen, een minimale grootte, en In submappen zoeken aangevinkt](shots/find-duplicates.svg)

- *Masker* kiest welke bestanden worden vergeleken.
- *Minimale grootte* laat kleinere bestanden weg.
- *In submappen zoeken* zoekt ook in de mappen eronder.

De groepen die de meeste ruimte verspillen, komen eerst, en de bestanden van een groep blijven bij elkaar, hoe het
paneel ook gesorteerd is. Er wordt niets gemarkeerd: markeer de kopieën die u niet wilt en wis ze met `F8`.
Symbolische koppelingen worden overgeslagen, en twee hard gekoppelde namen van één bestand gelden niet als
duplicaten.

## Opdracht in paneel

`Alt+Y`, of *Paneel > Opdracht in paneel*, voert een shellopdracht uit in de map van het paneel en toont de
bestanden die ze afdrukt, één bestandsnaam per regel, als de lijst van het paneel. Het is bedoeld voor opdrachten
die antwoord geven op "welke bestanden?":

![Het venster Opdracht in paneel met git ls-files --modified ingetypt](shots/panelize.svg)

```sh
git ls-files -m
grep -l TODO *.py
```

Een opdrachtregel die begint met `|` doet hetzelfde zonder het venster.

## Mappengeschiedenis

`Alt+BkSp`, of *Paneel > Mappengeschiedenis*, toont de mappen waar de panelen zijn geweest, de laatste eerst.
*Ga naar* opent de map onder de cursor in het actieve paneel, en *Item verwijderen* haalt die uit de lijst.

![Het venster Mappengeschiedenis: zeven mappen, de laatst bezochte eerst, en de knoppen Ga naar, Item verwijderen en Annuleren](shots/directory-history.svg)

## Een map onthouden

*Paneel > Onthouden voor deze map* bewaart de sorteervolgorde, de weergave en het bestandsmasker die het paneel nu
toont, en gebruikt ze telkens wanneer een paneel in die map staat. *Ook voor de submappen* toont elke map eronder
op dezelfde manier, tenzij er een voor zichzelf is onthouden.

*Lijst van onthouden mappen* toont de onthouden mappen. `Enter` gaat naar een ervan, en `Del` vergeet die.
