# A calculadora

`Ctrl+F6`, ou *Utilitários > Calculadora*, abre a calculadora. Você digita uma expressão na linha, e o valor é
calculado enquanto você digita. `Enter` a avalia: a expressão vai para o histórico da linha e o valor fica
selecionado, de modo que um dígito começa um novo cálculo e um operador continua a partir do valor.

![O modo Simples da calculadora, com uma expressão na linha e o valor abaixo dela](shots/calculator.svg)

## Os quatro modos

A calculadora tem quatro modos, escolhidos na faixa do topo, no menu *Calculadora*, ou pressionando `Ctrl+F6` de
novo para ir ao próximo. Ela lembra o último modo que você usou.

- *Simples* é uma calculadora de bolso: dígitos e as quatro operações.
- *Clássica* mostra o valor em cinco formas ao mesmo tempo: decimal, hexadecimal, binário, octal e notação
  científica.
- *Científica* acrescenta funções, a escolha da unidade de ângulo, uma memória e a última resposta.
- *Programação* trabalha com números inteiros de um tamanho escolhido, em quatro bases.

Em *Simples*, *Científica* e *Programação*, um teclado de botões abaixo da linha digita nela, como o teclado do
computador. Uma tecla de função envolve o número antes do cursor: `9` e depois `√` dá `SQRT(9)`.

## Expressões

| Você escreve | O que é |
|---|---|
| `12`, `1.5`, `.5`, `1E+3` | Números |
| `$FF`, `0FFh`, `0x1F` | Números hexadecimais |
| `101b`, `0b101` | Números binários |
| `17o` | Um número octal |
| `+`, `-`, `*`, `/` | As quatro operações |
| `^` | Uma potência: `2^10` |
| `%` | O resto da divisão de dois números inteiros |
| `&`, `\|`, `\`, `~` | E, ou, ou exclusivo e não bit a bit |
| `<<`, `>>` | Deslocamentos |
| `=`, `<>`, `<`, `>`, `<=`, `>=` | Comparações, que dão 1 ou 0 |
| `&&`, `\|\|` | E, ou de dois valores lógicos |
| `(`, `)` | Parênteses |
| `PI` | O número π |

Letras maiúsculas e minúsculas são iguais. Multiplicação e divisão vêm antes de adição e subtração, e a potência
antes de todas elas.

As funções são `SIN`, `COS`, `TAN`, `CTAN`, `ARCTAN`, `SQR` (o quadrado), `SQRT` (a raiz quadrada), `LN`, `LG`
(o logaritmo na base dez), `EXP`, `SIGN`, e `IF(condition, a, b)`, que é `a` quando a condição é verdadeira e `b`
caso contrário.

## Clássica

![O modo Clássica: a expressão 2*(3+4) e seu valor 14 nas formas decimal, hexadecimal, binária, octal e exponencial, com Copiar escolhendo qual delas é copiada](shots/calculator-classic.svg)

As cinco linhas mostram o valor em cada forma; um número que não é inteiro mostra sua parte inteira em
hexadecimal, binário e octal.

- *Avaliar* calcula a expressão, como `Enter`.
- O grupo *Copiar* escolhe a forma, e o botão *Copiar* coloca o valor na área de transferência nessa forma.
- *Fechar* fecha a calculadora.

## Científica

![O modo Científica: sqrt(2)*sin(45) calculado em graus como 1, com Graus, Rad e Grad e o teclado de funções](shots/calculator-scientific.svg)

- *Graus*, *Rad* e *Grad* escolhem a unidade que as funções trigonométricas recebem e devolvem.
- Mais funções: `ASIN`, `ACOS`, `ATAN`, `SINH`, `COSH`, `TANH`, `ABS`, `CBRT`, `ROOT(x, n)`, `LOG`, `LOG2`,
  `FACT`, e `!` depois de um número para o seu fatorial. `E` é o número e.
- `ANS`, ou a tecla *Ans*, é o último valor avaliado.
- As teclas de memória: *MS* guarda o valor, *MR* o recupera, *M+* e *M−* somam a ele e subtraem dele, e *MC* o
  apaga.
- *2nd* e *hyp* mudam o que as teclas de função digitam: as funções inversas, e as hiperbólicas.

## Programação

![O modo Programação: 255*3+1 mostrado como 2FE, 766, 1 376 e 10 1111 1110 nas quatro bases, o tamanho da palavra, Com sinal, e o teclado de dígitos hexadecimais e operações de bits](shots/calculator-programming.svg)

- *HEX*, *DEC*, *OCT* e *BIN* escolhem a base em que você digita os números. O valor é mostrado nas quatro.
- *QWORD*, *DWORD*, *WORD* e *BYTE* escolhem o tamanho do número: 64, 32, 16 ou 8 bits. Um resultado que não
  cabe é cortado para esse tamanho.
- *Com sinal* lê o número como tendo sinal. Desmarcada, ele nunca é negativo.
- A divisão dá um número inteiro.
- As operações também podem ser escritas como palavras: `AND`, `OR`, `XOR`, `NAND`, `NOR`, `NOT`, `MOD`, `SHL`,
  `SHR`, `SAR`, `ROL` e `ROR`.
- *Teclado de bits*, no menu *Calculadora*, mostra os 64 bits no lugar das teclas. Um clique ou `Space` inverte um
  bit.

## Teclas

| Tecla | O que faz |
|---|---|
| `Enter` | Avaliar |
| `Ctrl+F6` | O próximo modo |
| `Ctrl+1` a `Ctrl+4` | Simples, Clássica, Científica, Programação, onde o terminal envia essas teclas |
| `Down` na linha | O histórico de expressões |
| `Esc` | Fechar a calculadora |
