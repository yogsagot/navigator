# Mappetræer

Et træ viser mapper med dem, der ligger inde i dem, indrykket nedenunder.

| Tast | Hvad den gør |
|---|---|
| `Up`, `Down` | Flyt markøren |
| `Right` | Åbn mappen og gå ind i den |
| `Left` | Gå til den mappe, den ligger i |
| `+`, `-` eller `Space` | Åbn eller luk mappen |
| `*` | Åbn alle mapper |
| `Enter` | Vælg mappen |
| `Ctrl+S` | Søg: skriv begyndelsen af et navn; `/` fortsætter inde i den fundne mappe |

Et træ viser skjulte mapper, når panelet gør det (`Ctrl+H`).

## Træet ved siden af et panel

`Ctrl+T` sætter et træ i stedet for det panel, der ikke er aktivt. Det følger det aktive panel, og panelet følger
det: når markøren hviler på en mappe i træet, vises den mappe i panelet. Hvis *Skift mappe automatisk* ikke er
afkrydset på siden [Filpaneler](settings.md#filpaneler) i indstillingerne, gør kun `Enter` det.

![Mappetræet i et paneles sted, med mappens sti og dens antal filer under sig](shots/tree-panel.svg)

## Skift mappe

`Alt+T` åbner et træ i en boks, hvor du kan vælge det aktive panels mappe. *NyMap* opretter en mappe under
markøren, og *Genindlæs* læser træet igen.

![Boksen Vælg mappe: træet til venstre med markøren på src og dets knapper til højre](shots/change-directory.svg)

## Trævinduet

![Vinduet Mappetræ: projektets mapper, src åbnet og under markøren, og antallet af filer i den og deres størrelse nederst](shots/tree-window.svg)

*Disk > Mappetræ* åbner træet i et vindue for sig selv på skrivebordet, som forbliver åbent, mens du arbejder
andre steder. `Enter` på en mappe sender den aktive filhåndterings aktive panel derhen. Vinduet har sin egen menu
*Træ* med *Genindlæs* (`Ctrl+R`), *Hurtigsøgning* (`Ctrl+S`) og *Luk*; `Esc` lukker det også.
