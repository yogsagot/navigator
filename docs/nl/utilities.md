# Hulpmiddelen

## Proceslijst

*Hulpmiddelen > Proceslijst* toont de lopende processen.

![Het venster Proceslijst: acht processen met hun gebruiker, toestand, CPU-aandeel, geheugen en opdracht](shots/process-list.svg)

| Toets | Wat hij doet |
|---|---|
| Typen, `F4` | De lijst filteren op de processen waarvan de opdracht, naam, gebruiker of het nummer de tekst bevat; `Esc` wist het filter |
| `Ctrl+T` | De processen tonen als een boom van ouders en kinderen |
| `Ctrl+H` | Alleen uw eigen processen tonen |
| `Ctrl+P`, `Ctrl+U`, `Ctrl+E`, `Ctrl+L`, `Ctrl+Z`, `Ctrl+N` | Sorteren op nummer, gebruiker, toestand, CPU-belasting, geheugen, opdracht |
| `Left`, `Right` | Lange opdrachten verschuiven |
| `F3` | De details van een proces tonen |
| `F7` | Een signaal naar keuze sturen |
| `F8`, `Del` | Het proces beëindigen, na een vraag |
| `Ctrl+R` | De lijst opnieuw inlezen |

Een klik op de titel van een kolom sorteert daarop. Wordt een signaal geweigerd bij gebrek aan rechten, dan wordt
u aangeboden het als root te sturen.

## Services

*Hulpmiddelen > Services* somt de services van het systeem op en bestuurt ze, via systemd, OpenRC, runit of
SysVinit.

![Het venster Services: zeven units met hun toestand en of ze bij het opstarten starten](shots/services.svg)

| Toets | Wat hij doet |
|---|---|
| `Enter` | De details van een service tonen |
| `F3` | Het logboek ervan tonen, en volgen |
| `F4` | De configuratie ervan bewerken |
| `F5`, `F6`, `F7` | Starten, herstarten, herladen |
| `F8`, `Del` | Stoppen, na een vraag |
| `Ctrl+E`, `Ctrl+D` | Starten bij het opstarten inschakelen en uitschakelen |
| `Ctrl+U` | Uw eigen services tonen |
| `Ctrl+A` | Units van elk type tonen |
| `Ctrl+S` | De lijst filteren |
| `Ctrl+R` | De lijst opnieuw inlezen |

Een systeemservice wijzigen vraagt meestal om root, wat u wordt aangeboden.

## Systeemmonitor

*Hulpmiddelen > Systeemmonitor* toont de belasting van elke processor, het geheugen en de swap die in gebruik
zijn, en de temperaturen en ventilatorsnelheden die de machine meldt.

![Het venster Systeemmonitor: een balk voor elke processor, geheugen en swap, en twee temperaturen](shots/system-monitor.svg)

## De omgeving bewerken

*Hulpmiddelen > Omgeving bewerken* toont de omgevingsvariabelen die programma's meekrijgen die vanuit Navigator
worden gestart, en laat u ze wijzigen.

![Het venster Omgevingsvariabelen bewerken: de variabelen in een lijst en de waarde van die onder de cursor](shots/environment.svg)

- *Variabelen* somt de namen op. De waarde van de variabele onder de cursor staat op de regel *Waarde*, waar u
  die kunt bewerken.
- *Hernoemen* geeft de variabele een andere naam.
- *Toevoegen* voegt een nieuwe variabele toe.
- *Wissen* verwijdert de variabele onder de cursor.
- *OK* bewaart de wijzigingen; *Annuleren* laat ze allemaal vallen.

De wijzigingen gelden voor de programma's die Navigator vanaf dat moment start: de externe viewer en editor, de
opdrachten van het gebruikersmenu, en de shell in de console. Ze blijven gelden tot u Navigator verlaat.

## Systeeminformatie

*Hulpmiddelen > Systeeminformatie* toont wat de machine is: het *Moederbord* en de processor, de
*Schijfstations*, het *Geheugen*, en onder *Overig* het systeem, de kernel ervan, de naam van de host en hoe lang
die al draait.

![Het venster Systeeminformatie: het moederbord, de schijven, het geheugen en het systeem](shots/system-information.svg)

