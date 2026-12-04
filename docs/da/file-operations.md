# Filhandlinger

Kopiering, flytning, linking, opdeling og kodning virker på markeringen: de markerede filer i det aktive panel, eller
filen under markøren, når intet er markeret. De fleste åbner på det andet panels mappe som det sted, resultatet skal
lægges.

## Kopiér og flyt

`F5` kopierer markeringen, og `F6` omdøber eller flytter den. Begge åbner den samme boks: en linje, der siger
hvortil, kopieringstilstandene og fire indstillinger.

![Boksen Kopiér: hvortil der skal kopieres, hvad der skal ske med filer, der allerede findes, og fire indstillinger](shots/copy.svg)

### Hvortil

Det, du skriver på linjen, afgør, hvad der sker:

| Du skriver | Hvad det betyder |
|---|---|
| En mappe, der findes, eller et navn, der ender på `/` | Filerne lægges i den mappe |
| Et navn med `*` eller `?` | Hver fil omdøbes efter den maske, der hvor den havner |
| Et andet navn, når én fil er markeret | Filens nye navn |
| Et andet navn, når flere filer er markeret | En mappe, der oprettes, og som der kopieres ind i |

En maske anvendes på navnet og endelsen hver for sig: `*.bak` giver hver fil endelsen `bak`. En maske uden punktum
dækker hele navnet, så `*` beholder hvert navn, som det er.

`F10`, eller knappen *Træ*, vælger mappen fra et træ. `Down` på linjen åbner historikken over de steder, du har
kopieret til før.

### Hvad der skal ske med filer, der allerede findes

| Tilstand | Hvad den gør |
|---|---|
| *Overskriv alle eksisterende filer* | Erstatter dem uden at spørge |
| *Tilføj til alle eksisterende filer* | Føjer hver fil til slutningen af den, der allerede findes |
| *Spørg ved overskrivning* | Spørger om hver enkelt. Svaret kan gøres gældende for alle de øvrige |
| *Spring alle eksisterende filer over* | Lader dem være og kopierer de andre |
| *Opdatér gamle filer* | Erstatter en fil kun, når den, der kopieres, er nyere |

Når der spørges, lader *Omdøb* dig give kopien et andet navn i stedet.

### Indstillinger

- *Kontrollér ledig diskplads* stopper før kopieringen, når målet har for lidt plads.
- *Behold attributter* beholder rettigheder, ejer og tider på kopierne. Det, der ikke kunne beholdes, rapporteres;
  selve kopieringen lykkes stadig.
- *Følg symlinks* kopierer det, et link peger på, ikke selve linket.
- *Slet kildefiler* sletter originalerne, når de er kopieret, hvilket gør kopieringen til en flytning.

Tilstanden og indstillingerne huskes, indtil du forlader Navigator.

### Mens den kører

Statusboksen viser hastigheden og den resterende tid. *Baggrund* sender kopieringen væk, så du kan arbejde videre: en
procentdel vises på menulinjen, og et klik på den henter boksen tilbage. Hvis kopieringen har et spørgsmål, mens den
er væk, viser procentdelen et `?` og venter på dig. *Stop* spørger, før kopieringen opgives.

Filer, der blev kopieret, mister deres markering; filer, der blev sprunget over, beholder den.

