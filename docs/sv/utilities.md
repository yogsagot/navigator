# Verktyg

## Processlista

*Verktyg > Processlista* visar de processer som körs.

![Fönstret Processlista: åtta processer med deras användare, tillstånd, CPU-andel, minne och kommando](shots/process-list.svg)

| Tangent | Vad den gör |
|---|---|
| Skriva, `F4` | Filtrera listan till de processer vars kommando, namn, användare eller nummer innehåller texten; `Esc` tömmer filtret |
| `Ctrl+T` | Visa processerna som ett träd av föräldrar och barn |
| `Ctrl+H` | Visa bara dina egna processer |
| `Ctrl+P`, `Ctrl+U`, `Ctrl+E`, `Ctrl+L`, `Ctrl+Z`, `Ctrl+N` | Sortera efter nummer, användare, tillstånd, CPU-belastning, minne, kommando |
| `Left`, `Right` | Rulla långa kommandon |
| `F3` | Visa detaljerna för en process |
| `F7` | Skicka en signal som du väljer |
| `F8`, `Del` | Avsluta processen, efter att ha frågat |
| `Ctrl+R` | Läs in listan igen |

Ett klick på en kolumns rubrik sorterar efter den. När en signal nekas i brist på behörighet erbjuds du att skicka
den som root.

## Tjänster

*Verktyg > Tjänster* listar systemets tjänster och styr dem, genom systemd, OpenRC, runit eller SysVinit.

![Fönstret Tjänster: sju enheter med sitt tillstånd och om de startar vid uppstart](shots/services.svg)

| Tangent | Vad den gör |
|---|---|
| `Enter` | Visa detaljerna för en tjänst |
| `F3` | Visa dess logg och följ den |
| `F4` | Redigera dess konfiguration |
| `F5`, `F6`, `F7` | Starta, starta om, läs in igen |
| `F8`, `Del` | Stoppa, efter att ha frågat |
| `Ctrl+E`, `Ctrl+D` | Aktivera och inaktivera start vid uppstart |
| `Ctrl+U` | Visa dina egna tjänster |
| `Ctrl+A` | Visa enheter av alla typer |
| `Ctrl+S` | Filtrera listan |
| `Ctrl+R` | Läs in listan igen |

Att ändra en systemtjänst kräver oftast root, vilket du erbjuds.

## Systemmonitor

*Verktyg > Systemmonitor* visar belastningen på varje processor, minnet och växlingsutrymmet som används, och de
temperaturer och fläkthastigheter som datorn rapporterar.

![Fönstret Systemmonitor: en stapel för varje processor, minne och växlingsutrymme, och två temperaturer](shots/system-monitor.svg)

## Redigera miljön

*Verktyg > Redigera miljö* visar de miljövariabler som program startade från Navigator får, och låter dig ändra
dem.

![Dialogrutan Redigera miljövariabler: variablerna i en lista och värdet för den under markören](shots/environment.svg)

- *Variabler* listar namnen. Värdet för den under markören står på raden *Värde*, där du kan redigera det.
- *Byt namn* ger variabeln ett annat namn.
- *Lägg till* lägger till en ny variabel.
- *Ta bort* tar bort variabeln under markören.
- *OK* behåller ändringarna; *Avbryt* kastar dem alla.

Ändringarna når de program som Navigator startar från och med då: den externa visaren och redigeraren,
användarmenyns kommandon och skalet i konsolen. De gäller tills du lämnar Navigator.

## Systeminformation

*Verktyg > Systeminformation* visar vad datorn är: *Moderkort* och processor, *Diskenheter*, *Minne*, och under
*Övrigt* systemet, dess kärna, värdens namn och hur länge den har varit igång.

![Dialogrutan Systeminformation: moderkortet, diskarna, minnet och systemet](shots/system-information.svg)

## Kalender

*Verktyg > Kalender* visar en månad, med dagens datum markerat. Under veckorna skrivs dagen under markören ut i
datumformatet från inställningarna [Land](settings.md#land).

![Fönstret Kalender som visar januari 2026](shots/calendar.svg)

| Tangent | Vad den gör |
|---|---|
| Piltangenter | Flytta från dag till dag |
| `PgUp`, `PgDn` | Föregående och nästa månad |
| `Ctrl+PgUp`, `Ctrl+PgDn` | Föregående och nästa år |
| `M`, `Y` | Välj en månad, eller ett år, ur en lista |
| `T` | Gå till i dag; även knappen *Gå till dagens datum* |
| `C` | Växla mellan den andra kalendern och den gregorianska |
| `Esc` | Stäng kalendern |

Menyn *Kalender* har samma kommandon och två till. *Kalendersystem* visar månaden i en annan kalender, till exempel
den hebreiska, den islamiska eller den persiska. *Kalendervy* anger vad av den som visas bredvid den gregorianska
månaden: bara dess månad, dagen utskriven i den under den gregorianska månaden, dess månad med den gregorianska
dagen utskriven under, eller de två månaderna sida vid sida.

## Teckentabell

`Ctrl+B`, eller *Verktyg > Teckentabell*, hittar ett tecken och skriver det där markören står.

![Dialogrutan Teckentabell: blocken till vänster, tecknen i Basic Latin, och namnet och koderna för det valda tecknet](shots/character-table.svg)

- *Sök* hittar tecken efter namn, till exempel `arrow` eller `euro`.
- Listan till vänster väljer en grupp tecken, och raden under den begränsar grupperna efter namn.
- Rutnätet till höger visar gruppen. Tecknet under markören beskrivs längst ned.
- *Infoga* skriver tecknet, och *Kopiera* lägger det i urklipp.

På en terminal som är inställd på enbart ASCII-tecken är tabellen DOS Navigators *ASCII-tabell*: 256 tecken, med
koden för tecknet under markören decimalt och hexadecimalt.

## SmartPad

`Alt+Q`, eller *SmartPad* i menyn `≡`, öppnar ett anteckningsblock som sparas från en session till nästa. Varje
gång det öppnas lägger det till en rad med datum och tid i slutet och placerar markören under den, så att blocket
läses som en logg. Det är ett [redigerarfönster](editor.md), och det sparar sig självt när du stänger det.

## Systemmenyn

Menyn `≡`, längst till vänster på menyraden, har det som hör till Navigator som helhet.

| Menyalternativ | Vad det gör |
|---|---|
| *Om* | Visar versionen, licensen och upphovsmannen |
| *Kommandopalett* | Hittar vilket [kommando](windows.md#kommandopalett) som helst med några av dess bokstäver |
| *Uppdatera skärmen* | Ritar om hela skärmen, över det som ett annat program lämnat på den |
| *Skärmvila* | Startar skärmsläckaren nu |
| *Skärmfångare*, `Shift+Alt+Ins` | Kopierar en rektangel av skärmen till urklipp |
| *Användarskärm*, `Alt+F5` | Visar [konsolen](console.md#konsolen) tills en tangent trycks |
| *Utdatafönster*, `Ctrl+O` | Lägger undan fönstren för att skriva i konsolen, och tar tillbaka dem |
| *SmartPad*, `Alt+Q` | Öppnar [anteckningsblocket](#smartpad) |
| *Papperskorg på/av* | Visar eller döljer papperskorgen som filer släpps på för att tas bort |
| *Spel > Tetris och Pentix*, `Alt+F9` | Öppnar [spelet](game.md) |

`Alt+X` lämnar Navigator. Det frågar först; *Fråga inte igen* i frågan, eller *Bekräfta avslut* på sidan
[Bekräftelser](settings.md#bekräftelser), stänger av frågan.
