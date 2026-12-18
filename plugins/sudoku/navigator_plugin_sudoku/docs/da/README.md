# Sudoku

Udfyld diagrammet, så hver række, hver kolonne og hver 3 × 3-boks indeholder cifrene 1 til 9 én gang hver. Vælg
`≡ > Spil > Sudoku-spil`. Hver opgave laves ny og har præcis én løsning.

## Sådan spiller du

| Tast | Hvad den gør |
|---|---|
| Piletasterne | Flyt markøren (ud over en kant og rundt til den anden side) |
| `1`–`9` | Skriv cifferet; samme ciffer igen sletter det |
| `Del`, `Backspace`, `0` | Ryd feltet |
| `Ins`, `P` | Blyantstilstand til eller fra: cifre bliver så til noter |
| `Alt+1`–`Alt+9` | En note, i begge tilstande |
| `F3` | Et hint |
| `F6` | Tjek |
| `Ctrl+Z`, `Alt+Backspace` / `Ctrl+Y` | Fortryd / Gentag |
| `F2` | Et nyt spil |
| `F4` | De bedste tider |
| `F5` | Opsæt |
| `Esc` | Luk vinduet |

Et klik vælger et felt. Opgavens egne cifre er fede og kan ikke ændres. Et ciffer, der støder sammen med et andet i sin
række, kolonne eller boks, vises med rødt, og alle felter med cifferet ved markøren markeres.

**Noter**: små cifre i et felt (højst tre vises; linjen under diagrammet viser alle noterne i markørens felt). Når et
ciffer skrives, fjernes det fra noterne omkring det.

**Hint** udfylder ét felt og siger hvorfor: det eneste ciffer, der passer i det, eller det eneste sted tilbage til et
ciffer i dets række, kolonne eller boks. **Tjek** markerer de forkert udfyldte felter indtil dit næste træk.

## Tilbage til en opgave

Lukker du vinduet eller afslutter Navigator med en uløst opgave, kommer den tilbage, som du forlod den (noter, tid og
det hele), næste gang du åbner Sudoku. `F2` starter i stedet en ny.

## Bedste tider

De ti bedste tider gemmes for hver sværhedsgrad. En opgave løst med et hint kommer ikke på listen.

## Opsæt

| Sværhedsgrad | Hvad det kræver at løse den |
|---|---|
| Let | Kun felter, hvor ét ciffer alene passer; mindst 36 givne cifre |
| Mellem | Også cifre med kun ét sted tilbage i en række, kolonne eller boks |
| Svær | Mere end det: par, kæder eller at prøve et ciffer |

OK laver en ny opgave. Sværhedsgraden gemmes i `navigator.ini` som `difficulty` under `[plugin_sudoku]`.