`Ctrl+Z` tager kopieringen tilbage; se [Fortryd](#fortryd).

## Opret en mappe

`F7` opretter en mappe i det aktive panel. Skriv en sti som `a/b/c` for at oprette hver mappe på vejen, eller flere
navne adskilt af `;` for at oprette flere.

![Boksen Opret mappe, med en linje til navnet](shots/make-directory.svg)

## Hurtig omdøbning

`Shift+F6`, eller *Fil > Omdøbningsværktøjer > Hurtig omdøbning*, spørger i en lille boks om det nye navn på filen
under markøren. Den omdøber én fil, hvor den er; brug `F6` for at flytte en fil eller for at omdøbe flere efter en
maske.

## Masseomdøbning

`Alt+A`, eller *Fil > Omdøbningsværktøjer > Masseomdøbning*, omdøber de markerede filer efter ét mønster. Listen i den
nederste halvdel viser hvert nyt navn, før der gøres noget, og linjen under den siger, hvad der er galt, når et navn
ikke kan bruges: et tomt navn, et navn med `/` i, to filer med samme navn eller et navn, der allerede er optaget.

![Boksen Masseomdøbning: masker, søg og erstat, indstillinger, tælleren og listen over gamle og nye navne](shots/multi-rename.svg)

Et nyt navn dannes i tre trin.

**Maskerne.** *Navnemaske* danner navnet og *Endelsesmaske* endelsen. Tekst tages, som den er, og en pladsholder i
kantede parenteser erstattes:

| Pladsholder | Står for |
|---|---|
| `[N]` | Det gamle navn uden endelse |
| `[N3]` | Dets tredje tegn |
| `[N2-5]` | Dets andet til femte tegn |
| `[N2-]` | Fra det andet tegn og frem |
| `[N2,4]` | Fire tegn fra det andet |
| `[N-3-]` | De sidste tre tegn |
| `[E]` | Den gamle endelse, afskåret på samme måder |
| `[P]` | Navnet på den mappe, filen ligger i, afskåret på samme måder |
| `[C]` | En tæller, ud fra *Tæller*, *Trin* og *Cifre* |
| `[C10+5:3]` | En tæller, der starter ved 10, går i trin på 5 og har tre cifre: 010, 015, 020 |
| `[Y]` `[M]` `[D]` `[h]` `[m]` `[s]` | Filens ændringsdato og -tid |
| `[[]` `[]]` | Et `[` og et `]` |

En tom endelsesmaske lader navnet stå uden punktum.

**Søg og erstat.** *Søg efter* og *Erstat med* virker på hele det navn, som maskerne har dannet.

- *Regulært udtryk* tager søgningen som et regulært udtryk; erstatningen kan så bruge `\1` for en gruppe.
- *Forskel på store/små* skelner mellem store og små bogstaver.
- *Kun første match* erstatter ét match i hvert navn, ikke alle.

**Store og små bogstaver.** *Uændret*, *små*, *STORE*, *Ord Med Stort* eller *Kun første*.

*Ryd op i navne* retter navne før de tre trin: bytes, der ikke er UTF-8, læses i den *Tegntabel*, du vælger,
kontroltegn bliver til `_`, og navne i samme mappe, der kun adskiller sig på store og små bogstaver, nummereres.

En fil, hvis navn kommer ud ens, lades i fred. Navne, der byttes rundt mellem filerne, `a` til `b` og `b` til `a`,
omdøbes rigtigt.

### Navne, der skal ryddes op

*Fil > Omdøbningsværktøjer > Markér dårlige navne* markerer hver fil i panelet, hvis navn *Ryd op i navne* ville
ændre: et navn, der ikke er gyldigt UTF-8, et skrevet i en nedbrudt Unicode-form, et med et kontroltegn i og navne,
der kun adskiller sig fra et andet på store og små bogstaver. `Alt+A` med *Ryd op i navne* afkrydset omdøber dem så.

## Slet

`F8`, eller `Del` med en tom kommandolinje, sletter markeringen efter at have spurgt. `Shift+F8`, `Shift+Del` eller
*Fil > Slet én fil* sletter filen under markøren, uanset hvad der er markeret.

![Boksen Slet, der spørger, om en fil skal slettes, med indstillingen Rekursiv sletning](shots/erase.svg)

- *Rekursiv sletning* sletter mapper med alt, hvad de indeholder, uden at spørge om hver enkelt.
- *Flyt til papirkurven* vises, når [papirkurven](drives.md#papirkurven) er i brug. Ikke afkrydset slettes filerne
  for altid.

Uden *Rekursiv sletning* bliver du spurgt om en mappe, der ikke er tom, og om filer, du ikke kan skrive til; hvert
spørgsmål kan besvares for alle de øvrige. Hvilke spørgsmål der overhovedet stilles, bestemmes på siden
[Bekræftelser](settings.md#bekræftelser) i indstillingerne.

En lang sletning kan sendes i baggrunden, ligesom en kopiering.

## Fortryd

`Ctrl+Z`, eller *Fil > Fortryd filhandling*, tager den sidste filhandling tilbage, og et nyt tryk den før, op til
halvtreds. Den siger, hvad den er ved at gøre, og spørger først.

| Handling | Hvad Fortryd gør |
|---|---|
| En kopiering, `F5` eller en indsætning | Fjerner det, kopieringen lavede, men kun de filer, intet har ændret siden: til papirkurven på disken, for altid andre steder |
| En flytning, `F6` eller klip og indsæt | Flytter filerne tilbage |
| En omdøbning, `F6`, `Alt+F6`, `Shift+F6` eller `Alt+A` | Giver de gamle navne tilbage |
| Sletning til [papirkurven](drives.md#papirkurven) | Genopretter filerne fra papirkurven |
| `F7`s nye mappe | Fjerner den, hvis den stadig er tom |

En fil, som en kopiering eller en flytning erstattede, er væk for altid, og spørgsmålet siger, hvor mange der var.
Sletning for altid, attributter og links kan ikke tages tilbage, og det kan en kopiering eller flytning ind i eller
ud af et arkiv heller ikke. Listen over handlinger holder, til Navigator afsluttes, og deles af alle vinduer med
filhåndtering. Mens kommandolinjen har tekst i sig, overlades `Ctrl+Z` til kommandolinjen.

## Filattributter

`Alt+E` ændrer markeringens attributter. Kun det, du ændrer, anvendes, så filer, der er forskellige på andre måder,
beholder deres forskelle. *Rekursivt* anvender ændringen på alt inde i mapperne også.

![Boksen Filattributter på siden Tilstand: rettighedsbittene, oktaltilstanden, brugeren, gruppen og datoen](shots/file-attributes.svg)

- *Tilstand* har rettighederne: et gitter med læse, skrive og køre for ejeren, gruppen og andre, det samme som et
  oktaltal, ejeren og gruppen samt dato og tid. I gitteret afkrydser `R`, `W` og `X` en hel række.
- *ACL* viser adgangskontrolposterne ud over tilstanden og tilføjer, redigerer og fjerner dem.
- *Xattrs* viser de udvidede attributter.
- *Flag* har filsystemets flag, såsom uforanderlig og kun tilføjelse.

Et felt, der viser `?`, betyder, at filerne er forskellige dér; lad det være for at beholde hver fil, som den er.

### ACL-poster

*Tilføj* og *Redigér* på siden *ACL* åbner én post. *Type* siger, om den navngiver en bruger eller en gruppe,
*Navn* vælger hvilken, og *Rettigheder* er *Læse*, *Skrive* og *Køre*. *Standard, arves af nye filer* gør den til en
standardpost for en mappe: det, der oprettes i mappen, arver den.

### Udvidede attributter

*Tilføj* og *Redigér* på siden *Xattrs* åbner én attribut, dens *Navn* og dens *Værdi*. En værdi er tekst, eller `0x`
efterfulgt af hex-cifre, eller `0s` efterfulgt af base64. Anførselstegn om en værdi holder den som tekst.

## Links

`Shift+F5` opretter links til markeringen i den mappe, du angiver.

![Boksen Opret link: hvor linket havner, symbolsk eller hårdt og indstillingen Relativt link](shots/links.svg)

- *Symbolsk link* opretter en lille fil, der indeholder originalens sti. Det kan pege på en mappe og på en anden
  disk.
- *Hardt link* giver en fil et andet navn. Det virker kun for filer og kun på samme filsystem.
- *Relativt link* skriver stien relativt til linket, så linket og originalen kan flyttes sammen. Det gælder kun
  symbolske links.

*Fil > Links* kan mere: redigere, hvor et link peger hen, gøre links relative eller absolutte, markere ødelagte links
og vise hvert navn, en fil med hårde links har.

### Ændring af, hvor links peger hen

*Fil > Links > Redigér linkmål* ændrer de valgte symbolske links.

- Med ét link valgt indeholder en linje dets mål, så du kan redigere det. *Relativt link* skriver det nye mål
  relativt til linket.
- Med flere ændrer *Søg efter* og *Erstat med* den samme del af hvert mål, hvilket er det, et træ, der er flyttet,
  har brug for.

*Gør relativ* og *Gør absolut* omskriver hvert valgt links mål den anden vej og når den samme fil. *Markér ødelagte
links* markerer hvert link i panelet, der peger ingen steder: dem, der er markeret med `!` i listen, når den ikke
viser ikoner.

### Hvert navn på en fil

En fil med hårde links har flere navne, måske i forskellige mapper. *Fil > Links > Vis harde links* finder hvert navn,
filen under markøren har på sit filsystem, og viser dem i panelet, ligesom [Find fil](panels.md#søg-efter-filer) viser det,
den fandt; `Enter` på `..` går tilbage. Mapper, du ikke må læse, springes over, så der kan findes færre navne, end
filen har. Kolonnen *Links* i den detaljerede visning viser, hvor mange navne en fil har.

## Opdel og saml

*Fil > Opdel/saml* virker på filen under markøren, og filens navn afgør, hvilken af de to den gør.

### Opdeling

Hver almindelig fil opdeles i dele med navnene `NAME.001`, `NAME.002` og så videre, i den mappe, du angiver.

![Boksen Opdel fil: hvor delene havner, en dels størrelse og indstillingen med kontrolsumfil](shots/split.svg)

- *Delstørrelse* er hver dels størrelse: et antal bytes eller et tal efterfulgt af `K`, `M` eller `G`, såsom `100M`
  eller `1.44M`.
- *Skriv kontrolsumfil (.crc)* skriver også `NAME.crc`, som indeholder filens navn, størrelse og kontrolsum. Med den
  kan den samlede fil kontrolleres.

En fil, der ikke er større end én del, opdeles ikke. Total Commander, Double Commander og 7-Zip kan samle disse dele.

### Samling

På en del (`NAME.001`) eller på `NAME.crc` i et sæt samler kommandoen filen igen i den mappe, du angiver. Den læser
delene i rækkefølge, indtil en mangler. Med en `.crc`-fil kontrollerer den også resultatet; hvis kontrolsummen ikke
passer, beholdes filen, og du får besked.

## UU-kodning og -afkodning

UU-kodning gør enhver fil til almindelig tekst, der kan sendes, hvor kun tekst er tilladt.

### Kodning

`Ctrl+F7` koder filen under markøren til `NAME.uue`. En stor fil skrives i afsnit, én fil hver.

![Boksen UU-kodning: filen, der skrives, præfikserne, kontrolniveauet, linjer pr. afsnit og linjeslutningerne](shots/uu-encode.svg)

- *Præfikser* tilføjer linjer før dataene: filens dato og tid, den brugte tegntabel og statistik.
- *Kontrolniveau* tilføjer kontrolsummer, så skader kan findes ved afkodning: ingen, for hele filen, for hvert afsnit,
  for hver linje eller den 64-bit'e.
- *Linjer pr. afsnit* er, hvor mange linjer data der kommer i ét afsnit.
- *Målfilformat* vælger, hvordan linjer ender: som på DOS eller som på UNIX.

### Afkodning

`Ctrl+F8` afkoder filen under markøren til den mappe, du angiver. Én fil kan indeholde flere kodede filer og deres
afsnit i vilkårlig rækkefølge.

- *Kontrollér eksisterende filer* spørger, før en fil, der allerede findes, erstattes.
- *Vis fejlmeddelelser* viser hver fejl, der findes i dataene.
- *Gem ødelagte filer* skriver en fil, selv når dens data var beskadiget.

## Kontrolsummer

En kontrolsumliste indeholder en digest af hver fil, så filerne senere kan kontrolleres for skade eller ændring.

![Boksen Beregn kontrolsummer: fem algoritmer, én liste eller en liste pr. fil og listens navn](shots/checksums.svg)

*Fil > Kodning > Kontrolsummer > Beregn* hasher de markerede filer og alt inde i en markeret mappe.

- *Algoritme* er *MD5*, *SHA-1*, *SHA-256*, *SHA-512* eller *BLAKE2b*.
- *Én liste for alle filer* skriver én liste, med navn på linjen *Listefil*. *Hver fil sin egen liste* skriver en
  liste ved siden af hver fil.

*Verificér* læser de markerede lister eller listen under markøren, hasher de filer, de nævner, igen og rapporterer,
hvor mange der passede. Filer, der ikke passede, eller som mangler, vises under *Problemer*.

Listerne er dem, `md5sum`, `sha256sum` og deres slægtninge skriver og kontrollerer, så hver side kan verificere den
andens. En lists algoritme kendes på dens navn, såsom `.sha256sum`, `.sha256` eller `SHA256SUMS`, og ellers på
længden af dens digests.

## Kryptering

*Fil > Kodning > Kryptering* krypterer og dekrypterer filer med GnuPG (`gpg`) eller `age`. Et program, der ikke er
installeret, er nedtonet.

![Boksen Kryptér filer: programmet, en adgangsfrase eller modtagernes nøgler og to indstillinger](shots/encryption.svg)

*Kryptér* virker på de markerede filer og alt inde i en markeret mappe. Hver fil skrives ved siden af sig selv som
`NAME.gpg` eller `NAME.age`.

- *Program* er *GnuPG (gpg)* eller *age*.
- *Kryptér til* en *Adgangsfrase*, skrevet to gange, eller til *Modtagernes nøgler*. Modtagere adskilles med
  mellemrum: nøgle-id'er eller fingeraftryk for gpg, nøgler eller filer med nøgler for age. *Nøgler...* vælger blandt
  gpg's nøgler.
- *ASCII-armor* skriver de krypterede filer som tekst; gpg kalder dem `NAME.asc`.
- *Slet originaler* fjerner hver fil, når dens krypterede kopi er skrevet.

*Dekryptér* virker på de markerede krypterede filer eller den under markøren og skriver hver tilbage ved siden af sig
selv under dens navn uden endelsen. En adgangsfrase spørges der kun om, når en fil har brug for en, og én gang for
dem alle.

## Konvertér tekst

*Fil > Kodning > Konvertér tekst* omskriver de markerede tekstfiler eller den under markøren i en anden kodning eller
med andre linjeslutninger. Hver fil ændres på stedet.

![Boksen Konvertér tekstfiler: kodningen, der skrives, hvordan andre filer læses, og linjeslutningerne](shots/convert-text.svg)

- *Kodning* er den kodning, filerne skrives i.
- *Læs ikke-UTF-8 som* er den kodning, der antages for en fil, der ikke er UTF-8 og ikke har nogen byte order mark.
  Hvis der ikke er valgt nogen, lades en sådan fil i fred.
- *Linjeslut*: *Behold hver linjes*, *LF (Unix)*, *CRLF (DOS, Windows)* eller *CR (klassisk Mac)*.
- *Behold filtider* giver hver omskrevet fil den tid, den havde.

En fil, der ser binær ud, en, hvis tekst den valgte kodning ikke kan skrive, og en meget stor fil lades i fred, og du
får at vide hvorfor. En fil, der ville komme ud uændret, skrives ikke.

## Åbn med

*Fil > Åbn med* åbner filen under markøren i et af skrivebordets programmer, valgt fra en liste over dem, der
håndterer dens type, det sædvanlige først.

- *Andre programmer* viser hvert andet installeret program.
- *Sæt som standard* vælger det program, typen åbnes i fra nu af, og åbner intet.
- *Kommando...* beder om en kommandolinje af din egen. `!.!` i den står for filen; uden den kommer filens navn til
  sidst. Kommandoen kører i konsollen, og hver endelse holder en historik over de brugte kommandoer.

Den kræver skrivebordets `gio` eller KDE's værktøjer; se *Skrivebordsintegration* på siden
[Kommunikation](settings.md#kommunikation) i indstillingerne. En fil på en server hentes først. Det, et program
ændrer, sendes ikke tilbage; det, en *Kommando...* ændrer, gør, når kommandoen er slut.

`Enter` på en fil, som intet punkt i `extensions.ini` tager, åbner den også i skrivebordets program, mens *Andre
filer til skrivebordet* er afkrydset på siden [Filpaneler](settings.md#filpaneler).

## Udskriv

`Ctrl+F9`, eller *Fil > Udskriv*, udskriver de markerede filer efter at have spurgt. De sendes til systemets printer
gennem `lp`, eller `lpr`, hvor der ikke er nogen `lp`, som udskriver på `$PRINTER` eller standardprinteren. Mapper
springes over, og hver fil afmarkeres, når den er sendt til printeren. Editoren udskriver sin tekst med `F8`.
