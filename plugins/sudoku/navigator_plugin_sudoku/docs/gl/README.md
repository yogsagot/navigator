# Sudoku

Encha a cuadrícula de modo que cada fila, cada columna e cada bloque de 3 × 3 conteña os díxitos do 1 ao 9 unha vez
cada un. Escolla `≡ > Xogos > Sudoku`. Cada sudoku xérase de novo e ten exactamente unha solución.

## Xogar

| Tecla | Que fai |
|---|---|
| Frechas | Moven o cursor (ao pasar dun bordo, dan a volta ao outro lado) |
| `1`–`9` | Escribe o díxito; o mesmo díxito outra vez bórrao |
| `Del`, `Backspace`, `0` | Baleira a cela |
| `Ins`, `P` | Activa ou desactiva o Modo lapis: os díxitos fan entón notas |
| `Alt+1`–`Alt+9` | Unha nota, en calquera dos modos |
| `F3` | Unha pista |
| `F6` | Comprobar |
| `Ctrl+Z`, `Alt+Backspace` / `Ctrl+Y` | Desfacer / refacer |
| `F2` | Un novo sudoku |
| `F4` | Os mellores tempos |
| `F5` | Configurar |
| `Esc` | Pecha a xanela |

Un clic escolle unha cela. Os díxitos propios do sudoku aparecen en negriña e non se poden cambiar. Un díxito que
choca con outro da súa fila, columna ou bloque móstrase en vermello, e márcanse todas as celas que conteñen o díxito
do cursor.

**Notas**: díxitos pequenos nunha cela (móstranse ata tres; a liña baixo a cuadrícula lista todas as da cela do
cursor). Escribir un díxito quítao das notas ao seu arredor.

**Pista** enche unha cela e di por que: o único díxito que cabe nela, ou o único sitio que lle queda a un díxito na
súa fila, columna ou bloque. **Comprobar** marca as celas mal escritas, ata o seu seguinte movemento.

## Volver a un sudoku

Se pecha a xanela, ou sae de Navigator, cun sudoku sen rematar, volve tal como o deixou (notas, tempo e todo) a
próxima vez que abra Sudoku. `F2` comeza un novo no seu lugar.

## Mellores tempos

Gárdanse os dez mellores tempos de cada dificultade. Un sudoku resolto cunha pista non entra na clasificación.

## Configurar

| Dificultade | Que require resolvelo |
|---|---|
| Fácil | Só celas onde cabe un único díxito; polo menos 36 díxitos dados |
| Medio | Tamén díxitos cun só sitio libre nunha fila, columna ou bloque |
| Difícil | Máis ca iso: parellas, cadeas ou probar un díxito |

Aceptar crea un novo sudoku. Gárdase en `navigator.ini` como `difficulty` en `[plugin_sudoku]`.
