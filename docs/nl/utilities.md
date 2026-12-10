# Hulpmiddelen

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
| *Spel*, `Alt+F9` | Opent [het spel](game.md) |

`Alt+X` verlaat Navigator. Er wordt eerst gevraagd; *Niet meer vragen* in de vraag, of *Vragen bij afsluiten* op
de pagina [Bevestigingen](settings.md#bevestigingen), schakelt de vraag uit.
