# Katalogträd

Ett träd visar kataloger med katalogerna inuti dem indragna under.

| Tangent | Vad den gör |
|---|---|
| `Up`, `Down` | Flyttar markören |
| `Right` | Öppnar katalogen och går in i den |
| `Left` | Går till katalogen den ligger i |
| `+`, `-` eller `Space` | Öppnar eller stänger katalogen |
| `*` | Öppnar alla kataloger |
| `Enter` | Väljer katalogen |
| `Ctrl+S` | Sökning: skriv början av ett namn; `/` fortsätter inuti den hittade katalogen |

Ett träd visar dolda kataloger när panelen gör det (`Ctrl+H`).

## Trädet bredvid en panel

`Ctrl+T` sätter ett träd i stället för den panel som inte är aktiv. Det följer den aktiva panelen, och panelen
följer det: när markören stannar på en katalog i trädet visas den katalogen i panelen. När *Byt katalog
automatiskt* inte är ikryssad på sidan [Filpaneler](settings.md#filpaneler) i inställningarna gör bara `Enter`
det.

![Katalogträdet i en panels ställe, med katalogens sökväg och dess filer räknade under det](shots/tree-panel.svg)

## Byt katalog

`Alt+T` öppnar ett träd i en dialogruta där du väljer den aktiva panelens katalog. *NyKat* skapar en katalog under
markören, och *Läs om* läser in trädet igen.

![Dialogrutan Välj katalog: trädet till vänster med markören på src, och dess knappar till höger](shots/change-directory.svg)

## Trädfönstret

![Fönstret Katalogträd: projektets kataloger, src öppnad och under markören, och antalet filer i den och deras storlek längst ned](shots/tree-window.svg)

*Disk > Katalogträd* öppnar trädet i ett eget fönster på skrivbordet, som förblir öppet medan du arbetar på annat
håll. `Enter` på en katalog skickar den aktiva filhanterarens aktiva panel dit. Fönstret har en egen meny *Träd*,
med *Läs om* (`Ctrl+R`), *Snabbsökning* (`Ctrl+S`) och *Stäng*; `Esc` stänger det också.

## Katalogstorlekar

*Disk > Katalogstorlekar* mäter den aktiva panelens katalog och listar innehållet efter storlek, så att du kan se
vad som tar plats.

![Fönstret Katalogstorlekar: varje posts storlek, dess andel som en stapel och hur många poster den innehåller, störst först](shots/directory-sizes.svg)

| Tangent | Vad den gör |
|---|---|
| `Enter`, `Right` | Går in i en katalog |
| `Backspace`, `Left` | Går ut igen |
| `Ctrl+N`, `Ctrl+S`, `Ctrl+E` | Sorterar efter namn, storlek, antal poster; en gång till vänder på ordningen |
| `Ctrl+A` | Växlar mellan innehållets storlek och det utrymme som tas på disken |
| `F8`, `Del` | Raderar, som i en panel |
| `Ctrl+R` | Mäter igen |
