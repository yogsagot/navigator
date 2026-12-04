# Mappetrær

Et tre viser mapper med mappene inni dem rykket inn under.

| Tast | Hva den gjør |
|---|---|
| `Up`, `Down` | Flytt markøren |
| `Right` | Åpne mappen og gå inn i den |
| `Left` | Gå til mappen den ligger i |
| `+`, `-` eller `Space` | Åpne eller lukke mappen |
| `*` | Åpne alle mapper |
| `Enter` | Velg mappen |
| `Ctrl+S` | Søk: skriv begynnelsen av et navn; `/` fortsetter inni mappen som ble funnet |

Et tre viser skjulte mapper når panelet gjør det (`Ctrl+H`).

## Treet ved siden av et panel

`Ctrl+T` setter et tre i stedet for panelet som ikke er aktivt. Det følger det aktive panelet, og panelet følger
det: når markøren hviler på en mappe i treet, vises den mappen i panelet. Er *Bytt mappe automatisk* ikke avmerket på
siden [Filpaneler](settings.md#filpaneler) i innstillingene, gjør bare `Enter` det.

![Mappetreet i et panels sted, med mappens sti og antall filer under](shots/tree-panel.svg)

## Bytt mappe

`Alt+T` åpner et tre i en boks, der du kan velge det aktive panelets mappe. *NyMapp* lager en mappe under markøren,
og *Les på nytt* leser treet på nytt.

![Velg mappe-boksen: treet til venstre med markøren på src, og knappene til høyre](shots/change-directory.svg)

## Tre-vinduet

![Mappetre-vinduet: prosjektets mapper, src åpnet og under markøren, og antall filer i den og størrelsen deres nederst](shots/tree-window.svg)

*Disk > Mappetre* åpner treet i et eget vindu på skrivebordet, som blir stående åpent mens du arbeider andre steder.
`Enter` på en mappe sender det aktive filbehandlervinduets aktive panel dit. Vinduet har sin egen meny *Tre*, med
*Les på nytt* (`Ctrl+R`), *Hurtigsøk* (`Ctrl+S`) og *Lukk*; `Esc` lukker det også.

## Mappestørrelser

*Disk > Mappestørrelser* måler det aktive panelets mappe og lister det som ligger i den etter størrelse, slik at du
kan se hva som tar plassen.

![Mappestørrelser-vinduet: hver oppførings størrelse, andelen som en stolpe, og hvor mange oppføringer den rommer, den største først](shots/directory-sizes.svg)

| Tast | Hva den gjør |
|---|---|
| `Enter`, `Right` | Gå inn i en mappe |
| `Backspace`, `Left` | Gå ut igjen |
| `Ctrl+N`, `Ctrl+S`, `Ctrl+E` | Sorter etter navn, størrelse, antall oppføringer; på nytt snur rekkefølgen |
| `Ctrl+A` | Bytt mellom størrelsen på innholdet og plassen det tar på disken |
| `F8`, `Del` | Slett, som i et panel |
| `Ctrl+R` | Mål på nytt |