## Kalender

*Hulpmiddelen > Kalender* toont een maand, met vandaag gemarkeerd. Onder de weken staat de dag onder de cursor
voluit geschreven in de datumnotatie van de instellingen [Land](settings.md#land).

![Het venster Kalender met januari 2026](shots/calendar.svg)

| Toets | Wat hij doet |
|---|---|
| Pijltoetsen | Van dag naar dag gaan |
| `PgUp`, `PgDn` | De vorige en de volgende maand |
| `Ctrl+PgUp`, `Ctrl+PgDn` | Het vorige en het volgende jaar |
| `M`, `Y` | Een maand, of een jaar, uit een lijst kiezen |
| `T` | Naar vandaag gaan; ook de knop *Naar vandaag* |
| `C` | Wisselen tussen de andere kalender en de gregoriaanse |
| `Esc` | De kalender sluiten |

Het menu *Kalender* heeft dezelfde opdrachten en nog twee. *Kalendersysteem* toont de maand in een andere
kalender, zoals de Hebreeuwse, de islamitische of de Perzische. *Kalenderweergave* bepaalt wat ervan naast de
gregoriaanse maand wordt getoond: alleen de maand ervan, de dag erin voluit geschreven onder de gregoriaanse maand,
de maand ervan met de gregoriaanse dag eronder voluit geschreven, of de twee maanden naast elkaar.

## Tekentabel

`Ctrl+B`, of *Hulpmiddelen > Tekentabel*, zoekt een teken en typt het waar de cursor staat.

![Het venster Tekentabel: de blokken links, de tekens van Basic Latin, en de naam en codes van het gekozen teken](shots/character-table.svg)

- *Zoeken* vindt tekens op naam, zoals `arrow` of `euro`.
- De lijst links kiest een groep tekens, en de regel eronder beperkt de groepen op naam.
- Het raster rechts toont de groep. Het teken onder de cursor wordt onderaan beschreven.
- *Invoegen* typt het teken, en *Kopiëren* zet het op het klembord.

Op een terminal die op gewone ASCII-tekens is ingesteld, is de tabel de *ASCII-tabel* van DOS Navigator: 256
tekens, met de code van het teken onder de cursor decimaal en hexadecimaal.

## SmartPad

`Alt+Q`, of *SmartPad* in het menu `≡`, opent een kladblok dat van de ene sessie naar de volgende bewaard blijft.
Telkens als het opent, voegt het aan het einde een regel met de datum en tijd toe en zet de cursor eronder, zodat
het kladblok leest als een logboek. Het is een [editor](editor.md)-venster, en het slaat zichzelf op wanneer u het
sluit.

## Het systeemmenu

Het menu `≡`, aan de linkerkant van de menubalk, bevat wat bij Navigator als geheel hoort.

| Menu-item | Wat het doet |
|---|---|
| *Over* | Toont de versie, de licentie en de auteur |
| *Opdrachtpalet* | Vindt elke [opdracht](windows.md#opdrachtpalet) aan de hand van een paar van zijn letters |
| *Scherm vernieuwen* | Tekent het hele scherm opnieuw, over wat een ander programma erop heeft achtergelaten |
| *Schermrust* | Start de schermbeveiliging nu |
| *Schermgrijper*, `Shift+Alt+Ins` | Kopieert een rechthoek van het scherm naar het klembord |
| *Gebruikersscherm*, `Alt+F5` | Toont de [console](console.md#de-console) tot er een toets wordt ingedrukt |
| *Uitvoervenster*, `Ctrl+O` | Zet de vensters weg om in de console te typen, en brengt ze terug |
| *SmartPad*, `Alt+Q` | Opent het [kladblok](#smartpad) |
| *Prullenbak aan/uit* | Toont of verbergt de prullenbak waarop bestanden worden neergezet om ze te verwijderen |
| *Spellen > Tetris en Pentix*, `Alt+F9` | Opent [het spel](game.md) |

`Alt+X` verlaat Navigator. Er wordt eerst gevraagd; *Niet meer vragen* in de vraag, of *Vragen bij afsluiten* op
de pagina [Bevestigingen](settings.md#bevestigingen), schakelt de vraag uit.
