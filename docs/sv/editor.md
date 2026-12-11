# Redigeraren

`F4` öppnar filen under markören i redigeraren. Alla kommandon finns också i menyn *Editor*, som finns på menyraden
medan en redigerare är öppen.

![Redigeraren med en Python-fil: texten i färg, och rad, kolumn, radslut och teckenkodning på den nedre ramen](shots/editor.svg)

## Tangenter

| Tangent | Vad den gör |
|---|---|
| `F2` | Spara |
| `Shift+F2` | Spara under ett annat namn |
| `Ctrl+F4` | Stäng redigeraren; den frågar först om texten har ändrats |
| `Alt+Backspace` | Ångra |
| `Alt+Shift+Backspace` | Gör om |
| `Ctrl+Y` | Ta bort raden |
| `Ctrl+Backspace` | Ta bort ordet till vänster |
| `Ctrl+N` | Infoga en rad |
| `F7`, `Ctrl+F7` | [Sök och ersätt](#sök-och-ersätt) |
| `Alt+G` | [Gå till en rad](#gå-till-en-rad) |
| `Alt+PgUp` | Lista filerna som redigerats tidigare |

## Öppna en fil

| Tangent eller menyalternativ | Vad den öppnar |
|---|---|
| `F4` | Filen under markören |
| `Alt+F4`, `Ctrl+K`, *Fil > Redigera > Annan redigerare* | Filen under markören i den andra redigeraren: se nedan |
| `Shift+F4`, *Fil > Redigera > Redigera ny fil* | En fil som du anger i en [fildialogruta](dialogs.md#välja-en-fil). Ett namn som inte finns än skapas när du sparar |
| *Fil > Redigera > Öppna* | En fil som du väljer i en fildialogruta, utan att någon filhanterare behövs. Ett namn som inte finns än skapas när du sparar |
| `Alt+PgUp` | En fil ur listan över filer som redigerats tidigare |

`F4` använder Navigators redigerare, och *Annan redigerare* ett annat program: det som `editors.ini` anger för filen
([filassociationer](user-menu.md#filassociationer)), annars en lista över redigerarna som är installerade i
terminalen, till exempel `vim` eller `nano`, där den du väljer körs i ett eget fönster. Med *Intern redigerare*
avbockad på sidan [System](settings.md#system) i inställningarna byter de två tangenterna plats: `F4` kör programmet
i `editors.ini`, annars `$EDITOR`, och *Annan redigerare* använder Navigators redigerare. `Ctrl+K` finns där eftersom
många fönsterhanterare stänger terminalen på `Alt+F4`.

`F4` på en katalog öppnar dess [filattribut](file-operations.md#filattribut).

En fil som har redigerats tidigare öppnas där du lämnade den.

## Block och urklipp

Håll ned `Shift` medan du flyttar markören, eller dra med musen, för att markera ett block.

| Tangent | Vad den gör |
|---|---|
| `Ctrl+Ins`, `Ctrl+C` | Kopiera blocket |
| `Shift+Del`, `Ctrl+X` | Klipp ut blocket |
| `Shift+Ins`, `Ctrl+V` | Klistra in |
| `Ctrl+Del` | Ta bort blocket |
| `Alt+Shift+I`, `Alt+Shift+O` | Öka och minska blockets indrag |
| `Alt+Shift+U`, `Alt+Shift+L` | Gör blocket till versaler, gemener |
| `Alt+T` | Sortera blockets rader |
| `Alt+H` | Dölj eller visa blocket |

[Kopiera och klistra in](clipboard.md) förklarar vilka av tangenterna för att kopiera och klistra in som fungerar i
vilken terminal.

Undermenyn *Alternativ* ändrar det här fönstrets beteende, till exempel automatiskt indrag, radnummer och
syntaxfärgning. Vad en ny redigerare startar med ställs in på sidan [Redigerare/visare](settings.md#redigerarevisare) i
inställningarna.

## Sök och ersätt

`F7` söker efter text och `Ctrl+F7` ersätter den. `Shift+F7` upprepar den senaste sökningen, inklusive ersättningen.

Rutan öppnas med en gissning om vad du letar efter: den markerade texten om den ligger på en rad, annars ordet under
markören.

![Redigerarens dialogruta Ersätt: texten att söka, den nya texten, alternativ, riktning, omfång och start](shots/editor-replace.svg)

- *Text att söka* är texten att leta efter. `Down` på raden öppnar historiken med tidigare sökningar.
- *Ny text* är, vid ersättning, det som ska sättas in i dess ställe.

### Alternativ

- *Skiftlägeskänslig* skiljer mellan stora och små bokstäver.
- *Endast hela ord* hoppar över en träff som är en del av ett längre ord.
- *Fråga vid ersättning* frågar före varje ersättning: *Ja*, *Nej*, *Alla* för den här och alla följande, eller
  *Avbryt*.

### Var det söks

- *Riktning*: *Framåt* mot slutet av texten, eller *Bakåt* mot dess början.
- *Omfång*: *Global* söker i hela texten, *Markerad text* bara i det markerade blocket.
- *Start*: *Hela omfånget* börjar i början av omfånget, *Från markören* vid markören.

### Ersätta

*OK* ersätter den första träffen. *Ersätt alla* ersätter varenda en och talar om hur många som ersattes. Varje
ersättning kan ångras för sig.

### Sökfältet

`Ctrl+F` och `Ctrl+R` öppnar ett fält inne i redigerarfönstret i stället för en dialogruta. Det söker medan du skriver,
lyser upp varje träff på skärmen och kan söka med reguljära uttryck.

## Gå till en rad

![Dialogrutan Gå till rad med 120, det senast skrivna talet, på sin rad](shots/go-to-line.svg)

`Alt+G` frågar efter ett radnummer och sätter markören på den raden. Raderna räknas från 1. Rutan öppnas med det
nummer du skrev senast.

## Marginaler

![Dialogrutan Marginaler: vänstermarginalen 0, högermarginalen 72 och styckets indrag 4](shots/margins.svg)

*Editor > Stycke > Marginaler* ställer in de tre tal som styckeformateringen arbetar mellan. De gäller bara det här
redigerarfönstret; startvärdena kommer från redigerarinställningarna.

- *Vänstermarginal* är kolumnen som varje rad börjar i.
- *Högermarginal* är den sista kolumnen som en rad får nå.
- *Stycke* är kolumnen som den första raden i ett stycke börjar i.

För att formatera ett stycke markerar du det som ett block och trycker på `Alt+J` för att marginaljustera det,
`Alt+L` för att vänsterjustera det mot vänstermarginalen, `Alt+R` mot högermarginalen, eller `Alt+C` för att
centrera det. Hela blocket behandlas som ett stycke.

## Syntaxfärgning

Redigeraren och visaren färgar texten i ett program, en webbsida, en konfigurationsfil och mycket annat efter vad
varje del är. Vilken färgning en fil får avgörs av dess namn, i `highlight.ini`, och för ett skript utan känd ändelse
av dess första rad, till exempel `#!/bin/sh`: *Alternativ > Redigera färgningsfil* öppnar den filen i redigeraren.

```ini
[*.conf]
lexer = ini

[*.txt]
lexer = none
autowrap = on
right_margin = 72
```

- Varje avsnitt är en [filmask](panels.md#filmasker). Det första avsnitt som matchar filen och anger en `lexer`
  väljer språket; en fil som inget avsnitt tar hand om lämnas åt Pygments att gissa.
- `lexer` anger språket, så som Pygments namnger det (`python3 -m pygments -L lexers` listar dem). `none` färgar
  ingenting; `auto` låter Pygments gissa utifrån namnet och innehållet.
- Ett avsnitt kan också ställa in redigerarens alternativ för de filerna, under de namn de har i avsnittet `[editor]`
  i `navigator.ini`: `auto_indent`, `insert_tabs`, `line_numbers`, `soft_wrap`, `autowrap`, `right_margin`,
  `line_ending` med flera. Varje alternativ hämtas från det första matchande avsnitt som ställer in det. Filens egna
  kommentarer räknar upp dem alla. En fil som har redigerats tidigare behåller de alternativ den lämnades med.

För ett enskilt fönster väljer *Editor > Filtyp* (`Ctrl+Shift+H`) ett annat språk, och *Editor > Alternativ >
Syntaxfärgning* slår av och på färgningen. Färgerna är temats.
