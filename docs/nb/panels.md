# Paneler

Filbehandleren viser to paneler side om side, og hvert av dem lister filene i én mappe. Ett av dem er aktivt: det
har markørlinjen, og kommandoer virker på filene i det, og tilbyr gjerne det andre panelets mappe som sted å legge
resultatet.

![Et panel: mapper først, deretter filer med størrelser, og tre linjer om filen under markøren](shots/panel.svg)

## Å bevege seg

| Tast | Hva den gjør |
|---|---|
| `Tab` | Bytt til det andre panelet |
| `Up`, `Down`, `PgUp`, `PgDn`, `Home`, `End` | Flytt markøren |
| `Enter` | Gå inn i en mappe eller et arkiv, kjør et program eller åpne en fil |
| `Backspace`, `Ctrl+PgUp` | Gå til den overordnede mappen |
| `Ctrl+\` | Gå til rotmappen |
| `Ctrl+R` | Les mappen på nytt |
| `Alt+Backspace` | List mappene du har vært i |
| `Alt+=` | Vis den samme mappen i det andre panelet |
| `Ctrl+U` | Bytt om de to panelene |

Bokstaver du skriver, havner på kommandolinjen under panelene; se [kommandolinjen](console.md).

Et panel leser mappen på nytt av seg selv når noe i den endres.

## Visninger

`Ctrl+Y` går gjennom tre visninger av et panel:

![Et panel i den detaljerte visningen: navn, størrelse, attributter og dato for hver fil i kolonner](shots/panel-detailed.svg)

- *Enkel*: navn og størrelser.
- *Detaljert*: navn med størrelse, attributter, eier og dato i kolonner. `Alt+K` velger kolonnene.
- *Liste*: bare navn, i flere kolonner.

I den enkle og den detaljerte visningen ruller `Left` og `Right` lange navn. I den detaljerte visningen sorterer et
klikk på en kolonnetittel etter den kolonnen, og et nytt klikk snur rekkefølgen.

`Ctrl+H` viser eller skjuler skjulte filer, og `Alt+I` viser eller skjuler linjene under listen.

## Sortering

`Alt+B` velger rekkefølgen i et panel: etter navn, filtype, størrelse, tid, attributter, eier eller type, hver i
begge retninger, eller usortert. Mapper listes før filer.

## Å merke filer

Kommandoer virker på de merkede filene, eller på filen under markøren når ingen er merket.

| Tast | Hva den gjør |
|---|---|
| `Ins`, eller `Space` med tom kommandolinje | Merk eller fjern merking av filen og gå ned |
| `Gray +` | Merk filene som passer til en maske |
| `Gray -` | Fjern merkingen av filene som passer til en maske |
| `Gray *` | Snu merkingen |
| `Ctrl+A` | Merk alt |

Med musen merker den midterste knappen en fil, og drar du med den, merkes hver fil du passerer. `Shift` eller `Ctrl`
med et venstreklikk merker fra markøren til filen du klikket på.

Linjene under listen sier hvor mange filer som er merket, og hvor store de er til sammen.

## Hurtigsøk

`Ctrl+S` starter et søk etter navn: skriv de første bokstavene, så går markøren til det første navnet som begynner
med dem. `Ctrl+S` igjen går til det neste. `Esc` avslutter søket; alle andre taster avslutter det og gjør det de
vanligvis gjør, så `Enter` går rett inn i mappen som ble funnet.

## Kopiering via utklippstavlen

`Ctrl+C` kopierer det merkede og `Ctrl+X` klipper det ut; `Ctrl+V` i en annen mappe limer filene inn der, og spør
slik [Kopier og flytt](file-operations.md#kopier-og-flytt) gjør. `Esc` glemmer filene. Disse tastene virker på
panelet mens kommandolinjen er tom.

## Den andre siden

Siden som ikke er aktiv, kan vise noe annet i panelets sted:

| Tast | Hva den viser |
|---|---|
| `Ctrl+T` | Et tre av mapper |
| `Ctrl+Q` | En hurtigvisning av filen under markøren |
| `Ctrl+L` | [Informasjon](#informasjonspanelet) om mappen, disken og filen under markøren |

Den samme tasten setter panelet tilbake. `Ctrl+F1` og `Ctrl+F2` skjuler venstre og høyre side, `Ctrl+P` skjuler
siden som ikke er aktiv, og `Alt+Left` og `Alt+Right` flytter skillelinjen mellom sidene.

`Alt+F12` bytter til Miller-kolonner: en rekke smale kolonner, én for hver mappe på veien, med en forhåndsvisning av
det som ligger under markøren.

![Miller-kolonner: mappen src, mappen navkit inni den med widget.py under markøren, og begynnelsen av widget.py-teksten](shots/miller.svg)

## Informasjonspanelet

`Ctrl+L` setter informasjon om det aktive panelet i det andre panelets sted, og `Ctrl+L` igjen setter panelet
tilbake. Det følger det aktive panelet mens du flytter deg:

![Informasjonspanelet: mappen og summene for den, filen under markøren med type, størrelse, tider, attributter, eier og lenker, diskens størrelse, ledige plass og navn, og minnet](shots/info-panel.svg)

- mappens navn, og hvor mange filer den inneholder og hvor store de er;
- filen under markøren: type, størrelse, tider, attributter, eier, antall lenker og inode. Et bilde, en lyd, en
  video, en PDF og et program får mer: størrelsen i piksler, lengde, strømmer, sider eller bibliotekene et program
  trenger. Det en lyd eller en video får, krever FFmpegs `ffprobe`;
- filsystemet mappen ligger på: størrelse, ledig plass, og enhet eller navn. På en server vises serveren og hvordan
  forbindelsen opprettes; i et arkiv vises arkivet;
- datamaskinens minne, det programmer fortsatt kan bruke, og det Navigator selv tar;
- mappens informasjonsfil, `DirInfo` eller `File_ID.DIZ`, når det finnes en.

Når det er mer enn det som får plass, flytter `Tab` tastaturet inn i panelet, slik at du kan rulle med piltastene,
`PgUp` og `PgDn`; musehjulet ruller det også. Siden [Infopanel](settings.md#infopanel) i innstillingene velger
hvilke linjer som vises.

## Mer enn én filbehandler

`Ctrl+F3` åpner et nytt filbehandlervindu. Se [Vinduer](windows.md) for å bytte mellom vinduer.

## Filmasker

Flere bokser tar en filmaske. En maske er ett eller flere mønstre atskilt med `;`, der `*` står for hvilken som
helst tekst og `?` for ett hvilket som helst tegn. Et mønster som begynner med `-`, utelater det det passer til, og
det siste mønsteret som passer til et navn, avgjør: `*;-*.bak` er alle filer unntatt sikkerhetskopier.

## Panelalternativer

`Alt+S`, eller *Panel > Paneloppsett*, bestemmer hvordan det aktive panelet lister filene sine. De samme valgene
for hvert nytt panel finnes på siden *Panelstandard* i [innstillingene](settings.md#panelstandard).

- *Sortering* velger rekkefølgen: etter navn, filtype, størrelse, tid, attributter, eier eller type, eller usortert.
  *Omvendt rekkefølge* snur den.
- *Mappestørrelse* regner ut størrelsen på hver mappe og viser den.
- *Gjeldende fil*, *Merkede filer*, *Summer* og *Ledig plass* velger linjene som vises under listen.
- *Farg filer* farger filer etter type.
- *Kjørbare først* og *Arkiver først* lister disse filene før de andre.
- *Filmaske* begrenser panelet til filene som passer til en [maske](#filmasker).

## Filter

`Alt+Del`, eller *Panel > Merking > Avansert filter*, velger hvilke filer panelet viser, etter filtypene. Boksen
lister `*` og én maske for hver filtype som finnes i mappen.

![Filter-boksen: én maske for hver filtype i mappen, to av dem merket](shots/filter.svg)

- `Space` eller `Ins` merker en maske og går til den neste. `+` merker alle, `-` ingen, og `*` snur merkingen.
- *Vis* får panelet til å vise de merkede maskene, eller den under markøren når ingen er merket.
- *Skjul* får panelet til å utelate dem.
- *Lukk* lukker boksen. Den blir stående åpen etter *Vis* og *Skjul*, slik at du kan fortsette å velge.

Velger du `*`, vises alt igjen.

## Finn fil

`Alt+F7`, eller *Fil > Søk*, søker etter filer etter navn og etter hva de inneholder.

![Finn fil-boksen: en filmaske, teksten som skal søkes etter, alternativer og omfanget](shots/find-file.svg)

- *Filmaske* er hvilke navn det skal søkes etter. Et vanlig ord uten `*` og uten punktum finner hvert navn som
  begynner med det.
- *Tekst å søke* begrenser søket til filer som inneholder teksten. La feltet stå tomt for å søke bare etter navn.

### Alternativer

- *Avansert søk* bruker også grensene som er satt med knappen *Avansert*.
- *Skill store/små* skiller store bokstaver fra små i teksten.
- *Rekursivt søk* ser også i undermappene.
- *Hele ord* hopper over tekst som er del av et lengre ord.
- *Regulært uttrykk* leser teksten som et regulært uttrykk, som søkes på tvers av linjer.

### Omfang

- *Hele disken* søker på hele disken panelet ligger på.
- *Gjeldende mappe* søker i panelets mappe.
- *Alle stasjoner* søker på alle disker.

### Resultatene

Filene som blir funnet, listes i panelet, med tittelen *Søk:* og masken. Du kan vise, redigere, kopiere og slette
dem der som alle andre filer; linjen under panelet sier hvilken mappe hver av dem ligger i. `Enter` på `..` går
tilbake til mappen du søkte fra.

### Avansert søk

Knappen *Avansert* setter grenser som gjelder mens *Avansert søk* er avmerket:

- *Dato etter* og *Dato før* begrenser filene etter når de ble endret. Datoer skrives år-måned-dag, for eksempel
  `2026-01-31`.
- *Størrelse større enn* og *Størrelse mindre enn* begrenser dem etter størrelse.
- *Type* begrenser dem til kjørbare filer, symbolske lenker, skjulte filer, skrivebeskyttede filer eller ødelagte
  lenker.

*Tøm alle* fjerner alle grenser.

### Erstatt i filer

`Alt+Shift+F7` åpner den samme boksen med én linje til, *Erstatt med*. Den finner filene på samme måte og erstatter
teksten i hver av dem.

## Lag en listefil

`Alt+L`, eller *Panel > Lag listefil*, skriver navnene på de merkede filene til en tekstfil.

![Lag listefil-boksen: listens navn, en handling for hver fil og to alternativer](shots/make-list.svg)

- *Filnavn* er filen som skal skrives. Hvis den allerede finnes, blir du spurt om den skal erstattes eller om
  listen skal føyes til på slutten.
- *Handling*, når den er fylt ut, gjør listen om til et skript: én linje per fil, med filens navn satt inn i
  teksten du oppgir. Flere linjer per fil skilles med `;`.
- *Lagre stinavn i listefilen* skriver hele stien til hver fil, ikke bare navnet.
- *Avgjør automatisk om stinavn trengs* skriver en sti bare for en fil som ikke ligger i listefilens egen mappe.

I en handling står disse for deler av hver fils navn:

| Du skriver | Det blir |
|---|---|
| `!` | Navnet uten filtype |
| `.!` | Filtypen, med punktum |
| `!\` | Filens mappe, som slutter på `/` |
| `!/` | Filens mappe, uten den siste `/` |
| `!!` | Et `!` |

En handling uten noen av disse får filens navn lagt til på slutten: `cp` blir `cp navn`.

## Merk gruppe

`Gray +` merker filene i panelet som passer til en [filmaske](#filmasker), og `Gray -` fjerner merkingen. De
finnes også som *Merk gruppe* og *Fjern merking av gruppe* i menyen *Panel*.

![Merk-boksen, med en filmaske og valget Unntatt maske](shots/select-group.svg)

*Unntatt maske* snur masken: filene den ikke passer til, blir merket eller får merkingen fjernet.

## Kolonneoppsett

`Alt+K`, eller *Panel > Sett opp kolonner*, velger hva den detaljerte visningen viser ved siden av hvert navn:
*Størrelse*, *Attributter*, *Lenker*, *Eier* og *Dato*.

![Kolonneoppsett-boksen, med Størrelse og Dato avmerket](shots/columns-setup.svg)

- *OK* viser kolonnene som er avmerket.
- *Kort* viser bare navn.
- *Full* viser alle kolonner unntatt *Lenker*.

Kolonnene et nytt panel starter med, finnes på siden [Kolonner](settings.md#kolonner) i innstillingene.

## Finn duplikater

*Panel > Finn duplikater* leter under panelets mappe etter filer med likt innhold og lister dem i panelet, slik et
søk gjør.

![Finn duplikater-boksen: en filmaske for bilder, en minste størrelse, og Søk i undermapper avmerket](shots/find-duplicates.svg)

- *Filmaske* velger hvilke filer som sammenlignes.
- *Minste størrelse* utelater mindre filer.
- *Søk i undermapper* ser også i mappene under.

Gruppene som sløser mest plass, kommer først, og filene i en gruppe blir stående sammen uansett hvordan panelet er
sortert. Ingenting blir merket: merk kopiene du ikke vil ha, og slett dem med `F8`. Symbolske lenker hoppes over,
og to harde lenker til samme fil regnes ikke som duplikater.

## Kommando i panel

`Alt+Y`, eller *Panel > Kommando i panel*, kjører en skallkommando i panelets mappe og lister filene den skriver
ut, ett filnavn per linje, som panelets liste. Den er for kommandoer som svarer på «hvilke filer?»:

![Kommando i panel-boksen med git ls-files --modified skrevet inn](shots/panelize.svg)

```sh
git ls-files -m
grep -l TODO *.py
```

En kommandolinje som begynner med `|`, gjør det samme uten boksen.

## Mappehistorikk

`Alt+BkSp`, eller *Panel > Mappehistorikk*, lister mappene panelene har vært i, den siste først. *Gå til* åpner den
under markøren i det aktive panelet, og *Slett oppføring* fjerner den fra listen.

![Mappehistorikk-boksen: sju mapper, den sist besøkte først, og knappene Gå til, Slett oppføring og Avbryt](shots/directory-history.svg)

## Å huske en mappe

*Panel > Husk for denne mappen* husker sorteringsrekkefølgen, visningen og filmasken panelet har nå, og bruker dem
hver gang et panel er i den mappen. *Også for undermappene* viser hver mappe under på samme måte, med mindre en er
husket for seg selv.

*Liste over huskede mapper* viser de huskede mappene. `Enter` går til en, og `Del` glemmer den.
