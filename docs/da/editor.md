# Editoren

`F4` åbner filen under markøren i editoren. Hver kommando findes også i menuen *Editor*, som står på menulinjen, mens
en editor er åben.

![Editoren på en Python-fil: teksten farvet, og linje, kolonne, linjeskift og kodning på den nederste ramme](shots/editor.svg)

## Taster

| Tast | Hvad den gør |
|---|---|
| `F2` | Gem |
| `Shift+F2` | Gem under et andet navn |
| `Ctrl+F4` | Luk editoren; den spørger først, hvis teksten er ændret |
| `Alt+Backspace` | Fortryd |
| `Alt+Shift+Backspace` | Gentag |
| `Ctrl+Y` | Slet linjen |
| `Ctrl+Backspace` | Slet ordet til venstre |
| `Ctrl+N` | Indsæt en linje |
| `F7`, `Ctrl+F7` | [Søg og erstat](#søg-og-erstat) |
| `Alt+G` | [Gå til en linje](#gå-til-en-linje) |
| `Alt+PgUp` | Vis de filer, der er redigeret før |

## Åbning af en fil

| Tast eller menupunkt | Hvad den åbner |
|---|---|
| `F4` | Filen under markøren |
| `Alt+F4`, `Ctrl+K`, *Fil > Redigér > Anden editor* | Filen under markøren i den anden editor: se nedenfor |
| `Shift+F4`, *Fil > Redigér > Redigér ny fil* | En fil, du angiver i en [filboks](dialogs.md#valg-af-en-fil). Et navn, der endnu ikke findes, oprettes, når du gemmer |
| *Fil > Redigér > Åbn* | En fil, du vælger i en filboks, uden at filhåndteringen er nødvendig. Et navn, der endnu ikke findes, oprettes, når du gemmer |
| `Alt+PgUp` | En fil fra listen over filer, der er redigeret før |

`F4` bruger Navigators editor, og *Anden editor* et andet program: det, `editors.ini` angiver for filen
([filtilknytninger](user-menu.md#filtilknytninger)), ellers en liste over de editorer, der er installeret i
terminalen, såsom `vim` eller `nano`, hvor den, du vælger, kører i et vindue for sig. Hvis *Intern editor* ikke er
afkrydset på siden [System](settings.md#system) i indstillingerne, bytter de to taster plads: `F4` kører programmet fra
`editors.ini`, ellers `$EDITOR`, og *Anden editor* bruger Navigators editor. `Ctrl+K` findes, fordi mange
vinduesmanagere lukker terminalen ved `Alt+F4`.

`F4` på en mappe åbner dens [filattributter](file-operations.md#filattributter).

En fil, der er redigeret før, åbnes, hvor du slap.

## Blokke og udklipsholderen

Hold `Shift` nede, mens du flytter markøren, eller træk med musen for at markere en blok.

| Tast | Hvad den gør |
|---|---|
| `Ctrl+Ins`, `Ctrl+C` | Kopiér blokken |
| `Shift+Del`, `Ctrl+X` | Klip blokken |
| `Shift+Ins`, `Ctrl+V` | Indsæt |
| `Ctrl+Del` | Slet blokken |
| `Alt+Shift+I`, `Alt+Shift+O` | Ryk blokken ind og ud |
| `Alt+Shift+U`, `Alt+Shift+L` | Gør blokken til store bogstaver, små bogstaver |
| `Alt+T` | Sortér blokkens linjer |
| `Alt+H` | Skjul eller vis blokken |

[Kopiér og indsæt](clipboard.md) forklarer, hvilke af tasterne til kopiering og indsættelse der virker i hvilken
terminal.

Undermenuen *Indstillinger* skifter dette vindues opførsel, såsom automatisk indrykning, linjenumre og
syntaksfremhævning. Hvad en ny editor starter med, angives på siden [Editor/fremviser](settings.md#editorfremviser) i
indstillingerne.

## Søg og erstat

`F7` søger efter tekst, og `Ctrl+F7` erstatter den. `Shift+F7` gentager den sidste søgning, erstatning medregnet.

Boksen åbner med et gæt på, hvad du leder efter: den markerede tekst, hvis den står på én linje, ellers ordet under
markøren.

![Editorens boks Erstat: teksten der skal findes, den nye tekst, valgmuligheder, retning, område og start](shots/editor-replace.svg)

- *Tekst at søge* er den tekst, der skal søges efter. `Down` på linjen åbner historikken over tidligere søgninger.
- *Ny tekst* er, ved erstatning, det, der skal stå i stedet.

### Valgmuligheder

- *Forskel på store/små* skelner mellem store og små bogstaver.
- *Kun hele ord* springer et match over, der er en del af et længere ord.
- *Spørg ved erstatning* spørger før hver erstatning: *Ja*, *Nej*, *Alle* for denne og hver senere, eller *Annuller*.

### Hvor der søges

- *Retning*: *Fremad* mod tekstens slutning, eller *Tilbage* mod dens begyndelse.
- *Område*: *Global* søger i hele teksten, *Markeret tekst* kun i den markerede blok.
- *Start*: *Hele området* begynder ved områdets begyndelse, *Fra markøren* ved markøren.

### Erstatning

*OK* erstatter det første match. *Erstat alle* erstatter hvert eneste og siger, hvor mange der blev erstattet. Hver
erstatning kan fortrydes for sig.

### Søgelinjen

`Ctrl+F` og `Ctrl+R` åbner en linje inde i editorvinduet i stedet for en boks. Den søger, mens du skriver, fremhæver
hvert match på skærmen og kan søge med regulært udtryk.

## Gå til en linje

![Boksen Gå til linje med 120, det tal der sidst blev skrevet, i sin linje](shots/go-to-line.svg)

`Alt+G` spørger efter et linjenummer og sætter markøren på den linje. Linjer tælles fra 1. Boksen åbner med det tal, du
skrev sidst.

## Margener

![Boksen Margener: venstre margen 0, højre margen 72 og afsnitsindrykning 4](shots/margins.svg)

*Editor > Afsnit > Margener* angiver de tre tal, som afsnitsformatering arbejder imellem. De gælder kun for dette
editorvindue; startværdierne kommer fra editorens indstillinger.

- *Venstre margen* er den kolonne, hver linje begynder i.
- *Højre margen* er den sidste kolonne, en linje må nå.
- *Afsnit* er den kolonne, afsnittets første linje begynder i.

For at formatere et afsnit skal du markere det som en blok og trykke på `Alt+J` for at justere det, `Alt+L` for at stille
det mod venstre margen, `Alt+R` mod højre, eller `Alt+C` for at centrere det. Hele blokken behandles som ét afsnit.

## Syntaksfremhævning

Editoren og fremviseren farver teksten i et program, en webside, en konfigurationsfil og mange andre efter, hvad hver
del er. Hvilken farvning en fil får, afgøres af dens navn i `highlight.ini`, og for et script uden kendt endelse af
dets første linje, såsom `#!/bin/sh`: *Valg > Redigér farvningsfil* åbner den fil i editoren.

```ini
[*.conf]
lexer = ini

[*.txt]
lexer = none
autowrap = on
right_margin = 72
```

- Hver sektion er en [filmaske](panels.md#filmasker). Den første sektion, der passer til filen og angiver en `lexer`,
  vælger sproget; en fil, ingen sektion tager, overlades til Pygments at gætte.
- `lexer` angiver sproget, som Pygments navngiver det (`python3 -m pygments -L lexers` viser dem). `none` farver
  intet; `auto` lader Pygments gætte ud fra navnet og indholdet.
- En sektion kan også angive editorens indstillinger for de filer, under de navne, de har i sektionen `[editor]` i
  `navigator.ini`: `auto_indent`, `insert_tabs`, `line_numbers`, `soft_wrap`, `autowrap`, `right_margin`,
  `line_ending` og andre. Hver kommer fra den første passende sektion, der angiver den. Filens egne kommentarer
  opregner dem alle. En fil, der er redigeret før, beholder de indstillinger, den blev efterladt med.

For ét vindue vælger *Editor > Filtype* (`Ctrl+Shift+H`) et andet sprog, og *Editor > Indstillinger >
Syntaksfremhævning* slår farvningen fra og til. Farverne er temaets.

## Delt forhåndsvisning

*Editor > Indstillinger > Delt forhåndsvisning* (`Ctrl+Shift+P`, eller `‖` på den nederste ramme) viser en Markdown- eller
HTML-fil gengivet til højre for dens tekst, som `F3`s [markup-visning](viewer.md#hvad-der-vises-på-en-særlig-måde) viser den, og
holder den ajour med det, du skriver. Den gengivne side følger teksten: dens top er den del, som tekstens første
linje på skærmen står i. Træk linjen mellem de to for at gøre den ene side bredere; et dobbeltklik deler dem jævnt igen.
Punktet er nedtonet for andre filer. En fil åbnes igen med delingen, som du efterlod den.

![Editoren på en Markdown-fil: teksten til venstre, de samme noter gengivet til højre](shots/editor-preview.svg)

## Sprogservere

En sprogserver er et program, der forstår ét sprog -- Python, C, Rust, Go, TypeScript og andre -- og fortæller, hvad
der er galt med en tekst, mens den skrives. Med *Editor > Indstillinger > Sprogserver* slået til åbner editoren teksten
på serveren for dens filtype, sender den, hvad du skriver, og understreger det, serveren rapporterer. Med *Linjenumre*
slået til viser et mærke ved siden af nummeret linjen: en fejl, en advarsel eller en note.

Serveren kender også navnene i teksten: hvor hvert er defineret, hvor det bruges, og hvad det er.

| Tast | Hvad den gør |
|---|---|
| `Alt+Down` | Gå til det næste problem, rundt til det første; dets meddelelse vises i forbifarten |
| `Alt+Up` | Gå til det forrige |
| `F12` | Gå til, hvor navnet ved markøren er defineret, og åbn dets fil, hvis det er en anden -- i et projekt, i en fane i projektets vindue; flere steder tilbydes i en boks |
| `Shift+F12` | Hvert sted, navnet ved markøren bruges, i en boks; vælg ét for at gå til det |
| `Ctrl+Alt+Left` | Gå tilbage til, hvor den sidste `F12` eller henvisning blev taget fra; igen for den før |
| `Ctrl+Shift+I` | Hvad serveren siger om navnet ved markøren -- dets type, dets dokumentation -- ved siden af det, indtil næste tast |
| `Ctrl+Space` | De navne, der kan stå ved markøren, i en boks under den; når du skriver, indsnævres listen, `Enter` sætter det valgte i stedet for det begyndte navn. Er der kun ét, indsættes det med det samme |
| `Ctrl+Shift+Space` | Kaldet, markøren står i: dets parametre, den der skrives nu markeret |
| `Ctrl+Alt+L` | Opstil teksten, som serveren gør: indrykninger, mellemrum, linjeskift. Med en blok markeret kun dens linjer, hvis serveren kan |
| `Shift+F6` | Omdøb navnet ved markøren: den spørger efter det nye navn og ændrer det derefter overalt, hvor det bruges |
| `Alt+Enter` | Hvad serveren tilbyder at gøre her -- rette problemet under markøren, rydde op i importerne -- i en boks; vælg ét for at gøre det |

Det, disse ændrer, ændres i editoren, aldrig direkte på disken: en fil, ændringen når, og som ikke er åben, åbnes i
et vindue for sig med teksten ændret og ikke gemt, så du kan se på den og gemme den -- eller fortryde det der, ét trin
for hver fil. En fuldførelse, der kræver en import, bringer også den, i samme fortrydelsestrin.

Noget kommer af sig selv, mens du skriver: efter et `.` åbner boksen med navne, og efter en `(` vises kaldets
parametre ved siden af markøren og følger dig fra den ene til den næste, mens du skriver kommaerne -- hvilke tegn der
gør dette, er serverens valg.

Alle findes under *Editor > Sprogserver* og, med et højreklik i teksten, under *Værktøjer til sprogserver*, med
*Problemer...* (`Ctrl+Alt+P`), som opregner hvert problem i en boks, hvor man kan vælge ét. Hvis musen hviler på et
understreget ord, vises også dets meddelelse. `Ctrl+Shift+I` og `Ctrl+Shift+Space` når kun Navigator i en terminal, der
taler kittys tastaturprotokol; andre steder bruges menuen.

Valget er slået fra for en ny editor; *Sprogserver* i *Valg > Konfiguration > Editor/fremviser* slår det til for alle.
Hvilken server der kører for hvilken fil, står i `lsp.ini` ved siden af `navigator.ini`, som *Valg > Redigér
sprogserverfil* åbner:

```ini
[*.py;*.pyi]
command = pylsp
language = python
roots = pyproject.toml;setup.py;.git
```

- Hver sektion er en [filmaske](panels.md#filmasker); den første, der passer til filen, vælger serveren.
- `command` er serverens kommandolinje. Tom, eller `none`, betyder ingen server til de filer.
- `language` er sprogets navn, som servere kender det.
- `roots` angiver de filer eller mapper, der markerer et projekts øverste mappe, og der søges fra filens mappe og opad.
  En server startes én gang for hvert projekt og deles af hver fil i det, og stoppes et minut efter, at dens sidste
  fil er lukket.

Filen opregner de sædvanlige servere: `pylsp`, `clangd`, `rust-analyzer`, `gopls`, `typescript-language-server`,
`bash-language-server`, `lua-language-server` og `jdtls`. De er ikke en del af Navigator: installér dem, du vil have.
En, der ikke er installeret, meldes én gang, når en fil første gang beder om den. Kun filer på disken åbnes på en
server; en fil på et fjerndrev eller i et arkiv redigeres som før.

## Projekter

![Et projekt: dets mappes træ til venstre, to filer i faner og den andens tekst](shots/project.svg)

*Fil > Projekter > Åbn* vælger en mappe fra et [træ](trees.md#skift-mappe) og åbner den som et projekt: et
editorvindue med mappens filer i et træ til venstre og en fane for hver åben fil over teksten. Mappen kan ligge på
disken eller hvor som helst, et panel når, såsom en SFTP-server, et arkiv eller en container; en fil fra et andet drev
hentes og lægges tilbage, når du gemmer den, som `F4` gør der.

| Tast eller mus | Hvad den gør |
|---|---|
| `Enter` eller et dobbeltklik på en fil i træet | Åbn den i en fane, eller bring dens fane frem |
| `Enter` på en mappe, `+`, `-` | Åbn eller luk grenen |
| `Alt+F1` | Skift mellem træet og teksten |
| `Ctrl+Tab`, `Ctrl+Shift+Tab` | Den næste fane, den før |
| Et klik på en fane | Vis dens fil |
| Et klik på en fanes `×` | Luk den; den spørger først, hvis teksten er ændret |
| Træk i en fane | Flyt den langs rækken |
| Et højreklik på en fane | *Luk*, *Luk alle*, *Luk alle undtagen denne* |
| Træk i linjen mellem træet og teksten | Gør træet bredere eller smallere; et dobbeltklik sætter det tilbage |
| `Ctrl+R`, `Ctrl+H` i træet | Læs træet igen; vis eller skjul punktfiler |

Hver fane har sin egen markør, blok, mærker og fortrydelse, og `F2`, søgning og menuen *Editor* virker på den viste
fane. `Ctrl+F2` gemmer hver ændret fane. Når vinduet lukkes, spørges der om hver ændret fil efter tur.

*Fil > Projekter > Liste* viser de projekter, der er åbnet før, de nyeste først, som listen over filer, der er
redigeret før, gør (`Space` fastholder ét, `Delete` glemmer det). Et projekt åbnes igen, som du efterlod det: dets faner,
den viste, hver fils plads, træets bredde og dets åbne grene. De fem sidst åbnede projekter står også sidst i selve
menuen *Projekter*, nummereret `1` til `5`.
