# Værktøjer

## Redigér miljøet

*Værktøjer > Redigér miljø* viser de miljøvariabler, som programmer startet fra Navigator får, og
lader dig ændre dem.

![Miljøvariabel-editoren: variablerne på en liste og værdien af den, markøren står på](shots/environment.svg)

- *Variabler* viser navnene. Værdien af den, markøren står på, står på linjen *Værdi*, hvor du kan redigere
  den.
- *Omdøb* giver variablen et andet navn.
- *Tilføj* tilføjer en ny variabel.
- *Slet* fjerner den variabel, markøren står på.
- *OK* beholder ændringerne; *Annuller* kasserer dem alle.

Ændringerne når de programmer, Navigator starter, fra nu af: den eksterne fremviser og editor, brugermenuens
kommandoer og shellen i konsollen. De varer, til du forlader Navigator.

## Systeminformation

*Værktøjer > Systeminformation* viser, hvad maskinen er: *Bundkort* og processor, *Diskdrev*,
*Hukommelse*, og under *Andet* systemet, dets kerne, værtens navn og hvor længe den har kørt.

![Boksen Systeminformation: bundkortet, diskene, hukommelsen og systemet](shots/system-information.svg)

## Kalender

*Værktøjer > Kalender* viser en måned med dags dato markeret. Under ugerne er den dag, markøren står på, skrevet ud
i datoformatet fra indstillingerne for [Land](settings.md#land).

![Vinduet Kalender, der viser januar 2026](shots/calendar.svg)

| Tast | Hvad den gør |
|---|---|
| Piletaster | Flytter fra dag til dag |
| `PgUp`, `PgDn` | Den forrige og den næste måned |
| `Ctrl+PgUp`, `Ctrl+PgDn` | Det forrige og det næste år |
| `M`, `Y` | Vælger en måned eller et år fra en liste |
| `T` | Går til i dag; også knappen *Til dagens dato* |
| `C` | Skifter mellem den anden kalender og den gregorianske |
| `Esc` | Lukker kalenderen |

Menuen *Kalender* har de samme kommandoer og to til. *Kalendersystem* viser måneden i en anden kalender,
såsom den hebraiske, den islamiske eller den persiske. *Kalendervisning* angiver, hvad af den der vises ved siden af den gregorianske
måned: kun dens måned, dagen skrevet ud i den under den gregorianske måned, dens måned med den gregorianske dag
skrevet ud under den eller de to måneder side om side.

## Tegntabel

`Ctrl+B` eller *Værktøjer > Tegntabel* finder et tegn og skriver det, hvor markøren står.

![Boksen Tegntabel: blokkene til venstre, tegnene i Basic Latin og navnet og kodene på det valgte](shots/character-table.svg)

- *Søg* finder tegn efter navn, såsom `arrow` eller `euro`.
- Listen til venstre vælger en gruppe tegn, og linjen under den indsnævrer grupperne efter navn.
- Gitteret til højre viser gruppen. Det tegn, markøren står på, beskrives nederst.
- *Indsæt* skriver tegnet, og *Kopiér* lægger det på udklipsholderen.

På en terminal indstillet til almindelige ASCII-tegn er tabellen DOS Navigators *ASCII-tabel*: 256 tegn,
med koden for det tegn, markøren står på, i decimal og hex.

## SmartPad

`Alt+Q` eller *SmartPad* i menuen `≡` åbner en notesblok, der bevares fra en session til den næste. Hver gang den
åbnes, tilføjer den til sidst en linje med dato og klokkeslæt og sætter markøren under den, så blokken læses som en log.
Den er et [editor](editor.md)-vindue og gemmer sig selv, når du lukker den.

## Systemmenuen

Menuen `≡` yderst til venstre på menulinjen har det, der hører til Navigator som helhed.

| Menupunkt | Hvad det gør |
|---|---|
| *Om* | Viser versionen, licensen og forfatteren |
| *Kommandopalet* | Finder enhver [kommando](windows.md#kommandopalet) ud fra nogle få af dens bogstaver |
| *Opdatér skærmen* | Maler hele skærmen igen over det, et andet program har efterladt på den |
| *Skærmhvile* | Starter pauseskærmen nu |
| *Skærmfanger*, `Shift+Alt+Ins` | Kopierer et rektangel af skærmen til udklipsholderen |
| *Brugerskærm*, `Alt+F5` | Viser [konsollen](console.md#konsollen), til der trykkes på en tast |
| *Uddatavindue*, `Ctrl+O` | Lægger vinduerne væk, så du kan skrive i konsollen, og bringer dem tilbage |
| *SmartPad*, `Alt+Q` | Åbner [notesblokken](#smartpad) |
| *Papirkurv til/fra* | Viser eller skjuler den papirkurv, som filer slippes på for at blive slettet |
| *Spil*, `Alt+F9` | Åbner [spillet](game.md) |

`Alt+X` forlader Navigator. Den spørger først; *Spørg ikke igen* i spørgsmålet eller *Bekræft afslutning* på siden
[Bekræftelser](settings.md#bekræftelser) slår spørgsmålet fra.
