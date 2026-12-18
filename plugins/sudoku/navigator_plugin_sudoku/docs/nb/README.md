# Sudoku

Fyll ut rutenettet slik at hver rad, hver kolonne og hver 3 × 3-boks inneholder sifrene 1 til 9 én gang hver. Velg `≡ > Spill > Sudoku-spill`. Hver sudoku lages ny og har nøyaktig én løsning.

## Spille

| Tast | Hva den gjør |
|---|---|
| Piltaster | Flytter markøren (forbi en kant, rundt til den andre siden) |
| `1`–`9` | Fører inn sifferet; det samme sifferet en gang til fjerner det |
| `Del`, `Backspace`, `0` | Tømmer ruten |
| `Ins`, `P` | Blyantmodus på eller av: sifrene blir da notater |
| `Alt+1`–`Alt+9` | Et notat, i begge moduser |
| `F3` | Hint |
| `F6` | Sjekk |
| `Ctrl+Z`, `Alt+Backspace` / `Ctrl+Y` | Angre / Gjør om |
| `F2` | Ny sudoku |
| `F4` | Beste tider |
| `F5` | Oppsett |
| `Esc` | Lukker vinduet |

Et klikk velger en rute. Sudokuens egne sifre er uthevet og kan ikke endres. Et siffer som kolliderer med et annet i samme rad, kolonne eller boks, vises i rødt, og alle ruter som inneholder sifferet ved markøren, er merket.

**Notater**: små sifre i en rute (opptil tre vises; linjen under rutenettet viser alle for ruten ved markøren). Når du fører inn et siffer, fjernes det fra notatene rundt.

**Hint** fyller ut én rute og forteller hvorfor: det eneste sifferet som passer der, eller den eneste plassen som er igjen for et siffer i raden, kolonnen eller boksen. **Sjekk** merker rutene som er fylt ut feil, fram til neste trekk.

## Komme tilbake til en sudoku

Lukker du vinduet, eller avslutter Navigator, med en uferdig sudoku, kommer den tilbake slik du forlot den (notater, tid og alt) neste gang du åpner Sudoku. `F2` starter en ny i stedet.

## Beste tider

De ti beste tidene tas vare på for hver vanskelighetsgrad. En sudoku løst med hint kommer ikke på listen.

## Oppsett

| Vanskelighetsgrad | Hva som skal til for å løse den |
|---|---|
| Lett | Bare ruter der ett eneste siffer passer; minst 36 sifre gitt |
| Middels | Også sifre med bare én plass igjen i en rad, kolonne eller boks |
| Vanskelig | Mer enn det: par, kjeder eller å prøve et siffer |

OK lager en ny sudoku. Den lagres i `navigator.ini` som `difficulty` under `[plugin_sudoku]`.
