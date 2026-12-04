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

## Förhandsvisning bredvid

*Editor > Alternativ > Förhandsvisning bredvid* (`Ctrl+Shift+P`, eller `‖` på den nedre ramen) visar en Markdown- eller
HTML-fil återgiven till höger om dess text, så som `F3`:s [renderade vy](viewer.md#vad-den-visar-på-särskilt-sätt) visar
den, och håller den i takt med det du skriver. Den återgivna sidan följer texten: dess överkant är den del som textens
första rad på skärmen ligger i. Dra linjen mellan de två för att göra någon av sidorna bredare; ett dubbelklick delar
dem lika igen. Menyalternativet är nedtonat för andra filer. En fil öppnas igen med delningen som du lämnade den.

![Redigeraren med en Markdown-fil: texten till vänster, samma anteckningar återgivna till höger](shots/editor-preview.svg)

## Språkservrar

En språkserver är ett program som förstår ett språk -- Python, C, Rust, Go, TypeScript med flera -- och talar om vad
som är fel i en text medan den skrivs. Med *Editor > Alternativ > Språkserver* påslaget öppnar redigeraren texten på
servern för dess filtyp, skickar det du skriver till den och stryker under det som servern rapporterar. Med
*Radnummer* påslaget visar ett tecken bredvid numret vad som gäller raden: ett fel, en varning eller en anmärkning.

Servern känner också till namnen i texten: var vart och ett definieras, var det används och vad det är.

| Tangent | Vad den gör |
|---|---|
| `Alt+Down` | Gå till nästa problem, runt till det första; dess meddelande visas i förbigående |
| `Alt+Up` | Gå till det föregående |
| `F12` | Gå dit där namnet vid markören definieras, och öppna dess fil om det är en annan -- i ett projekt i en flik i projektets fönster; flera ställen erbjuds i en dialogruta |
| `Shift+F12` | Varje ställe där namnet vid markören används, i en dialogruta; välj ett för att gå dit |
| `Ctrl+Alt+Left` | Gå tillbaka dit där senaste `F12` eller referens togs ifrån; igen för den före |
| `Ctrl+Shift+I` | Vad servern säger om namnet vid markören -- dess typ, dess dokumentation -- bredvid det, tills nästa tangent |
| `Ctrl+Space` | Namnen som kan stå vid markören, i en ruta under den; när du skriver smalnar listan av, och `Enter` sätter det valda i stället för det påbörjade namnet. Finns det bara ett sätts det in direkt |
| `Ctrl+Shift+Space` | Anropet som markören står i: dess parametrar, med den som skrivs framhävd |
| `Ctrl+Alt+L` | Formatera texten som servern gör: indrag, mellanrum, radbrytningar. Med ett markerat block bara dess rader, om servern kan |
| `Shift+F6` | Byt namn på namnet vid markören: den frågar efter det nya namnet och ändrar det sedan överallt där det används |
| `Alt+Enter` | Vad servern erbjuder att göra här -- rätta problemet under markören, städa importerna -- i en dialogruta; välj ett för att göra det |

Det som dessa ändrar ändras i redigeraren, aldrig direkt på disken: en fil som ändringen når och som inte är öppen
öppnas i ett eget fönster, med texten ändrad och osparad, så att du kan titta på den och spara den -- eller ångra
ändringen där, ett steg för varje fil. En komplettering som behöver en import tar med den också, i samma ångrasteg.

En del kommer av sig själv medan du skriver: efter en `.` öppnas rutan med namn, och efter en `(` visas anropets
parametrar bredvid markören och följer dig från den ena till den andra medan du skriver kommatecknen -- vilka tecken
som gör detta bestämmer servern.

Alla finns i *Editor > Språkserver* och, med ett högerklick i texten, i *Verktyg för språkserver*, tillsammans med
*Problem* (`Ctrl+Alt+P`), som listar alla problem i en dialogruta att välja ett ur. Om du låter muspekaren vila på
ett understruket ord visas också dess meddelande. `Ctrl+Shift+I` och `Ctrl+Shift+Space` når Navigator bara i en
terminal som talar kittys tangentbordsprotokoll; använd annars menyn.

Alternativet är avslaget för en ny redigerare; *Språkserver* i *Alternativ > Konfiguration > Redigerare/visare*
slår på det för alla. Vilken server som körs för vilken fil står i `lsp.ini`, bredvid `navigator.ini`, som
*Alternativ > Redigera språkserverfil* öppnar:

```ini
[*.py;*.pyi]
command = pylsp
language = python
roots = pyproject.toml;setup.py;.git
```

- Varje avsnitt är en [filmask](panels.md#filmasker); det första som matchar filen väljer servern.
- `command` är serverns kommandorad. Tom, eller `none`, betyder ingen server för de filerna.
- `language` är språkets namn så som servrar känner det.
- `roots` anger de filer eller mappar som markerar ett projekts översta mapp, och de letas efter från filens mapp och
  uppåt. En server startas en gång för varje projekt och delas av alla filer i det, och stoppas en minut efter att
  dess sista fil har stängts.

Filen listar de vanliga servrarna: `pylsp`, `clangd`, `rust-analyzer`, `gopls`, `typescript-language-server`,
`bash-language-server`, `lua-language-server` och `jdtls`. De ingår inte i Navigator: installera dem du vill ha. En
som inte är installerad nämns en gång, när en fil först frågar efter den. Bara filer på disken öppnas på en server;
en fil på en fjärrenhet eller i ett arkiv redigeras som tidigare.

## Projekt

![Ett projekt: mappens träd till vänster, två filer i flikar och den andras text](shots/project.svg)

*Fil > Projekt > Öppna* väljer en mapp ur ett [träd](trees.md#byt-katalog) och öppnar den som ett projekt: ett
redigerarfönster med mappens filer i ett träd till vänster och en flik för varje öppen fil ovanför texten. Mappen kan
ligga på disken eller var som helst som en panel når, till exempel en SFTP-server, ett arkiv eller en container; en
fil från en annan enhet hämtas och läggs tillbaka när du sparar den, som `F4` gör där.

| Tangent eller mus | Vad den gör |
|---|---|
| `Enter` eller ett dubbelklick på en fil i trädet | Öppna den i en flik, eller ta fram dess flik |
| `Enter` på en katalog, `+`, `-` | Öppna eller stäng grenen |
| `Alt+F1` | Växla mellan trädet och texten |
| `Ctrl+Tab`, `Ctrl+Shift+Tab` | Nästa flik, den föregående |
| Ett klick på en flik | Visa dess fil |
| Ett klick på en fliks `×` | Stäng den; den frågar först om texten har ändrats |
| Att dra en flik | Flytta den längs raden av flikar |
| Ett högerklick på en flik | *Stäng*, *Stäng alla*, *Stäng alla utom denna* |
| Att dra linjen mellan trädet och texten | Gör trädet bredare eller smalare; ett dubbelklick återställer det |
| `Ctrl+R`, `Ctrl+H` i trädet | Läs in trädet igen; visa eller dölj punktfiler |

Varje flik har sin egen markör, sitt eget block, sina egna markeringar och sin egen ångra-historik, och `F2`, sökning
och menyn *Editor* verkar på den flik som visas. `Ctrl+F2` sparar alla ändrade flikar. När fönstret stängs frågar det
om varje ändrad fil i tur och ordning.

*Fil > Projekt > Lista* listar de projekt som öppnats tidigare, nyaste först, som listan över filer som redigerats
tidigare gör (`Space` fäster ett, `Delete` glömmer det). Ett projekt öppnas igen som du lämnade det: dess flikar, den
som visades, varje fils plats, trädets bredd och dess öppna grenar. De fem senast öppnade projekten listas också sist
i själva menyn *Projekt*, numrerade `1` till `5`.
