# Vinduer

Filbehandlere, visninger, redigerere og verktøy åpnes hver i sitt eget vindu på skrivebordet. Menyen *Vindu*
ordner dem.

## Å arbeide med vinduer

| Tast | Hva den gjør |
|---|---|
| `F9` | Gå til neste vindu |
| `Shift+F9` | Gå til forrige vindu |
| `Alt+0` | List vinduene |
| `Alt+Z` | Forstørr vinduet til hele skrivebordet, og tilbake |
| `Ctrl+F5` | Flytt vinduet med pilene, eller endre størrelsen med `Shift` og pilene; `Enter` beholder plasseringen, `Esc` setter det tilbake |
| `Ctrl+F4` | Lukk vinduet |

*Vindu > Side ved side* og *Overlappende* ordner alle vinduene på én gang, og *Lukk alle* lukker dem alle. Med musen
drar du et vindu etter overkanten, endrer størrelsen med nedre høyre hjørne, og klikker på et vindu for å hente det
fram.

Hvert vindu har et nummer, som vises i vindulisten.

## To visninger av én tekst

*Vindu > Ny visning*, eller *Redigerer > Fil > Ny visning*, åpner et nytt vindu på teksten i redigereren som er
fremst. Begge viser den samme teksten: det du skriver i det ene, vises i det andre, og de deler én angrehistorikk og
én lagring. Hvert har sin egen markør, rulling og blokk, så du kan arbeide to steder i en lang fil samtidig.

## Operasjoner i bakgrunnen

En kopiering, en flytting eller en sletting kan sendes til bakgrunnen med *Bakgrunn* i fremdriftsboksen. En prosent
på menylinjen viser da hvor langt den er kommet, og et `?` at den venter på svar. *Vindu > Bakgrunnshandling...*,
eller et klikk på prosenten, henter fremdriftsboksen fram igjen; når mer enn én operasjon kjører, lister den dem
først, den eldste først, med markøren på en som venter på svar.

## Å lagre skrivebordet

*Alternativer > Lagre skrivebordet* husker vinduene som er åpne: hver filbehandler med panelenes mapper, visninger og
sortering, hver redigerer med filen og stedet i den, hver visning med filen og stedet i den, hver tabell med posten
sin, tre-vinduet, Volumer-vinduet, kalkulatoren, kalenderen, og hvor hvert vindu står. *Alternativer > Last inn skrivebordet*
lukker vinduene som er åpne nå og setter de lagrede tilbake; det aktive panelet blir stående i mappen det er i nå,
med mindre *Behold mappe* er avmerket på siden [Oppstart](settings.md#oppstart) i innstillingene. Når
*Lagre skrivebordet automatisk* er avmerket der, lagres skrivebordet når du avslutter og settes tilbake ved neste
start; mapper oppgitt på [kommandolinjen](command-line.md) går foran de lagrede.

## Vindulisten

`Alt+0`, eller *Vindu > Liste*, lister de åpne vinduene, det fremste først.

![Vindusbehandler-boksen med fire vinduer: en redigerer, en visning, kalkulatoren og filbehandleren](shots/window-list.svg)

- *OK*, eller `Enter`, går til vinduet under markøren.
- Et siffer går rett til vinduet med det nummeret.
- *Lukk* lukker vinduet under markøren. Listen blir stående åpen, slik at du kan lukke flere.
- *Avbryt* lar alt være som det er.

## Kommandopaletten

`Alt+Shift+P`, eller *Kommandopalett* i menyen `≡`, lister hver kommando som gjelder der du er: menyenes valg, med
det aktive vinduets egne iblant dem, og kommandoene som bare en tast kjører. Hver vises med tasten sin, og en som ikke
kan kjøres nå, er grået ut.

![Kommandopaletten med «copy» skrevet inn og de tre kommandoene som passer](shots/command-palette.svg)

Skriv noen bokstaver av en kommando, i rekkefølge, for å innsnevre listen. `Enter` kjører kommandoen under
markøren, og `Esc` lukker listen.
