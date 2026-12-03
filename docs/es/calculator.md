# La calculadora

`Ctrl+F6`, o *Utilidades > Calculadora*, abre la calculadora. Usted escribe una expresión en la línea, y su valor se
calcula mientras escribe. `Enter` la evalúa: la expresión pasa al historial de la línea y el valor queda
seleccionado, de modo que una cifra empieza un cálculo nuevo y un operador continúa a partir del valor.

![La cara Simple de la calculadora, con una expresión en su línea y el valor debajo](shots/calculator.svg)

## Las cuatro caras

La calculadora tiene cuatro caras, que se eligen en la franja de su parte superior, en el menú *Calculadora*, o
pulsando `Ctrl+F6` otra vez para pasar a la siguiente. Recuerda la última cara que usted usó.

- *Simple* es una calculadora de bolsillo: cifras y las cuatro operaciones.
- *Clásica* muestra el valor en cinco formas a la vez: decimal, hexadecimal, binaria, octal y notación científica.
- *Científica* añade funciones, una elección de unidad de ángulo, una memoria y la última respuesta.
- *Programación* trabaja con números enteros de un tamaño elegido, en cuatro bases.

En *Simple*, *Científica* y *Programación*, un teclado bajo la línea escribe en ella, como lo hace el teclado del
ordenador. Una tecla de función envuelve el número que hay antes del cursor: `9` y luego `√` da `SQRT(9)`.

## Expresiones

| Lo que escribe | Qué es |
|---|---|
| `12`, `1.5`, `.5`, `1E+3` | Números |
| `$FF`, `0FFh`, `0x1F` | Números hexadecimales |
| `101b`, `0b101` | Números binarios |
| `17o` | Un número octal |
| `+`, `-`, `*`, `/` | Las cuatro operaciones |
| `^` | Una potencia: `2^10` |
| `%` | El resto de dividir dos números enteros |
| `&`, `\|`, `\`, `~` | Y, o, o exclusivo y negación bit a bit |
| `<<`, `>>` | Desplazamientos |
| `=`, `<>`, `<`, `>`, `<=`, `>=` | Comparaciones, que dan 1 o 0 |
| `&&`, `\|\|` | Y, o de dos valores de verdad |
| `(`, `)` | Paréntesis |
| `PI` | El número π |

Las mayúsculas y las minúsculas son iguales. La multiplicación y la división van antes que la suma y la resta, y la
potencia antes que todas ellas.

Las funciones son `SIN`, `COS`, `TAN`, `CTAN`, `ARCTAN`, `SQR` (el cuadrado), `SQRT` (la raíz cuadrada), `LN`, `LG`
(el logaritmo en base diez), `EXP`, `SIGN` e `IF(condition, a, b)`, que es `a` cuando la condición es verdadera y
`b` en caso contrario.

## Clásica

![La cara Clásica: la expresión 2*(3+4) y su valor 14 en forma decimal, hexadecimal, binaria, octal y exponencial, con Copia como eligiendo cuál se copia](shots/calculator-classic.svg)

Las cinco líneas muestran el valor en cada forma; un número que no es entero muestra su parte entera en
hexadecimal, binario y octal.

- *Evaluar* calcula la expresión, como lo hace `Enter`.
- *Copia como* elige la forma, y *Copiar* pone el valor en el portapapeles en esa forma.
- *Cerrar* cierra la calculadora.

## Científica

![La cara Científica: sqrt(2)*sin(45) calculado en grados como 1, con Grad, Rad y Gona y el teclado de funciones](shots/calculator-scientific.svg)

- *Grad*, *Rad* y *Gona* eligen la unidad que toman y dan las funciones trigonométricas.
- Más funciones: `ASIN`, `ACOS`, `ATAN`, `SINH`, `COSH`, `TANH`, `ABS`, `CBRT`, `ROOT(x, n)`, `LOG`, `LOG2`,
  `FACT`, y `!` tras un número para su factorial. `E` es el número e.
- `ANS`, o la tecla *Ans*, es el último valor evaluado.
- Las teclas de memoria: *MS* guarda el valor, *MR* lo recupera, *M+* y *M−* le suman y le restan, y *MC* la
  borra.
- *2nd* y *hyp* cambian lo que escriben las teclas de función: las funciones inversas y las hiperbólicas.

## Programación

![La cara Programación: 255*3+1 mostrado como 2FE, 766, 1 376 y 10 1111 1110 en las cuatro bases, el tamaño de palabra, Con signo, y el teclado de cifras hexadecimales y operaciones de bits](shots/calculator-programming.svg)

- *HEX*, *DEC*, *OCT* y *BIN* eligen la base en que se escriben los números. El valor se muestra en las cuatro.
- *QWORD*, *DWORD*, *WORD* y *BYTE* eligen el tamaño del número: 64, 32, 16 u 8 bits. Un resultado que no cabe se
  recorta a ese tamaño.
- *Con signo* lee el número como número con signo. Sin marcar, nunca es negativo.
- La división da un número entero.
- Las operaciones también pueden escribirse como palabras: `AND`, `OR`, `XOR`, `NAND`, `NOR`, `NOT`, `MOD`, `SHL`,
  `SHR`, `SAR`, `ROL` y `ROR`.
- *Teclado de bits*, en el menú *Calculadora*, muestra los 64 bits en lugar de las teclas. Un clic o `Space`
  invierte un bit.

## Teclas

| Tecla | Qué hace |
|---|---|
| `Enter` | Evaluar |
| `Ctrl+F6` | La cara siguiente |
| `Ctrl+1` a `Ctrl+4` | Simple, Clásica, Científica, Programación, donde el terminal envía estas teclas |
| `Down` en la línea | El historial de expresiones |
| `Esc` | Cerrar la calculadora |
