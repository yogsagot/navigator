# Visaren

`F3` visar filen under markören utan att ändra den. Den öppnas direkt, hur stor filen än är.

![Visaren med en Python-fil, texten i färg och platsen i filen på den nedre ramen](shots/viewer.svg)

## Tangenter

| Tangent | Vad den gör |
|---|---|
| `Up`, `Down`, `PgUp`, `PgDn` | Rulla |
| `F2` | Radbryt långa rader, eller sluta radbryta |
| `F4` | Växla mellan text, hex och dump |
| `F5` | Gå till en adress |
| `F6` | Byt teckenfilter |
| `F7` | Sök; `Shift+F7` söker igen, `Ctrl+F7` bakåt |
| `Shift+F3` | Visa en Markdown-, HTML- eller liknande fil renderad, eller som källtext |
| `Shift+F4` | Redigera filen |
| `Shift+F5` | Spara filen under ett annat namn |
| `Shift+F6` | Välj den kodning som texten läses i |
| `Ctrl+T` | Följ slutet av en fil som växer |
| `Ctrl+G` | Visa bara de rader som matchar en text |
| `Alt+PgDn` | Lista de filer som visats tidigare |
| `Esc`, `F3` | Stäng visaren |

![Samma fil i hexläge: positionen, byten och de tecken de motsvarar](shots/viewer-hex.svg)

Samma kommandon finns i menyn *Visa*, som finns på menyraden medan en visare är öppen.

I hexläge kan du ändra byte: skriv hexsiffror över dem, eller tryck på `Tab` och skriv tecken. `Shift+F2` skriver
ändringarna till filen.

## Öppna en fil

