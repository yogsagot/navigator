# Paneler

Filhåndteringen viser to paneler side om side, hver med en liste over filerne i én mappe. Det ene panel er aktivt:
det har markørlinjen, og kommandoer virker på dets filer og foreslår som regel det andet panels mappe som sted at
lægge et resultat.

![Et panel: mapper først, derefter filer med deres størrelser og tre linjer om filen under markøren](shots/panel.svg)

## Flytte rundt

| Tast | Hvad den gør |
|---|---|
| `Tab` | Skift til det andet panel |
| `Up`, `Down`, `PgUp`, `PgDn`, `Home`, `End` | Flyt markøren |
| `Enter` | Gå ind i en mappe eller et arkiv, kør et program eller åbn en fil |
| `Backspace`, `Ctrl+PgUp` | Gå til den overordnede mappe |
| `Ctrl+\` | Gå til rodmappen |
| `Ctrl+R` | Læs mappen igen |
| `Alt+Backspace` | Vis de mapper, du har været i |
| `Alt+=` | Vis den samme mappe i det andet panel |
| `Ctrl+U` | Byt om på de to paneler |

Når du skriver bogstaver, havner de på kommandolinjen under panelerne; se [kommandolinjen](console.md).

Et panel læser selv sin mappe igen, når der ændres noget i den.

## Visninger

`Ctrl+Y` skifter mellem tre visninger af et panel:

![Et panel i den detaljerede visning: hver fils navn, størrelse, attributter og dato i kolonner](shots/panel-detailed.svg)

- *Enkel*: navne og størrelser.
- *Detaljeret*: navne med størrelse, attributter, ejer og dato i kolonner. `Alt+K` vælger kolonnerne.
- *Liste*: kun navne, i flere kolonner.

I den enkle og den detaljerede visning ruller `Left` og `Right` lange navne. I den detaljerede visning sorterer et
klik på en kolonnes titel efter den kolonne, og endnu et klik vender rækkefølgen om.

`Ctrl+H` viser eller skjuler skjulte filer, og `Alt+I` viser eller skjuler linjerne under listen.

## Sortering

`Alt+B` vælger et panels rækkefølge: efter navn, filtypenavn, størrelse, tid, attributter, ejer eller type, hver i
begge retninger, eller usorteret. Mapper vises før filer.

## Markering af filer

Kommandoer virker på de markerede filer eller, når ingen er markeret, på filen under markøren.

| Tast | Hvad den gør |
|---|---|
| `Ins`, eller `Space` med en tom kommandolinje | Markér eller fjern markeringen af filen, og gå et trin ned |
| `Gray +` | Markér de filer, der passer til en maske |
| `Gray -` | Fjern markeringen af de filer, der passer til en maske |
| `Gray *` | Vend markeringerne om |
| `Ctrl+A` | Markér alt |

Med musen markerer den midterste knap en fil, og at trække med den markerer alle filer, der passeres. `Shift`
eller `Ctrl` sammen med et venstreklik markerer fra markøren til den fil, der klikkes på.

Linjerne under listen fortæller, hvor mange filer der er markeret, og deres samlede størrelse.

## Hurtigsøgning

`Ctrl+S` starter en søgning efter navn: skriv de første bogstaver, så går markøren til det første navn, der
begynder med dem. `Ctrl+S` igen går til det næste. `Esc` afslutter søgningen; enhver anden tast afslutter den og
gør, hvad den ellers gør, så `Enter` går direkte ind i den fundne mappe.

## Kopiering via udklipsholderen

`Ctrl+C` kopierer markeringen og `Ctrl+X` klipper den; `Ctrl+V` i en anden mappe indsætter filerne der og spørger,
som [Kopiér og flyt](file-operations.md#kopiér-og-flyt) gør. `Esc` glemmer filerne. Disse taster virker på panelet,
mens kommandolinjen er tom.

## Den anden side

Den side, der ikke er aktiv, kan vise noget andet i panelets sted:

| Tast | Hvad den viser |
|---|---|
| `Ctrl+T` | Et træ af mapper |
| `Ctrl+Q` | En hurtigvisning af filen under markøren |
| `Ctrl+L` | [Information](#informationspanelet) om mappen, disken og filen under markøren |

Den samme tast sætter panelet tilbage. `Ctrl+F1` og `Ctrl+F2` skjuler den venstre og den højre side, `Ctrl+P`
skjuler den side, der ikke er aktiv, og `Alt+Left` og `Alt+Right` flytter skillelinjen mellem siderne.

`Alt+F12` skifter til Miller-kolonner: en række smalle kolonner, en for hver mappe på vejen, med en forhåndsvisning
af det, der er under markøren.

![Miller-kolonner: mappen src, mappen navkit i den med widget.py under markøren, og begyndelsen af widget.py's tekst](shots/miller.svg)

## Informationspanelet

`Ctrl+L` sætter oplysninger om det aktive panel i det andet panels sted, og `Ctrl+L` igen sætter panelet tilbage.
Det følger det aktive panel, mens du flytter dig:

![Informationspanelet: mappen og dens totaler, filen under markøren med type, størrelse, tider, attributter, ejer og links, diskens størrelse, ledige plads og navn samt hukommelsen](shots/info-panel.svg)

- mappens navn og hvor mange filer den indeholder og deres størrelse;
- filen under markøren: dens type, størrelse, tider, attributter, ejer, antal links og inode. Et billede, en lyd,
  en video, en PDF og et program får mere: deres størrelse i pixel, længde, spor, sider eller de biblioteker, et
  program kræver. Det, en lyd eller en video får, kræver FFmpegs `ffprobe`;
- det filsystem, mappen ligger på: dets størrelse, den ledige plads og dets enhed eller navn. På en server vises
  serveren og hvordan forbindelsen oprettes; i et arkiv vises arkivet;
- computerens hukommelse, hvad programmer stadig må bruge, og hvad Navigator selv optager;
- mappens informationsfil, `DirInfo` eller `File_ID.DIZ`, når der er en.

Når der er mere, end der er plads til, flytter `Tab` tastaturet ind i det, så du kan rulle med piletasterne, `PgUp`
og `PgDn`; musehjulet ruller det også. Siden [Info panel](settings.md#infopanel) i indstillingerne vælger, hvilke
linjer der vises.

## Mere end én filhåndtering

`Ctrl+F3` åbner endnu et filhåndteringsvindue. Se [Vinduer](windows.md) om at skifte mellem vinduer.

## Filmasker

Flere bokse tager en filmaske. En maske er et eller flere mønstre adskilt af `;`, hvor `*` står for vilkårlig
tekst og `?` for et vilkårligt tegn. Et mønster, der begynder med `-`, udelukker det, det passer til, og det sidste
mønster, der passer til et navn, afgør: `*;-*.bak` er alle filer undtagen sikkerhedskopier.

## Panelindstillinger

`Alt+S`, eller *Panel > Panelopsætning*, bestemmer, hvordan det aktive panel viser sine filer. De samme valg for
alle nye paneler findes på siden *Panelstandard* i [indstillingerne](settings.md#panelstandard).

- *Sortering* vælger rækkefølgen: efter navn, filtypenavn, størrelse, tid, attributter, ejer eller type, eller
  usorteret. *Omvendt rækkefølge* vender den om.
- *Mappestørrelse* tæller hver mappes størrelse og viser den.
- *Aktuel fil*, *Markerede filer*, *Summer* og *Ledig plads* vælger de linjer, der vises under listen.
- *Farv filer* farver filer efter deres type.
- *Kørbare først* og *Arkiver først* viser disse filer før de andre.
- *Filmaske* begrænser panelet til de filer, der passer til en [maske](#filmasker).

## Filter

`Alt+Del`, eller *Panel > Markering > Avanceret filter*, vælger, hvilke filer panelet viser, efter deres
filtypenavne. Boksen viser `*` og én maske for hvert filtypenavn, der findes i mappen.

![Boksen Filter: en maske for hvert filtypenavn i mappen, to af dem markeret](shots/filter.svg)

- `Space` eller `Ins` markerer en maske og går videre til den næste. `+` markerer alle, `-` ingen, og `*` vender
  markeringerne om.
- *Vis* får panelet til at vise de markerede masker, eller den under markøren, når ingen er markeret.
- *Skjul* får panelet til at udelade dem.
- *Luk* lukker boksen. Den forbliver åben efter *Vis* og *Skjul*, så du kan blive ved med at vælge.

Hvis du vælger `*`, vises alt igen.

## Søg efter filer

`Alt+F7`, eller *Fil > Søg*, søger efter filer på navn og på indhold.

![Boksen Søg efter fil: en filmaske, den tekst der skal findes, valg og omfang](shots/find-file.svg)

- *Filmaske* er de navne, der skal søges efter. Et almindeligt ord uden `*` og uden punktum finder alle navne, der
  begynder med det.
- *Tekst at søge* begrænser søgningen til filer, der indeholder teksten. Lad feltet være tomt for kun at søge på
  navn.

### Valg

- *Avanceret søgning* anvender også de grænser, der er sat med knappen *Avanceret*.
- *Forskel på store/små* skelner mellem store og små bogstaver i teksten.
- *Rekursiv søgning* leder også i undermapperne.
- *Hele ord* springer tekst over, der er en del af et længere ord.
- *Regulært udtryk* læser teksten som et regulært udtryk, der matches på tværs af linjer.

### Omfang

- *Hele disken* søger på hele den disk, panelet ligger på.
- *Aktuel mappe* søger i panelets mappe.
- *Alle drev* søger på alle diske.

### Resultaterne

De fundne filer vises i panelet med titlen *Søg:* og masken. Du kan se, redigere, kopiere og slette dem der som alle
andre filer; linjen under panelet siger, hvilken mappe hver enkelt ligger i. `Enter` på `..` går tilbage til den
mappe, du søgte fra.

### Avanceret søgning

Knappen *Avanceret* sætter grænser, der gælder, mens *Avanceret søgning* er afkrydset:

- *Dato efter* og *Dato før* begrænser filerne efter, hvornår de er ændret. Datoer skrives år-måned-dag, fx
  `2026-01-31`.
- *Størrelse større end* og *Størrelse mindre end* begrænser dem efter størrelse.
- *Type* begrænser dem til kørbare filer, symbolske links, skjulte filer, skrivebeskyttede filer eller ødelagte
  links.

*Ryd alle* fjerner alle grænser.

### Erstat i filer

`Alt+Shift+F7` åbner den samme boks med én linje mere, *Erstat med*. Den finder filerne på samme måde og erstatter
teksten i hver af dem.

## Opret en listefil

`Alt+L`, eller *Panel > Opret listefil*, skriver navnene på de markerede filer i en tekstfil.

![Boksen Opret listefil: listens navn, en handling for hver fil og to valg](shots/make-list.svg)

- *Filnavn* er den fil, der skrives. Findes den allerede, bliver du spurgt, om den skal erstattes, eller om der skal
  tilføjes til dens slutning.
- *Handling* gør listen til et script, når den er udfyldt: én linje pr. fil, hvor filens navn sættes ind i den
  tekst, du angiver. Flere linjer pr. fil adskilles med `;`.
- *Gem stinavne i listefilen* skriver hver fils hele sti, ikke kun dens navn.
- *Afgør automatisk om stinavne er nødvendige* skriver kun en sti for en fil, der ikke ligger i listefilens egen
  mappe.

I en handling står disse for dele af hver fils navn:

| Du skriver | Det bliver til |
|---|---|
| `!` | Navnet uden filtypenavn |
| `.!` | Filtypenavnet med dets punktum |
| `!\` | Filens mappe, sluttende med `/` |
| `!/` | Filens mappe, uden det sidste `/` |
| `!!` | Et `!` |

En handling uden nogen af disse får filens navn føjet til slutningen: `cp` bliver til `cp navn`.

## Markér gruppe

`Gray +` markerer de filer i panelet, der passer til en [filmaske](#filmasker), og `Gray -` fjerner markeringen.
De hedder også *Markér gruppe* og *Afmarkér gruppe* i menuen *Panel*.

![Boksen Markér med en filmaske og valget Uden maske](shots/select-group.svg)

*Uden maske* vender masken om: de filer, den ikke passer til, markeres eller afmarkeres.

## Opsætning af kolonner

`Alt+K`, eller *Panel > Opsæt kolonner*, vælger, hvad den detaljerede visning viser ved siden af hvert navn:
*Størrelse*, *Attributter*, *Links*, *Ejer* og *Dato*.

![Boksen Opsætning af kolonner med Størrelse og Dato afkrydset](shots/columns-setup.svg)

- *OK* viser de kolonner, der er afkrydset.
- *Kort* viser kun navne.
- *Fuld* viser alle kolonner undtagen *Links*.

De kolonner, et nyt panel starter med, findes på siden [Kolonner](settings.md#kolonner) i indstillingerne.

## Find dubletter

*Panel > Find dubletter* leder under panelets mappe efter filer med samme indhold og viser dem i panelet, som en
søgning gør.

![Boksen Find dubletter: en filmaske for billeder, en mindste størrelse og Søg i undermapper afkrydset](shots/find-duplicates.svg)

- *Filmaske* vælger, hvilke filer der sammenlignes.
- *Mindste størrelse* udelader mindre filer.
- *Søg i undermapper* leder også i mapperne nedenunder.

De grupper, der spilder mest plads, kommer først, og en gruppes filer bliver sammen, uanset hvordan panelet er
sorteret. Intet bliver markeret: markér de kopier, du ikke vil have, og slet dem med `F8`. Symbolske links
springes over, og to hårde navne på én fil tæller ikke som dubletter.

## Kommando i panel

`Alt+Y`, eller *Panel > Kommando i panel*, kører en shell-kommando i panelets mappe og viser de filer, den
udskriver, ét filnavn pr. linje, som panelets liste. Den er til kommandoer, der svarer på "hvilke filer?":

![Boksen Kommando i panel med git ls-files --modified skrevet ind](shots/panelize.svg)

```sh
git ls-files -m
grep -l TODO *.py
```

En kommandolinje, der begynder med `|`, gør det samme uden boksen.

## Mappehistorik

`Alt+BkSp`, eller *Panel > Mappehistorik*, viser de mapper, panelerne har været i, den seneste først. *Gå til*
åbner den under markøren i det aktive panel, og *Slet post* fjerner den fra listen.

![Boksen Mappehistorik: syv mapper, den senest besøgte først, og knapperne Gå til, Slet post og Annuller](shots/directory-history.svg)

## At huske en mappe

*Panel > Husk for denne mappe* gemmer den sortering, visning og filmaske, panelet viser nu, og bruger dem, hver
gang et panel er i den mappe. *Også for dens undermapper* viser alle mapper nedenunder på samme måde, medmindre en
er husket for sig selv.

*Liste over huskede mapper* viser de huskede mapper. `Enter` går til en, og `Del` glemmer den.
