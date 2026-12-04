# A calculadora

`Ctrl+F6`, ou *Utilidades > Calculadora*, abre a calculadora. Escriba unha expresión na liña e o seu valor calcúlase
mentres escribe. `Enter` avalíaa: a expresión vai ao historial da liña e o valor queda seleccionado, de modo que
un díxito inicia un cálculo novo e un operador continúa a partir do valor.

![A cara Simple da calculadora, cunha expresión na súa liña e o valor debaixo](shots/calculator.svg)

## As catro caras

A calculadora ten catro caras, que se escollen na faixa da parte superior, no menú *Calculadora*, ou premendo de
novo `Ctrl+F6` para ir á seguinte. Lembra a cara que usou por última vez.

- *Simple* é unha calculadora de peto: díxitos e as catro operacións.
- *Clásica* mostra o valor en cinco formas á vez: decimal, hexadecimal, binario, octal e notación científica.
- *Científica* engade funcións, a elección dunha unidade de ángulo, unha memoria e a última resposta.
- *Programación* traballa con números enteiros dun tamaño elixido, en catro bases.

En *Simple*, *Científica* e *Programación* un teclado de teclas baixo a liña escribe nela, como o fai o teclado. Unha
tecla de función envolve o número anterior ao cursor: `9` e despois `√` dá `SQRT(9)`.

## Expresións

| Escriba | Que é |
|---|---|
| `12`, `1.5`, `.5`, `1E+3` | Números |
| `$FF`, `0FFh`, `0x1F` | Números hexadecimais |
| `101b`, `0b101` | Números binarios |
| `17o` | Un número octal |
| `+`, `-`, `*`, `/` | As catro operacións |
| `^` | Unha potencia: `2^10` |
| `%` | O resto de dividir dous números enteiros |
| `&`, `\|`, `\`, `~` | E, ou, ou exclusivo e non, bit a bit |
| `<<`, `>>` | Desprazamentos |
| `=`, `<>`, `<`, `>`, `<=`, `>=` | Comparacións, que dan 1 ou 0 |
| `&&`, `\|\|` | E, ou de dúas verdades |
| `(`, `)` | Parénteses |
| `PI` | O número π |

As maiúsculas e as minúsculas son o mesmo. A multiplicación e a división van antes que a suma e a resta, e a
potencia antes que todas.

As funcións son `SIN`, `COS`, `TAN`, `CTAN`, `ARCTAN`, `SQR` (o cadrado), `SQRT` (a raíz cadrada), `LN`, `LG` (o
logaritmo en base dez), `EXP`, `SIGN` e `IF(condición, a, b)`, que é `a` cando a condición é certa e `b` en caso
contrario.

## Clásica

![A cara Clásica: a expresión 2*(3+4) e o seu valor 14 en decimal, hexadecimal, binario, octal e forma exponencial, con Copia como para escoller cal se copia](shots/calculator-classic.svg)

As cinco liñas mostran o valor en cada forma; un número que non é enteiro mostra a súa parte enteira en
hexadecimal, binario e octal.

- *Avaliar* calcula a expresión, como o fai `Enter`.
- *Copia como* escolle a forma, e *Copiar* pon o valor no portapapeis nesa forma.
- *Pechar* pecha a calculadora.

## Científica

![A cara Científica: sqrt(2)*sin(45) calculado en graos como 1, con Graos, Radiáns e Gon e o teclado de funcións](shots/calculator-scientific.svg)

- *Graos*, *Radiáns* e *Gon* escollen a unidade que toman e dan as funcións trigonométricas.
- Máis funcións: `ASIN`, `ACOS`, `ATAN`, `SINH`, `COSH`, `TANH`, `ABS`, `CBRT`, `ROOT(x, n)`, `LOG`, `LOG2`,
  `FACT`, e `!` despois dun número para o seu factorial. `E` é o número e.
- `ANS`, ou a tecla *Ans*, é o último valor avaliado.
- As teclas de memoria: *MS* garda o valor, *MR* recupéreo, *M+* e *M−* súmanlle e réstanlle, e *MC* bórrao.
- *2nd* e *hyp* cambian o que escriben as teclas de función: as funcións inversas e as hiperbólicas.

## Programación

![A cara Programación: 255*3+1 mostrado como 2FE, 766, 1 376 e 10 1111 1110 nas catro bases, o tamaño da palabra, Con signo e o teclado de díxitos hexadecimais e operacións de bits](shots/calculator-programming.svg)

- *HEX*, *DEC*, *OCT* e *BIN* escollen a base na que escribe os números. O valor móstrase nas catro.
- *QWORD*, *DWORD*, *WORD* e *BYTE* escollen o tamaño do número: 64, 32, 16 ou 8 bits. Un resultado que non cabe
  córtase a ese tamaño.
- *Con signo* le o número como con signo. Se non está marcado, nunca é negativo.
- A división dá un número enteiro.
- As operacións tamén se poden escribir como palabras: `AND`, `OR`, `XOR`, `NAND`, `NOR`, `NOT`, `MOD`, `SHL`,
  `SHR`, `SAR`, `ROL` e `ROR`.
- *Teclado de bits*, no menú *Calculadora*, mostra os 64 bits no lugar das teclas. Un clic ou `Space` inverte un
  bit.

## Teclas

| Tecla | Que fai |
|---|---|
| `Enter` | Avaliar |
| `Ctrl+F6` | A cara seguinte |
| `Ctrl+1` a `Ctrl+4` | Simple, Clásica, Científica, Programación, onde o terminal envía estas teclas |
| `Down` na liña | O historial de expresións |
| `Esc` | Pechar a calculadora |
