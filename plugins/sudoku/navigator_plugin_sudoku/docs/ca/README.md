# Sudoku

Ompliu la graella de manera que cada fila, cada columna i cada bloc de 3 × 3 contingui les xifres de l'1 al 9 una sola
vegada cadascuna. Trieu `≡ > Jocs > Sudoku`. Cada sudoku es genera de nou i té exactament una solució.

## Com es juga

| Tecla | Què fa |
|---|---|
| Fletxes | Mouen el cursor (passada una vora, tornen per l'altre costat) |
| `1`–`9` | Entra la xifra; la mateixa xifra un altre cop l'esborra |
| `Del`, `Backspace`, `0` | Buida la casella |
| `Ins`, `P` | Activa o desactiva el Mode llapis: aleshores les xifres fan notes |
| `Alt+1`–`Alt+9` | Una nota, en qualsevol dels dos modes |
| `F3` | Una pista |
| `F6` | Comprova |
| `Ctrl+Z`, `Alt+Backspace` / `Ctrl+Y` | Desfés / Refés |
| `F2` | Un nou sudoku |
| `F4` | Els millors temps |
| `F5` | Configura |
| `Esc` | Tanca la finestra |

Un clic tria una casella. Les xifres pròpies del sudoku són en negreta i no es poden canviar. Una xifra que xoca amb
una altra de la seva fila, columna o bloc es mostra en vermell, i es marquen totes les caselles que contenen la xifra
del cursor.

**Notes**: xifres petites en una casella (se'n mostren fins a tres; la línia de sota la graella mostra totes les de la
casella del cursor). Entrar una xifra la treu de les notes del voltant.

**Pista** omple una casella i diu per què: l'única xifra que hi cap, o l'únic lloc que queda per a una xifra a la seva
fila, columna o bloc. **Comprova** marca les caselles entrades malament, fins al vostre moviment següent.

## Tornar a un sudoku

Si tanqueu la finestra, o sortiu de Navigator, amb un sudoku sense acabar, torna tal com el vau deixar (notes, temps i
tot) la propera vegada que obriu Sudoku. `F2` en comença un de nou.

## Millors temps

Es conserven els deu millors temps de cada dificultat. Un sudoku resolt amb una pista no entra a la classificació.

## Configura

| Dificultat | Què cal per resoldre'l |
|---|---|
| Fàcil | Només caselles on hi cap una sola xifra; almenys 36 xifres donades |
| Mitjà | També xifres amb un sol lloc lliure en una fila, columna o bloc |
| Difícil | Més que això: parelles, cadenes o provar una xifra |

D'acord fa un sudoku nou. La dificultat es desa a `navigator.ini` com a `difficulty` sota `[plugin_sudoku]`.
