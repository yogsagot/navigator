# Filhandlinger

Kopiering, flytting, lenking, deling og koding virker på utvalget: de merkede filene i det aktive panelet, eller
filen under markøren når ingenting er merket. De fleste åpner med det andre panelets mappe som stedet resultatet
skal legges.

## Kopier og flytt

`F5` kopierer utvalget og `F6` gir nytt navn eller flytter det. Begge åpner samme boks: en linje som sier hvor det
skal, kopieringsmodusene og fire valg.

![Boksen Kopier: hvor det skal kopieres, hva som skal gjøres med filer som allerede finnes, og fire valg](shots/copy.svg)

### Hvor

Det du skriver på linjen, avgjør hva som skjer:

| Du skriver | Hva det betyr |
|---|---|
| En mappe som finnes, eller et navn som ender på `/` | Filene havner i den mappen |
| Et navn med `*` eller `?` | Hver fil får nytt navn etter masken, der den havner |
| Et hvilket som helst annet navn, med én fil valgt | Filens nye navn |
| Et hvilket som helst annet navn, med flere filer valgt | En mappe som opprettes og kopieres inn i |

En maske brukes på navnet og endelsen hver for seg: `*.bak` gir hver fil endelsen `bak`. En maske uten punktum
dekker hele navnet, så `*` beholder hvert navn som det er.

`F10`, eller knappen *Tre*, velger mappen fra et tre. `Down` på linjen åpner historikken over stedene du har
kopiert til før.

### Hva som skal gjøres med filer som allerede finnes

| Modus | Hva den gjør |
|---|---|
| *Overskriv alle eksisterende filer* | Erstatter dem uten å spørre |
| *Tilføy alle eksisterende filer* | Legger hver fil til på slutten av den som allerede finnes |
| *Spør ved overskriving* | Spør for hver enkelt. Svaret kan gjøres gjeldende for alle de andre |
| *Hopp over alle eksisterende filer* | Lar dem være og kopierer de andre |
| *Oppdater gamle filer* | Erstatter en fil bare når den som kopieres, er nyere |

Når den spør, lar *Nytt navn* deg gi kopien et annet navn i stedet.

### Valg

- *Kontroller ledig diskplass* stopper før kopieringen når målet har for lite plass.
- *Behold attributter* beholder rettigheter, eier og tider på kopiene. Det som ikke kunne beholdes, rapporteres;
  selve kopieringen lykkes likevel.
- *Følg symlenker* kopierer det en lenke peker på, ikke selve lenken.
- *Slett kilder* sletter originalene når de er kopiert, noe som gjør kopieringen til en flytting.

Modusen og valgene huskes til du forlater Navigator.

### Mens den kjører

Fremdriftsboksen viser farten og gjenstående tid. *Bakgrunn* sender kopieringen bort så du kan fortsette å arbeide:
en prosentandel vises på menylinjen, og et klikk på den henter boksen tilbake. Hvis kopieringen har et spørsmål mens
den er borte, viser prosentandelen et `?` og venter på deg. *Stopp* spør før kopieringen oppgis.

Filer som ble kopiert, mister merkingen; filer som ble hoppet over, beholder den.

