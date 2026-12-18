# Spelare

Insticksprogrammet player spelar musik i bakgrunden medan du arbetar: markera låtar eller hela kataloger i en panel och
spela dem, så visar ett litet fönster kön. Det använder [mpv](https://mpv.io), som måste vara installerat (paketet
`mpv`); utan det är kommandona gråa och säger varför.

## Spela upp

`Verktyg > Insticksprogram > Uppspelningskö`, eller högerklicksmenyn (under *Insticksprogram*) för en ljudfil eller en
katalog:

| Kommando | Vad det gör |
|---|---|
| *Spela markerade* | Spelar de markerade filerna (eller den under markören) nu, i stället för det som låg i kön |
| *Lägg till i kön* | Lägger till dem efter det som står i kön; spelar dem om inget spelas |
| *Visa spelaren* | Öppnar köns fönster |
| *Stopp* | Slutar spela och tömmer kön |

En katalog spelas hel, med allt som finns i den. Spellistor (`.m3u`, `.pls`, `.cue`) spelas som den lista de är.

## Fönstret Spelare

Fönstret visar vad som spelas, hur långt det har kommit, volymen och kön (`▶` markerar spåret som spelas). Stänger du
det spelar musiken vidare; *Visa spelaren* öppnar det igen. Dess tangenter:

| Tangent | Vad den gör |
|---|---|
| `Space` | Paus, eller spela igen |
| `Enter` | Spelar spåret under markören |
| `Ctrl+Right` / `Ctrl+Left` | Nästa / föregående spår |
| `Right` / `Left` | Spola framåt / bakåt (5 sekunder) |
| `Gray +` / `Gray -` | Volym upp / ned |
| `Ins` | Lägger till panelens markering i kön |
| `Del` | Tar bort spåret under markören ur kön |

Samma finns i fönstrets meny *Spelare* och kan bindas om i `Alternativ > Konfiguration > Tangentbindningar`.

## När Navigator avslutas

Musiken stannar. Med `stop_on_exit` av spelar den vidare, och nästa Navigator tar upp samma kö.

## Inställningar

I `navigator.ini`, under `[plugin_player]`:

| Inställning | Vad den gör |
|---|---|
| `enter_plays` | `Enter` på en ljudfil spelar den, i stället för det `extensions.ini` säger (av från början) |
| `stop_on_exit` | Musiken stannar när Navigator avslutas (på från början) |
| `mpv_options` | Vad mpv startas med (`--no-video` från början: bara ljud) |
| `seek_seconds` | Hur långt `Left` och `Right` spolar (5) |
