# La calculadora

`Ctrl+F6`, o *Utilitats > Calculadora*, obre la calculadora. Escriviu una expressió a la línia i el seu valor es calcula mentre teclegeu. `Enter` l'avalua: l'expressió passa a l'historial de la línia i el valor queda seleccionat, de manera que un dígit comença un càlcul nou i un operador continua des del valor.

![La cara Simple de la calculadora, amb una expressió a la línia i el valor a sota](shots/calculator.svg)

## Les quatre cares

La calculadora té quatre cares, que es trien a la franja de dalt, al menú *Calculadora* o prement `Ctrl+F6` de nou per passar a la següent. Recorda l'última cara que heu usat.

- *Simple* és una calculadora de butxaca: dígits i les quatre operacions.
- *Clàssica* mostra el valor alhora en cinc formes: decimal, hexadecimal, binari, octal i notació científica.
- *Científica* afegeix funcions, l'elecció d'una unitat d'angle, una memòria i l'última resposta.
- *Programació* treballa amb nombres enters d'una mida triada, en quatre bases.

A *Simple*, *Científica* i *Programació*, un teclat de tecles sota la línia hi escriu, igual que el teclat de l'ordinador. Una tecla de funció envolta el nombre que hi ha abans del cursor: `9` i després `√` donen `SQRT(9)`.

## Expressions

| Escriviu | Què és |
|---|---|
| `12`, `1.5`, `.5`, `1E+3` | Nombres |
| `$FF`, `0FFh`, `0x1F` | Nombres hexadecimals |
| `101b`, `0b101` | Nombres binaris |
| `17o` | Un nombre octal |
| `+`, `-`, `*`, `/` | Les quatre operacions |
| `^` | Una potència: `2^10` |
| `%` | El residu de dividir dos nombres enters |
| `&`, `\|`, `\`, `~` | I, o, o exclusiu i no, bit a bit |
| `<<`, `>>` | Desplaçaments |
| `=`, `<>`, `<`, `>`, `<=`, `>=` | Comparacions, que donen 1 o 0 |
| `&&`, `\|\|` | I, o de dues veritats |
| `(`, `)` | Parèntesis |
| `PI` | El nombre π |

Les majúscules i les minúscules són el mateix. La multiplicació i la divisió van abans que la suma i la resta, i la potència abans que totes.

Les funcions són `SIN`, `COS`, `TAN`, `CTAN`, `ARCTAN`, `SQR` (el quadrat), `SQRT` (l'arrel quadrada), `LN`, `LG` (el logaritme en base deu), `EXP`, `SIGN` i `IF(condició, a, b)`, que val `a` si la condició és certa i `b` altrament.

## Clàssica

![La cara Clàssica: l'expressió 2*(3+4) i el seu valor 14 en forma decimal, hexadecimal, binària, octal i exponencial, amb Copia com triant quina es copia](shots/calculator-classic.svg)

Les cinc línies mostren el valor en cada forma; un nombre que no és enter en mostra la part entera en hexadecimal, binari i octal.

- *Avalua* calcula l'expressió, igual que `Enter`.
- *Copia com* tria la forma, i *Copia* posa el valor al porta-retalls en aquesta forma.
- *Tanca* tanca la calculadora.

## Científica

![La cara Científica: sqrt(2)*sin(45) calculat en graus com a 1, amb Deg, Rad i Grad i el teclat de funcions](shots/calculator-scientific.svg)

- *Deg*, *Rad* i *Grad* trien la unitat que les funcions trigonomètriques prenen i donen.
- Més funcions: `ASIN`, `ACOS`, `ATAN`, `SINH`, `COSH`, `TANH`, `ABS`, `CBRT`, `ROOT(x, n)`, `LOG`, `LOG2`, `FACT` i `!` després d'un nombre per al seu factorial. `E` és el nombre e.
- `ANS`, o la tecla *Ans*, és l'últim valor avaluat.
- Les tecles de memòria: *MS* desa el valor, *MR* el recupera, *M+* i *M−* hi sumen i en resten, i *MC* l'esborra.
- *2nd* i *hyp* canvien el que escriuen les tecles de funció: les funcions inverses i les hiperbòliques.

## Programació

![La cara Programació: 255*3+1 mostrat com 2FE, 766, 1 376 i 10 1111 1110 en les quatre bases, la mida de la paraula, Amb signe i el teclat de dígits hexadecimals i operacions de bits](shots/calculator-programming.svg)

- *HEX*, *DEC*, *OCT* i *BIN* trien la base en què escriviu els nombres. El valor es mostra en les quatre.
- *QWORD*, *DWORD*, *WORD* i *BYTE* trien la mida del nombre: 64, 32, 16 o 8 bits. Un resultat que no hi cap es retalla a aquesta mida.
- *Amb signe* llegeix el nombre com a nombre amb signe. Sense marcar, mai no és negatiu.
- La divisió dóna un nombre enter.
- Les operacions també es poden escriure com a paraules: `AND`, `OR`, `XOR`, `NAND`, `NOR`, `NOT`, `MOD`, `SHL`, `SHR`, `SAR`, `ROL` i `ROR`.
- *Teclat de bits*, al menú *Calculadora*, mostra els 64 bits en lloc de les tecles. Un clic o `Space` en canvia un bit.

## Tecles

| Tecla | Què fa |
|---|---|
| `Enter` | Avalua |
| `Ctrl+F6` | La cara següent |
| `Ctrl+1` a `Ctrl+4` | Simple, Clàssica, Científica, Programació, allà on el terminal envia aquestes tecles |
| `Down` a la línia | L'historial d'expressions |
| `Esc` | Tanca la calculadora |
