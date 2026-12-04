# Vinduer

Filhåndteringer, fremvisere, editorer og værktøjer åbner hver i et vindue for sig selv på skrivebordet. Menuen
*Vinduer* ordner dem.

## At arbejde med vinduer

| Tast | Hvad den gør |
|---|---|
| `F9` | Gå til det næste vindue |
| `Shift+F9` | Gå til det forrige vindue |
| `Alt+0` | Vis vinduerne i en liste |
| `Alt+Z` | Zoom vinduet til hele skrivebordet, og tilbage |
| `Ctrl+F5` | Flyt vinduet med piletasterne, eller ændr størrelsen med `Shift` og piletasterne; `Enter` beholder det, `Esc` sætter det tilbage |
| `Ctrl+F4` | Luk vinduet |

*Vinduer > Side om side* og *Overlappende* ordner alle vinduer på én gang, og *Luk alle* lukker dem alle. Med musen
trækker du et vindue i dets øverste kant, ændrer størrelsen i dets nederste højre hjørne og klikker på et vindue
for at bringe det frem.

Hvert vindue har et nummer, som vises i vinduelisten.

## To visninger af én tekst

*Vinduer > Ny visning*, eller *Editor > Fil > Ny visning*, åbner et andet vindue på teksten i den forreste editor.
Begge viser den samme tekst: det, du skriver i det ene, vises i det andet, og de deler én fortrydelseshistorik og
én gemning. Hvert har sin egen markør, rulning og blok, så du kan arbejde to steder i en lang fil på samme tid.

## Handlinger i baggrunden

En kopiering, en flytning eller en sletning kan sendes i baggrunden med *Baggrund* i dens fremdriftsboks. En
procentdel på menulinjen viser så, hvor langt den er, og et `?` at den venter på et svar. *Vinduer >
Baggrundshandling*, eller et klik på procentdelen, henter fremdriftsboksen frem igen; når mere end én handling
kører, viser den først dem, den ældste først, med markøren på en, der venter på et svar.

## At gemme skrivebordet

*Valg > Gem skrivebordet* gemmer de vinduer, der er åbne: hver filhåndtering med sine paneler, mapper, visninger
og sortering, hver editor på sin fil og sit sted, hver fremviser på sin fil og sit sted, hver tabel på sin post,
trævinduet, vinduet Drev, lommeregneren, kalenderen og hvor hvert vindue står. *Valg > Indlæs skrivebordet* lukker
de vinduer, der er åbne nu, og sætter de gemte tilbage; det aktive panel bliver i den mappe, det er i nu, medmindre
*Behold mappe* er afkrydset på siden [Opstart](settings.md#opstart) i indstillingerne. Når *Gem skrivebordet
automatisk* er afkrydset dér, gemmes skrivebordet, når du afslutter, og sættes tilbage ved næste start; mapper
angivet på [kommandolinjen](command-line.md) går forud for de gemte.

## Vindueliste

`Alt+0`, eller *Vinduer > Liste*, viser de åbne vinduer, det forreste først.

![Boksen Vindueshåndtering med fire vinduer: en editor, en fremviser, lommeregneren og filhåndteringen](shots/window-list.svg)

- *OK*, eller `Enter`, går til vinduet under markøren.
- Et ciffer går direkte til vinduet med det nummer.
- *Luk* lukker vinduet under markøren. Listen forbliver åben, så du kan lukke flere.
- *Annuller* lader alt være, som det er.

## Kommandopalet

`Alt+Shift+P`, eller *Kommandopalet* i menuen `≡`, viser alle kommandoer, der gælder, hvor du er: menuernes
punkter, det aktive vindues egne iblandt dem, og de kommandoer, som kun en tast kører. Hver vises med sin tast, og
en, der ikke kan køre nu, er gråt.

![Kommandopaletten med 'copy' skrevet ind og de tre kommandoer, der passer](shots/command-palette.svg)

Skriv nogle få bogstaver af en kommando, i rækkefølge, for at indsnævre listen. `Enter` kører kommandoen under
markøren, og `Esc` lukker listen.
