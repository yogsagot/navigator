# Redigereren

`F4` åpner filen under markøren i redigereren. Hver kommando står også i menyen *Redigerer*, som er på menylinjen mens
en redigerer er åpen.

![Redigereren på en Python-fil: teksten farget, og linje, kolonne, linjeskift og koding på den nederste rammen](shots/editor.svg)

## Taster

| Tast | Hva den gjør |
|---|---|
| `F2` | Lagre |
| `Shift+F2` | Lagre under et annet navn |
| `Ctrl+F4` | Lukk redigereren; den spør først hvis teksten er endret |
| `Alt+Backspace` | Angre |
| `Alt+Shift+Backspace` | Gjør om |
| `Ctrl+Y` | Slett linjen |
| `Ctrl+Backspace` | Slett ordet til venstre |
| `Ctrl+N` | Sett inn en linje |
| `F7`, `Ctrl+F7` | [Søk og erstatt](#søk-og-erstatt) |
| `Alt+G` | [Gå til en linje](#gå-til-en-linje) |
| `Alt+PgUp` | Vis filene som er redigert tidligere |

## Åpne en fil

| Tast eller valg | Hva den åpner |
|---|---|
| `F4` | Filen under markøren |
| `Alt+F4`, `Ctrl+K`, *Fil > Rediger > Annen redigerer* | Filen under markøren i den andre redigereren: se nedenfor |
| `Shift+F4`, *Fil > Rediger > Rediger ny fil* | En fil du navngir i en [filboks](dialogs.md#å-velge-en-fil). Et navn som ikke finnes ennå, opprettes når du lagrer |
| *Fil > Rediger > Åpne...* | En fil du velger i en filboks, uten at filbehandleren trengs. Et navn som ikke finnes ennå, opprettes når du lagrer |
| `Alt+PgUp` | En fil fra listen over filer som er redigert tidligere |

`F4` bruker Navigators redigerer, og *Annen redigerer* et annet program: det `editors.ini` navngir for filen
([filtilknytninger](user-menu.md#filtilknytninger)), ellers en liste over redigerere installert i terminalen, som
`vim` eller `nano`, der den du velger kjører i et vindu for seg. Med *Intern redigerer* avmerket av på siden
[System](settings.md#system) i innstillingene bytter de to tastene plass: `F4` kjører programmet fra `editors.ini`,
ellers `$EDITOR`, og *Annen redigerer* bruker Navigators redigerer. `Ctrl+K` finnes fordi mange vindusbehandlere
lukker terminalen på `Alt+F4`.

`F4` på en mappe åpner dens [filattributter](file-operations.md#filattributter).

En fil som er redigert tidligere, åpnes der du forlot den.

## Blokker og utklippstavlen

Hold nede `Shift` mens du flytter markøren, eller dra med musen, for å merke en blokk.

| Tast | Hva den gjør |
|---|---|
| `Ctrl+Ins`, `Ctrl+C` | Kopier blokken |
| `Shift+Del`, `Ctrl+X` | Klipp ut blokken |
| `Shift+Ins`, `Ctrl+V` | Lim inn |
| `Ctrl+Del` | Slett blokken |
| `Alt+Shift+I`, `Alt+Shift+O` | Rykk blokken inn og ut |
| `Alt+Shift+U`, `Alt+Shift+L` | Gjør blokken til store bokstaver, små bokstaver |
| `Alt+T` | Sorter blokkens linjer |
| `Alt+H` | Skjul eller vis blokken |

[Kopiering og liming](clipboard.md) forklarer hvilke av tastene for kopiering og liming som virker i hvilken terminal.

Undermenyen *Alternativer* bytter dette vinduets oppførsel, som automatisk innrykk, linjenumre og syntaksfremheving.
Hva en ny redigerer starter med, settes på siden [Redigering/visning](settings.md#redigeringvisning) i innstillingene.

## Søk og erstatt

`F7` søker etter tekst og `Ctrl+F7` erstatter den. `Shift+F7` gjentar det siste søket, erstatningen medregnet.

Boksen åpnes med et gjett på hva du leter etter: den merkede teksten hvis den står på én linje, ellers ordet under
markøren.

![Redigererens Erstatt-boks: teksten som skal søkes, den nye teksten, alternativer, retning, område og start](shots/editor-replace.svg)

- *Tekst å søke* er teksten det skal letes etter. `Down` på linjen åpner historikken over tidligere søk.
- *Ny tekst*, ved erstatning, er det som skal settes inn i stedet.

### Alternativer

- *Skill store/små* skiller store bokstaver fra små.
- *Kun hele ord* hopper over et treff som er en del av et lengre ord.
- *Spør ved erstatning* spør før hver erstatning: *Ja*, *Nei*, *Alle* for denne og alle senere, eller *Avbryt*.

### Hvor det skal letes

- *Retning*: *Fremover* mot slutten av teksten, eller *Bakover* mot starten.
- *Område*: *Global* søker i hele teksten, *Merket tekst* bare i den merkede blokken.
- *Start*: *Hele området* starter i begynnelsen av området, *Fra markøren* ved markøren.

### Erstatte

*OK* erstatter det første treffet. *Erstatt alle* erstatter hvert eneste, og sier hvor mange som ble erstattet. Hver
erstatning kan angres for seg.

### Søkelinjen

`Ctrl+F` og `Ctrl+R` åpner en linje inni redigeringsvinduet i stedet for en boks. Den søker mens du skriver, lyser opp
hvert treff på skjermen, og kan søke med regulært uttrykk.

## Gå til en linje

![Boksen Gå til linje med 120, tallet som sist ble tastet, i linjen sin](shots/go-to-line.svg)

`Alt+G` spør etter et linjenummer og setter markøren på den linjen. Linjer telles fra 1. Boksen åpnes med tallet du
tastet sist.

## Marger

![Boksen Marger: venstre marg 0, høyre marg 72 og avsnittsinnrykk 4](shots/margins.svg)

*Redigerer > Avsnitt > Marger* setter de tre tallene som avsnittsformatering arbeider mellom. De gjelder bare dette
redigeringsvinduet; startverdiene kommer fra redigeringsoppsettet.

- *Venstre marg* er kolonnen hver linje starter i.
- *Høyre marg* er den siste kolonnen en linje kan nå.
- *Avsnitt* er kolonnen første linje i et avsnitt starter i.

For å formatere et avsnitt merker du det som en blokk og trykker `Alt+J` for å justere det, `Alt+L` for å sette det mot
venstre marg, `Alt+R` mot høyre, eller `Alt+C` for å sentrere det. Hele blokken behandles som ett avsnitt.

## Syntaksfremheving

Redigereren og visningen farger teksten i et program, en nettside, en konfigurasjonsfil og mange andre etter hva hver
del er. Hvilken fargelegging en fil får, avgjøres av navnet i `highlight.ini`, og for et skript uten kjent endelse av
første linje, som `#!/bin/sh`: *Alternativer > Rediger utheving-fil* åpner den filen i redigereren.

```ini
[*.conf]
lexer = ini

[*.txt]
lexer = none
autowrap = on
right_margin = 72
```

- Hver seksjon er en [filmaske](panels.md#filmasker). Den første seksjonen som passer til filen og navngir en `lexer`,
  velger språket; en fil ingen seksjon tar, overlates til Pygments å gjette.
- `lexer` navngir språket, slik Pygments navngir det (`python3 -m pygments -L lexers` lister dem). `none` farger
  ingenting; `auto` lar Pygments gjette ut fra navnet og innholdet.
- En seksjon kan også sette redigererens alternativer for de filene, under navnene de har i `navigator.ini`s
  `[editor]`-seksjon: `auto_indent`, `insert_tabs`, `line_numbers`, `soft_wrap`, `autowrap`, `right_margin`,
  `line_ending` og andre. Hvert kommer fra den første samsvarende seksjonen som setter det. Filens egne kommentarer
  lister dem alle. En fil som er redigert tidligere, beholder alternativene den ble forlatt med.

For ett vindu velger *Redigerer > Filtype* (`Ctrl+Shift+H`) et annet språk, og *Redigerer > Alternativer >
Syntaksfremheving* slår fargelegging av og på. Fargene er temaets.

## Delt forhåndsvisning

*Redigerer > Alternativer > Delt forhåndsvisning* (`Ctrl+Shift+P`, eller `‖` på den nederste rammen) viser en
Markdown- eller HTML-fil gjengitt til høyre for teksten, slik `F3`s [markup-visning](viewer.md#hva-som-vises-spesielt)
viser den, og holder den oppdatert med det du skriver. Den gjengitte siden følger teksten: toppen er den delen tekstens
første linje på skjermen er i. Dra linjen mellom de to for å gjøre en av sidene bredere; et dobbeltklikk deler dem
jevnt igjen. Valget er grået ut for andre filer. En fil åpnes igjen med delingen slik du forlot den.

![Redigereren på en Markdown-fil: teksten til venstre, de samme notatene gjengitt til høyre](shots/editor-preview.svg)

## Språkservere

En språkserver er et program som forstår ett språk -- Python, C, Rust, Go, TypeScript og andre -- og sier hva som er
galt med en tekst mens den skrives. Med *Redigerer > Alternativer > Språkserver* på åpner redigereren teksten på
serveren for filtypen, sender den det du skriver, og understreker det serveren melder om. Med *Linjenumre* på viser et
merke ved siden av nummeret linjen: en feil, en advarsel eller en merknad.

Serveren kjenner også navnene i teksten: hvor hvert er definert, hvor det brukes og hva det er.

| Tast | Hva den gjør |
|---|---|
| `Alt+Down` | Gå til neste problem, rundt til det første; meldingen vises i forbifarten |
| `Alt+Up` | Gå til det forrige |
| `F12` | Gå til der navnet ved markøren er definert, og åpne filen hvis den er en annen -- i et prosjekt, i en fane i prosjektets vindu; flere steder tilbys i en boks |
| `Shift+F12` | Hvert sted navnet ved markøren brukes, i en boks; velg ett for å gå dit |
| `Ctrl+Alt+Left` | Gå tilbake til der siste `F12` eller referanse ble tatt fra; igjen for den før |
| `Ctrl+Shift+I` | Hva serveren sier om navnet ved markøren -- typen, dokumentasjonen -- ved siden av det, til neste tast |
| `Ctrl+Space` | Navnene som kan stå ved markøren, i en boks under den; å skrive snevrer inn listen, `Enter` setter det valgte inn i stedet for navnet som er begynt på. Et enkelt navn settes inn med en gang |
| `Ctrl+Shift+Space` | Kallet markøren er i: parameterne, den som skrives, uthevet |
| `Ctrl+Alt+L` | Legg teksten ut slik serveren gjør: innrykk, blanke linjer, linjeskift. Med en blokk merket, bare dens linjer, hvis serveren kan |
| `Shift+F6` | Gi navnet ved markøren nytt navn: den spør om det nye navnet, og endrer det overalt det brukes |
| `Alt+Enter` | Hva serveren tilbyr å gjøre her -- rette problemet under markøren, rydde importene -- i en boks; velg ett for å gjøre det |

Det disse endrer, endres i redigereren, aldri rett på disken: en fil endringen når som ikke er åpen, åpnes i et eget
vindu, med teksten endret og ulagret, så du kan se på den og lagre den -- eller angre der, ett trinn for hver fil. En
fullføring som trenger en import, tar den med også, i samme angretrinn.

Noe av det kommer av seg selv mens du skriver: etter en `.` åpnes boksen med navn, og etter en `(` vises kallets
parametere ved siden av markøren og følger deg fra den ene til den neste mens du skriver kommaene -- hvilke tegn som
gjør dette, er serverens valg.

Alle står i *Redigerer > Språkserver* og, med et høyreklikk i teksten, i *Språkserververktøy*, sammen med
*Problemer...* (`Ctrl+Alt+P`), som lister hvert problem i en boks der du velger ett. Å hvile musen på et understreket
ord viser også meldingen. `Ctrl+Shift+I` og `Ctrl+Shift+Space` når Navigator bare i en terminal som snakker kitty-
tastaturprotokollen; ellers bruker du menyen.

Alternativet er av for en ny redigerer; *Språkserver* i *Alternativer > Konfigurasjon > Redigering/visning* slår det på
for hver. Hvilken server som kjører for hvilken fil, står i `lsp.ini`, ved siden av `navigator.ini`, som *Alternativer >
Rediger språkserverfil* åpner:

```ini
[*.py;*.pyi]
command = pylsp
language = python
roots = pyproject.toml;setup.py;.git
```

- Hver seksjon er en [filmaske](panels.md#filmasker); den første som passer til filen, velger serveren.
- `command` er serverens kommandolinje. Tom, eller `none`, betyr ingen server for de filene.
- `language` er språkets navn slik servere kjenner det.
- `roots` navngir filene eller mappene som markerer et prosjekts toppmappe, lett etter fra filens mappe og oppover. En
  server startes én gang for hvert prosjekt og deles av hver fil i det, og stoppes ett minutt etter at den siste
  filen er lukket.

Filen lister de vanlige serverne: `pylsp`, `clangd`, `rust-analyzer`, `gopls`, `typescript-language-server`,
`bash-language-server`, `lua-language-server` og `jdtls`. De er ikke en del av Navigator: installer de du vil ha. En som
ikke er installert, meldes én gang, når en fil først ber om den. Bare filer på disken åpnes på en server; en fil på en
ekstern stasjon eller i et arkiv redigeres som før.

## Prosjekter

![Et prosjekt: mappens tre til venstre, to filer i faner og den andres tekst](shots/project.svg)

*Fil > Prosjekter > Åpne...* velger en mappe fra et [tre](trees.md#bytt-mappe) og åpner den som et prosjekt: et
redigeringsvindu med mappens filer i et tre til venstre og en fane for hver åpen fil over teksten. Mappen kan være på
disken eller hvor som helst et panel når, som en SFTP-tjener, et arkiv eller en container; en fil fra en annen stasjon
hentes og legges tilbake når du lagrer den, slik `F4` gjør der.

| Tast eller mus | Hva den gjør |
|---|---|
| `Enter` eller et dobbeltklikk på en fil i treet | Åpne den i en fane, eller hent fram fanen |
| `Enter` på en mappe, `+`, `-` | Åpne eller lukk grenen |
| `Alt+F1` | Bytt mellom treet og teksten |
| `Ctrl+Tab`, `Ctrl+Shift+Tab` | Neste fane, den før |
| Et klikk på en fane | Vis filen |
| Et klikk på en fanes `×` | Lukk den; den spør først hvis teksten er endret |
| Å dra en fane | Flytt den langs stripen |
| Et høyreklikk på en fane | *Lukk*, *Lukk alle*, *Lukk de andre* |
| Å dra linjen mellom treet og teksten | Gjør treet bredere eller smalere; et dobbeltklikk setter det tilbake |
| `Ctrl+R`, `Ctrl+H` i treet | Les treet på nytt; vis eller skjul punktfiler |

Hver fane beholder sin egen markør, blokk, merker og angring, og `F2`, søk og menyen *Redigerer* virker på fanen som
vises. `Ctrl+F2` lagrer hver endret fane. Å lukke vinduet spør om hver endrede fil etter tur.

*Fil > Prosjekter > Liste...* lister prosjektene som er åpnet tidligere, de nyeste først, slik listen over filer som
er redigert tidligere gjør (`Space` fester ett, `Delete` glemmer det). Et prosjekt åpnes igjen slik du forlot det:
fanene, den som vistes, hver fils plass, trebredden og dets åpne grener. De fem sist åpnede prosjektene står også
på slutten av selve menyen *Prosjekter*, nummerert `1` til `5`.
