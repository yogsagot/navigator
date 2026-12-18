# Sudoku

Completați grila astfel încât fiecare rând, fiecare coloană și fiecare pătrat de 3 × 3 să conțină cifrele de la 1 la 9, fiecare o singură dată. Alegeți `≡ > Jocuri > Sudoku`. Fiecare joc este generat din nou și are exact o soluție.

## Jocul

| Tastă | Ce face |
|---|---|
| Săgeți | Mută cursorul (dincolo de margine, trece pe partea cealaltă) |
| `1`–`9` | Introduce cifra; aceeași cifră din nou o șterge |
| `Del`, `Backspace`, `0` | Golește căsuța |
| `Ins`, `P` | Creion pornit sau oprit: cifrele devin atunci note |
| `Alt+1`–`Alt+9` | O notă, în oricare mod |
| `F3` | Indiciu |
| `F6` | Verificare |
| `Ctrl+Z`, `Alt+Backspace` / `Ctrl+Y` | Anulare / Refacere |
| `F2` | Joc nou |
| `F4` | Recorduri |
| `F5` | Configurare |
| `Esc` | Închide fereastra |

Un clic alege o căsuță. Cifrele date ale jocului sunt îngroșate și nu pot fi schimbate. O cifră care se ciocnește cu alta din rândul, coloana sau pătratul ei este afișată cu roșu, iar fiecare căsuță care conține cifra de la cursor este marcată.

**Note**: cifre mici într-o căsuță (se văd cel mult trei; linia de sub grilă le enumeră pe toate ale căsuței de la cursor). Introducerea unei cifre o scoate din notele din jur.

**Indiciu** completează o căsuță și spune de ce: singura cifră care se potrivește în ea, sau singurul loc rămas pentru o cifră în rândul, coloana sau pătratul ei. **Verificare** marchează căsuțele completate greșit, până la următoarea mutare.

## Revenirea la un joc

Dacă închideți fereastra, sau ieșiți din Navigator, cu un joc neterminat, acesta revine cum l-ați lăsat (note, timp și tot) data viitoare când deschideți Sudoku. `F2` începe în schimb unul nou.

## Recorduri

Pentru fiecare dificultate se păstrează cei mai buni zece timpi. Un joc rezolvat cu un indiciu nu intră în clasament.

## Configurare

| Dificultate | Ce cere rezolvarea |
|---|---|
| Ușor | Doar căsuțe în care se potrivește o singură cifră; cel puțin 36 de cifre date |
| Mediu | Și cifre cu un singur loc rămas într-un rând, o coloană sau un pătrat |
| Greu | Mai mult de atât: perechi, lanțuri sau încercarea unei cifre |

OK creează un joc nou. Dificultatea este păstrată în `navigator.ini` ca `difficulty` sub `[plugin_sudoku]`.
