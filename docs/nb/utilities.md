# Verktøy

## Rediger miljø

*Verktøy > Rediger miljø* viser miljøvariablene programmer som startes fra Navigator får, og lar deg endre dem.

![Redigering av miljøvariabler: variablene i en liste og verdien til den under markøren](shots/environment.svg)

- *Variabler* lister navnene. Verdien til den under markøren står på linjen *Verdi*, der du kan redigere den.
- *Gi nytt navn* gir variabelen et annet navn.
- *Legg til* legger til en ny variabel.
- *Slett* fjerner variabelen under markøren.
- *OK* beholder endringene; *Avbryt* forkaster dem alle.

Endringene gjelder programmene Navigator starter fra da av: den eksterne visningen og redigereren, brukermenyens
kommandoer og skallet i konsollen. De varer til du forlater Navigator.

## Systeminformasjon

*Verktøy > Systeminformasjon* viser hva maskinen er: *Hovedkort* og prosessor, *Diskstasjoner*, *Minne*, og under
*Annet* systemet, kjernen, vertens navn og hvor lenge den har vært oppe.

![Boksen Systeminformasjon: hovedkortet, diskene, minnet og systemet](shots/system-information.svg)

## Kalender

*Verktøy > Kalender* viser en måned, med dagens dato markert. Under ukene er dagen under markøren skrevet ut i
datoformatet fra innstillingene for [Land](settings.md#land).

![Vinduet Kalender som viser januar 2026](shots/calendar.svg)

| Tast | Hva den gjør |
|---|---|
| Piltaster | Flytter fra dag til dag |
| `PgUp`, `PgDn` | Forrige og neste måned |
| `Ctrl+PgUp`, `Ctrl+PgDn` | Forrige og neste år |
| `M`, `Y` | Velger en måned, eller et år, fra en liste |
| `T` | Går til i dag; også knappen *Til dagens dato* |
| `C` | Bytter mellom den andre kalenderen og den gregorianske |
| `Esc` | Lukker kalenderen |

Menyen *Kalender* har de samme kommandoene og to til. *Kalendersystem* viser måneden i en annen kalender, for
eksempel den hebraiske, den islamske eller den persiske. *Kalendervisning* sier hva av den som vises ved siden av
den gregorianske måneden: bare måneden, dagen skrevet ut i den under den gregorianske måneden, måneden med den
gregorianske dagen skrevet ut under, eller de to månedene side ved side.

## Tegntabell

`Ctrl+B`, eller *Verktøy > Tegntabell*, finner et tegn og skriver det der markøren står.

![Boksen Tegntabell: blokkene til venstre, tegnene i Basic Latin, og navnet og kodene til det valgte](shots/character-table.svg)

- *Søk* finner tegn etter navn, for eksempel `arrow` eller `euro`.
- Listen til venstre velger en gruppe tegn, og linjen under den snevrer inn gruppene etter navn.
- Rutenettet til høyre viser gruppen. Tegnet under markøren er beskrevet nederst.
- *Sett inn* skriver tegnet, og *Kopier* legger det på utklippstavlen.

På en terminal satt til rene ASCII-tegn er tabellen DOS Navigators *ASCII-tabell*: 256 tegn, med koden til det
under markøren i desimal og hex.

## SmartPad

`Alt+Q`, eller *SmartPad* i menyen `≡`, åpner en notatblokk som beholdes fra en økt til den neste. Hver gang den
åpnes, legger den til en linje med dato og klokkeslett på slutten og setter markøren under den, så blokken leses
som en logg. Den er et [redigerer](editor.md)-vindu, og den lagrer seg selv når du lukker den.

## Systemmenyen

Menyen `≡`, ytterst til venstre på menylinjen, har det som hører til Navigator som helhet.

| Valg | Hva det gjør |
|---|---|
| *Om* | Viser versjonen, lisensen og forfatteren |
| *Kommandopalett* | Finner en hvilken som helst [kommando](windows.md#kommandopaletten) med noen få av bokstavene |
| *Oppdater skjermen* | Tegner hele skjermen på nytt, over det et annet program la igjen på den |
| *Skjermhvile* | Starter skjermspareren nå |
| *Skjermfanger*, `Shift+Alt+Ins` | Kopierer et rektangel av skjermen til utklippstavlen |
| *Brukerskjerm*, `Alt+F5` | Viser [konsollen](console.md#konsollen) til en tast trykkes |
| *Utdatavindu*, `Ctrl+O` | Legger vinduene bort for å skrive i konsollen, og henter dem tilbake |
| *SmartPad*, `Alt+Q` | Åpner [notatblokken](#smartpad) |
| *Papirkurv av/på* | Viser eller skjuler papirkurven som filer slippes på for å slettes |
| *Spill*, `Alt+F9` | Åpner [spillet](game.md) |

`Alt+X` forlater Navigator. Den spør først; *Spør ikke igjen* i spørsmålet, eller *Bekreft avslutning* på siden
[Bekreftelser](settings.md#bekreftelser), slår spørsmålet av.