`Ctrl+Z` tar kopieringen tilbake; se [Angre](#angre).

## Opprett en mappe

`F7` oppretter en mappe i det aktive panelet. Skriv en sti som `a/b/c` for å opprette hver mappe på veien, eller
flere navn skilt med `;` for å opprette flere.

![Boksen Opprett mappe, med en linje for navnet](shots/make-directory.svg)

## Raskt nytt navn

`Shift+F6`, eller *Fil > Navneverktøy > Raskt nytt navn*, spør i en liten boks om nytt navn på filen under markøren.
Den gir nytt navn til én fil der den er; for å flytte en fil, eller for å gi flere nytt navn etter en maske, bruk
`F6`.

## Masseomdøping

`Alt+A`, eller *Fil > Navneverktøy > Masseomdøping*, gir de merkede filene nye navn etter ett mønster. Listen i den
nedre halvdelen viser hvert nytt navn før noe er gjort, og linjen under den sier hva som er galt når et navn ikke
kan brukes: et tomt navn, et navn med `/` i, to filer som får samme navn, eller et navn som allerede er tatt.

![Boksen Masseomdøping: maskene, søk og erstatt, valg, telleren og listen over gamle og nye navn](shots/multi-rename.svg)

Et nytt navn lages i tre trinn.

**Maskene.** *Navnemaske* bygger navnet og *Endelsesmaske* endelsen. Tekst tas som den er, og en plassholder i
hakeparenteser erstattes:

| Plassholder | Står for |
|---|---|
| `[N]` | Det gamle navnet uten endelse |
| `[N3]` | Dets tredje tegn |
| `[N2-5]` | Dets andre til femte tegn |
| `[N2-]` | Fra det andre tegnet og ut |
| `[N2,4]` | Fire tegn fra det andre |
| `[N-3-]` | De tre siste tegnene |
| `[E]` | Den gamle endelsen, kuttet på samme måter |
| `[P]` | Navnet på mappen filen ligger i, kuttet på samme måter |
| `[C]` | En teller, fra *Teller*, *Trinn* og *Sifre* |
| `[C10+5:3]` | En teller som starter på 10, går i trinn på 5 og har tre sifre: 010, 015, 020 |
| `[Y]` `[M]` `[D]` `[h]` `[m]` `[s]` | Filens endringsdato og -tid |
| `[[]` `[]]` | En `[` og en `]` |

En tom endelsesmaske lar navnet stå uten punktum.

**Søk og erstatt.** *Søk etter* og *Erstatt med* virker på hele navnet maskene laget.

- *Regulært uttrykk* tar søket som et regulært uttrykk; erstatningen kan da bruke `\1` for en gruppe.
- *Skill store/små* skiller store bokstaver fra små.
- *Bare første treff* erstatter ett treff i hvert navn, ikke alle.

**Store og små bokstaver.** *Uendret*, *små*, *STORE*, *Ord Med Stor* eller *Bare første*.

*Rydd opp i navn* reparerer navn før de tre trinnene: byte som ikke er UTF-8 leses i *Tegntabell* du velger,
kontrolltegn blir til `_`, og navn i én mappe som bare skiller seg i store og små bokstaver, nummereres.

En fil hvis navn blir det samme, lates være. Navn som bytter plass mellom filene, `a` til `b` og `b` til `a`, får
riktig nytt navn.

### Navn som trenger opprydding

*Fil > Navneverktøy > Merk dårlige navn* merker hver fil i panelet hvis navn *Rydd opp i navn* ville endret: et
navn som ikke er gyldig UTF-8, et skrevet i en dekomponert Unicode-form, et med et kontrolltegn i, og navn som bare
skiller seg fra et annet i store og små bokstaver. `Alt+A` med *Rydd opp i navn* avkrysset gir dem så nytt navn.

## Slett

`F8`, eller `Del` med tom kommandolinje, sletter utvalget etter å ha spurt. `Shift+F8`, `Shift+Del` eller *Fil >
Slett én fil* sletter filen under markøren uansett hva som er merket.

![Boksen Slett som spør om en fil skal slettes, med valget Rekursiv sletting](shots/erase.svg)

- *Rekursiv sletting* sletter mapper med alt i dem uten å spørre om hver enkelt.
- *Flytt til papirkurven* vises når [Papirkurven](drives.md#papirkurven) er i bruk. Uten avmerking slettes filene for
  godt.

Uten *Rekursiv sletting* blir du spurt om en mappe som ikke er tom, og om filer du ikke kan skrive til; hvert
spørsmål kan besvares for alle de andre. Hvilke spørsmål som stilles i det hele tatt, bestemmes på siden
[Bekreftelser](settings.md#bekreftelser) i innstillingene.

En lang sletting kan sendes til bakgrunnen, slik en kopiering kan.

## Angre

`Ctrl+Z`, eller *Fil > Angre filhandling*, tar tilbake den siste filhandlingen, og et nytt trykk den før, opptil
femti. Den sier hva den er i ferd med å gjøre og spør først.

| Handling | Hva Angre gjør |
|---|---|
| En kopiering, `F5` eller en innliming | Fjerner det kopieringen laget, men bare filene ingenting har endret siden: til papirkurven på disken, for godt andre steder |
| En flytting, `F6` eller klipp ut og lim inn | Flytter filene tilbake |
| Et nytt navn, `F6`, `Alt+F6`, `Shift+F6` eller `Alt+A` | Gir de gamle navnene tilbake |
| Sletting til [Papirkurven](drives.md#papirkurven) | Gjenoppretter filene fra papirkurven |
| `F7`s nye mappe | Fjerner den, hvis den fortsatt er tom |

En fil en kopiering eller flytting erstattet, er borte for godt, og spørsmålet sier hvor mange det var. Sletting for
godt, attributter og lenker kan ikke tas tilbake, og det kan heller ikke en kopiering eller flytting inn i eller ut
av et arkiv. Listen over handlinger varer til Navigator avsluttes og deles av alle filbehandlervinduer. Mens
kommandolinjen har tekst i seg, overlates `Ctrl+Z` til kommandolinjen.

## Filattributter

`Alt+E` endrer attributtene til utvalget. Bare det du endrer, brukes, så filer som er ulike på andre måter, beholder
forskjellene sine. *Rekursivt* bruker endringen på alt inni mappene også.

![Boksen Filattributter på siden Modus: rettighetsbitene, oktal modus, brukeren, gruppen og datoen](shots/file-attributes.svg)

- *Modus* har rettighetene: et rutenett med lese, skrive og kjøre for eieren, gruppen og andre, det samme som et
  oktalt tall, eieren og gruppen, og dato og klokkeslett. I rutenettet krysser `R`, `W` og `X` av en hel rad.
- *ACL* lister tilgangskontrollinnslagene utover modusen, og legger til, redigerer og fjerner dem.
- *Xattrs* lister de utvidede attributtene.
- *Flagg* har filsystemets flagg, for eksempel uforanderlig og bare-tilføying.

En boks som viser `?`, betyr at filene er ulike der; la den være for å beholde hver fil som den er.

### ACL-innslag

*Legg til* og *Rediger* på siden *ACL* åpner ett innslag. *Type* sier om det gjelder en bruker eller en gruppe,
*Navn* velger hvilken, og *Rettigheter* er *Lese*, *Skrive* og *Kjøre*. *Standard, arves av nye filer* gjør det til
et standardinnslag for en mappe: det som opprettes inni mappen, arver det.

### Utvidede attributter

*Legg til* og *Rediger* på siden *Xattrs* åpner ett attributt, med *Navn* og *Verdi*. En verdi er tekst, eller `0x`
etterfulgt av heksadesimale sifre, eller `0s` etterfulgt av base64. Anførselstegn rundt en verdi holder den som tekst.

## Lenker

`Shift+F5` lager lenker til utvalget i mappen du oppgir.

![Boksen Opprett lenke: hvor lenken havner, symbolsk eller hard, og valget Relativ lenke](shots/links.svg)

- *Symbolsk lenke* lager en liten fil som inneholder stien til originalen. Den kan peke til en mappe, og til en
  annen disk.
- *Hard lenke* gir en fil et andre navn. Den virker bare for filer, og bare på samme filsystem.
- *Relativ lenke* skriver stien relativt til lenken, så lenken og originalen kan flyttes sammen. Den gjelder bare
  symbolske lenker.

*Fil > Lenker* har mer: å redigere hvor en lenke peker, å gjøre lenker relative eller absolutte, å merke brutte
lenker, og å vise hvert navn en hardt lenket fil har.

### Å endre hvor lenker peker

*Fil > Lenker > Rediger lenkemål* endrer de valgte symbolske lenkene.

- Med én lenke valgt holder en linje målet dets, som du kan redigere. *Relativ lenke* skriver det nye målet
  relativt til lenken.
- Med flere endrer *Søk etter* og *Erstatt med* den samme delen av hvert mål, noe et tre som er flyttet, trenger.

*Gjør relativ* og *Gjør absolutt* skriver om hver valgt lenkes mål på den andre måten, så det når den samme filen.
*Merk brutte lenker* merker hver lenke i panelet som ikke peker noe sted: de som er merket med `!` i listen når den
ikke viser ikoner.

### Hvert navn en fil har

En fil med harde lenker har flere navn, kanskje i ulike mapper. *Fil > Lenker > Vis harde lenker* finner hvert navn
filen under markøren har på filsystemet sitt, og lister dem i panelet, slik [Finn fil](panels.md#finn-fil) lister
det den fant; `Enter` på `..` går tilbake. Mapper du ikke har lov til å lese, hoppes over, så det kan bli funnet
færre navn enn filen har. Kolonnen *Lenker* i den detaljerte visningen viser hvor mange navn en fil har.

## Del opp og sett sammen

*Fil > Del opp/sett sammen* virker på filen under markøren, og filens navn avgjør hvilken av de to den gjør.

### Deling

En hvilken som helst vanlig fil deles i deler med navn som `NAVN.001`, `NAVN.002` og så videre, i mappen du oppgir.

![Boksen Del opp fil: hvor delene havner, størrelsen på en del og valget om kontrollsumfil](shots/split.svg)

- *Delstørrelse* er størrelsen på hver del: et antall byte, eller et tall etterfulgt av `K`, `M` eller `G`, for
  eksempel `100M` eller `1.44M`.
- *Skriv kontrollsumfil (.crc)* skriver også `NAVN.crc`, som inneholder filens navn, størrelse og kontrollsum. Med
  den kan den sammensatte filen kontrolleres.

En fil som ikke er større enn én del, deles ikke. Total Commander, Double Commander og 7-Zip kan sette sammen disse
delene.

### Sammensetting

På en del (`NAVN.001`) eller på `NAVN.crc` i et sett setter kommandoen filen sammen igjen i mappen du oppgir. Den
leser delene i rekkefølge til én mangler. Med en `.crc`-fil kontrollerer den også resultatet; stemmer ikke
kontrollsummen, beholdes filen og du får beskjed.

## UU-koding og -dekoding

UU-koding gjør en hvilken som helst fil om til ren tekst som kan sendes dit bare tekst er tillatt.

### Koding

`Ctrl+F7` koder filen under markøren til `NAVN.uue`. En stor fil skrives i deler, én fil hver.

![Boksen UU-koding: filen som skal skrives, prefiksene, kontrollnivået, linjer per del og linjeslutt](shots/uu-encode.svg)

- *Prefikser* legger til linjer før dataene: filens dato og klokkeslett, tegntabellen som er brukt, og statistikk.
- *Kontrollnivå* legger til kontrollsummer slik at skade kan oppdages ved dekoding: ingen, for hele filen, for hver
  del, for hver linje, eller den 64-bits.
- *Linjer per del* er hvor mange linjer med data som går i én del.
- *Målfilformat* velger hvordan linjer ender: som på DOS, eller som på UNIX.

### Dekoding

`Ctrl+F8` dekoder filen under markøren til mappen du oppgir. Én fil kan inneholde flere kodede filer og deres deler i
en hvilken som helst rekkefølge.

- *Kontroller eksisterende filer* spør før en fil som allerede finnes, erstattes.
- *Vis feilmeldinger* viser hver feil som finnes i dataene.
- *Lagre ødelagte filer* skriver en fil selv når dataene var skadet.

## Kontrollsummer

En kontrollsumliste inneholder en sjekksum for hver fil, slik at filene senere kan kontrolleres for skade eller
endring.

![Boksen Beregn kontrollsummer: fem algoritmer, én liste eller en liste per fil, og listens navn](shots/checksums.svg)

*Fil > Koding > Kontrollsummer > Beregn* beregner sjekksummer for de merkede filene, og alt inni en merket mappe.

- *Algoritme* er *MD5*, *SHA-1*, *SHA-256*, *SHA-512* eller *BLAKE2b*.
- *Én liste for alle filer* skriver én liste, navngitt på linjen *Listefil*. *Hver fil sin egen liste* skriver en liste
  ved siden av hver fil.

*Verifiser* leser de merkede listene, eller listen under markøren, beregner sjekksummene for filene de nevner på
nytt og rapporterer hvor mange som stemte. Filer som ikke stemte, eller mangler, listes under *Problemer*.

Listene er de `md5sum`, `sha256sum` og deres slektninger skriver og kontrollerer, så hver side kan verifisere den
andres. En listes algoritme avgjøres av navnet, for eksempel `.sha256sum`, `.sha256` eller `SHA256SUMS`, og ellers av
lengden på sjekksummene.

## Kryptering

*Fil > Koding > Kryptering* krypterer og dekrypterer filer med GnuPG (`gpg`) eller `age`. Et program som ikke er
installert, er nedtonet.

![Boksen Krypter filer: programmet, en passfrase eller mottakernes nøkler, og to valg](shots/encryption.svg)

*Krypter* virker på de merkede filene, og alt inni en merket mappe. Hver fil skrives ved siden av seg selv som
`NAVN.gpg` eller `NAVN.age`.

- *Program* er *GnuPG (gpg)* eller *age*.
- *Krypter til* en *Passfrase*, skrevet to ganger, eller til *Mottakernes nøkler*. Mottakere skilles med mellomrom:
  nøkkel-ID-er eller fingeravtrykk for gpg, nøkler eller filer med nøkler for age. *Nøkler* velger blant gpgs nøkler.
- *ASCII-armor* skriver de krypterte filene som tekst; gpg gir dem navnet `NAVN.asc`.
- *Slett originaler* fjerner hver fil når den krypterte kopien er skrevet.

*Dekrypter* virker på de merkede krypterte filene, eller den under markøren, og skriver hver tilbake ved siden av
seg selv under navnet uten endelsen. En passfrase spørres det bare om når en fil trenger en, og én gang for alle.

## Konverter tekst

*Fil > Koding > Konverter tekst* skriver om de merkede tekstfilene, eller den under markøren, i en annen koding
eller med andre linjeslutt. Hver fil endres på stedet.

![Boksen Konverter tekstfiler: kodingen det skal skrives i, hvordan andre filer leses, og linjeslutt](shots/convert-text.svg)

- *Koding* er kodingen filene skrives i.
- *Les ikke-UTF-8 som* er kodingen som antas for en fil som ikke er UTF-8 og ikke har byte-rekkefølgemerke. Er ingen
  valgt, lates en slik fil være.
- *Linjeslutt*: *Behold hver linjes*, *LF (Unix)*, *CRLF (DOS, Windows)* eller *CR (klassisk Mac)*.
- *Behold filtider* gir hver omskrevne fil tiden den hadde.

En fil som ser binær ut, en hvis tekst den valgte kodingen ikke kan skrive, og en svært stor fil lates være, og du
får vite hvorfor. En fil som ville blitt uendret, skrives ikke.

## Åpne med

*Fil > Åpne med* åpner filen under markøren i et av skrivebordets programmer, valgt fra en liste over dem som
håndterer typen, det vanlige først.

- *Andre programmer* lister hvert annet installert program.
- *Sett som standard* velger programmet typen åpnes i fra nå av, og åpner ingenting.
- *Kommando* ber om en egen kommandolinje. `!.!` i den står for filen; uten det havner filens navn til slutt.
  Kommandoen kjører i konsollen, og hver endelse husker en historikk over kommandoene som er brukt.

Det trenger skrivebordets `gio` eller KDEs verktøy; se *Skrivebordsintegrasjon* på siden
[Kommunikasjon](settings.md#kommunikasjon) i innstillingene. En fil på en tjener hentes først. Det et program
endrer, sendes ikke tilbake; det en *Kommando* endrer, sendes når kommandoen er ferdig.

`Enter` på en fil som ingen oppføring i `extensions.ini` tar, åpner den også i skrivebordets program, så lenge
*Andre filer til skrivebordet* er avmerket på siden [Filpaneler](settings.md#filpaneler).

## Skriv ut

`Ctrl+F9`, eller *Fil > Skriv ut*, skriver ut de valgte filene etter å ha spurt. De går til systemets skriver
gjennom `lp`, eller `lpr` der det ikke finnes `lp`, som skriver på `$PRINTER` eller standardskriveren. Mapper
hoppes over, og hver fil får merkingen fjernet når den har gått til skriveren. Redigereren skriver ut teksten sin
med `F8`.
