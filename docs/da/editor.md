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