| Tangent eller menyalternativ | Vad den gör |
|---|---|
| `F3`, *Fil > Visa > Som den är* | Visar filen under markören på det sätt som passar dess slag bäst, se nedan |
| `Alt+F3`, *Fil > Visa > Annan visare* | Visar den i Navigators visare, aldrig som tabell, som arkiv eller med programmet i `viewers.ini` |
| *Fil > Visa > Som text*, *Som hex* | Öppnar visaren i text- eller hexläge |
| *Fil > Visa > Som databas* | Öppnar en dBase- eller SQLite-fil som en [tabell](#tabeller), vad den än heter |
| *Fil > Visa > Som kalkylblad* | Öppnar en CSV- eller TSV-fil som en tabell |
| *Fil > Visa > Öppna* | Visar en fil som du väljer i en [fildialogruta](dialogs.md#välja-en-fil), utan att filhanteraren behövs |
| `Alt+PgDn` | Visar en fil ur listan över filer som visats tidigare |

`F3` öppnar en dBase-, SQLite- eller CSV-fil som en tabell och går in i ett arkiv, som `Enter` gör. Annars, när
`viewers.ini` anger ett program för filen, visar det programmet den ([filassociationer](user-menu.md#filassociationer));
i annat fall gör Navigators visare det. Om *Intern visare* är avkryssad på sidan [System](settings.md#system) i
inställningarna kör `F3` programmet i `viewers.ini`, annars `$PAGER`.

`F3` på en katalog räknar ut storleken på allt i den.

## Vad den visar på särskilt sätt

Vissa filer visas som något annat än sin text. `Shift+F3`, eller *Visa > Renderad vy*, växlar mellan detta och
filens egen text; en markering på den nedre ramen, till exempel `{Markdown}`, är överstruken medan du ser texten, och
ett klick på den växlar också.

![En Markdown-fil visad som en sida: en understruken rubrik, ett stycke, en punktlista och en tabell, och {Markdown} på den nedre ramen](shots/markup-view.svg)

- **Markdown och HTML** visas som en sida: rubriker, listor, tabeller, citat och kodblock är
  uppställda, och stycken flödar till fönstrets bredd. Din terminal kan öppna en länk på sidan.
  En sökning med `F7` söker i själva filens text och visar platsen på sidan.
- Med [tillägget](plugins.md) *documents* visas även **reStructuredText-, EPUB-, Word- och OpenDocument-filer** som en sida, och
  **en PDF** som sin text, sida för sida: bilder i den utelämnas, och `F7` hittar inte texten i en PDF, som är packad
  inuti filen.
- **ANSI-konst** (`.ans`) målas i sina egna färger, så som en DOS-skärm eller en BBS ritade den: dess block och
  linjer från teckentabell 437, dess sexton VGA-färger och dess markörförflyttningar. `Shift+F3` visar i stället dess
  escapekoder.
- **En bild** ritas som en bild på en terminal som kan rita en, genom kittys grafikprotokoll eller sixel. De
  flesta bildtyper behöver Python-paketet Pillow (`pip install navigator-fm[images]`); utan det ritas bara en PNG
  på kitty. I andra fall visas bildens byte. `--graphics` på
  [kommandoraden](command-line.md#färger-och-tecken) anger vad terminalen kan när det går fel att fråga den.
- **JSON, YAML, TOML, XML och egenskapslistor** öppnas som text, och `Shift+F3` visar dem som ett
  [dataträd](#dataträdet).
- **dBase-, SQLite- och CSV-filer** öppnas som en [tabell](#tabeller) med poster i ett eget fönster.

En fil större än 4 MB, eller en bild större än 64 MB, visas som sin text. Inställningarna
[Visartyper](settings.md#visartyper) anger vilka slag som visas på särskilt sätt, och med vilka filmasker.

## Snabbvisning

`Ctrl+Q` visar filen under markören på den andra panelens plats och följer markören när den flyttas. `Tab` flyttar
tangentbordet in i visningen, där visarens tangenter fungerar.

![Snabbvisning på den högra panelens plats: texten i filen LICENSE under den vänstra panelens markör](shots/quick-view.svg)

## Sökning

`F7` söker i filen. `Shift+F7` söker igen och `Ctrl+F7` söker bakåt.

![Visarens dialogruta Sök: texten, samma text som hexbyte, alternativ och riktningen](shots/viewer-find.svg)

- *Sök efter* är texten att leta efter. *Hex* är samma sökning skriven som byte i hexsiffror; skriv på den rad som
  passar det du letar efter.
- *Skiftlägeskänslig* skiljer på stora och små bokstäver.
- *Hela ord* hoppar över texten där den är en del av ett längre ord.
- *Riktning*: *Framåt* mot slutet av filen, eller *Bakåt* mot dess början.

En sökning i en stor fil visar hur den fortskrider, och *Stoppa*, `Esc` eller `Enter` avslutar den.

## Gå till en adress

`F5` i hexläge frågar efter en *Adress*, en position i filen skriven i hex, och visar filen därifrån.

## Filtrera rader

`Ctrl+G`, eller *Visa > Filtrera rader*, visar bara de rader som innehåller en text.

![Dialogrutan Filtrera rader: texten error och alternativen Reguljärt uttryck, Skiftlägeskänslig och Invertera](shots/filter-lines.svg)

- *Reguljärt uttryck* tolkar texten som ett reguljärt uttryck.
- *Skiftlägeskänslig* skiljer på stora och små bokstäver.
- *Invertera (rader som inte matchar)* visar de rader som inte innehåller den.

## Dataträdet

`Shift+F3` på en JSON-, YAML-, TOML-, XML- eller egenskapslistefil visar dess data som ett träd, och `Shift+F3`
igen går tillbaka till texten. Raden längst ned är sökvägen till noden under markören.

![Dataträdet för en JSON-fil: dess nycklar och värden, grenarna panels och servers öppna, och .panels, sökvägen till noden under markören, längst ned](shots/data-tree.svg)

| Tangent | Vad den gör |
|---|---|
| `F7` | Sök i nycklarna och värdena; `Shift+F7` söker igen |
| `Ctrl+S` | Hitta en nyckel medan du skriver den |
| `Ctrl+Ins` | Kopiera nodens sökväg till urklipp |
| `Ctrl+Shift+C` | Kopiera nodens värde till urklipp |
| `Shift+F4` | Redigera filen |
| `Esc` | Stäng fönstret |

Menyn *Data* har samma kommandon, och *Fäll ut allt*.

## Sökning i en tabell

`F7` i tabellen söker efter en text i posterna. `Shift+F7` upprepar sökningen.

- *Text att söka* är texten att leta efter.
- *Skiftlägeskänslig* skiljer på stora och små bokstäver.
- *Omfång*: *I markörens fält* letar bara i den kolumn som markören står i, *Alla fält* i varje kolumn.
- *Riktning*: *Framåt* från markören mot den sista posten, *Bakåt* mot den första, eller *Hela omfånget* från den
  första posten och framåt.

## Tabeller

En dBase-, SQLite- eller CSV-fil öppnas som en tabell med poster.

![En CSV-fil som en tabell: en rubrikrad med fem kolumner och åtta poster, och 1/8 på den nedre ramen](shots/table-view.svg)

- `F2` visar tabellens struktur: dess fält och deras typer.
- `F3` på ett memofält visar memots text i en dialogruta, där visarens tangenter fungerar.
- `F6` på en SQLite-fil frågar efter en fråga. Bara en fråga som läser körs; filen ändras aldrig.
- `Shift+F6` på en CSV- eller TSV-fil anger hur den delas upp i celler: *Avgränsare* (*Komma*, *Semikolon*, *Tab*,
  *Pipe*, eller *Annan* med tecknet skrivet bredvid), om *Första raden är en rubrik*, och *Kodning*.
