# Sudoku

Rellene la cuadrícula de modo que cada fila, cada columna y cada bloque de 3 × 3 contenga los dígitos del 1 al 9 una
vez cada uno. Elija `≡ > Juegos > Sudoku`. Cada sudoku se genera de nuevo y tiene exactamente una solución.

## Cómo se juega

| Tecla | Qué hace |
|---|---|
| Flechas | Mueven el cursor (pasado un borde, sigue por el lado opuesto) |
| `1`–`9` | Escribe el dígito; el mismo dígito otra vez lo borra |
| `Del`, `Backspace`, `0` | Vacía la casilla |
| `Ins`, `P` | Activa o desactiva el Modo lápiz: los dígitos pasan entonces a ser notas |
| `Alt+1`–`Alt+9` | Una nota, en cualquiera de los dos modos |
| `F3` | Una pista |
| `F6` | Comprobar |
| `Ctrl+Z`, `Alt+Backspace` / `Ctrl+Y` | Deshacer / Rehacer |
| `F2` | Un sudoku nuevo |
| `F4` | Los mejores tiempos |
| `F5` | Configurar |
| `Esc` | Cierra la ventana |

Un clic elige una casilla. Los dígitos propios del sudoku están en negrita y no se pueden cambiar. Un dígito que choca
con otro de su fila, columna o bloque se muestra en rojo, y se marca cada casilla que contiene el dígito bajo el cursor.

**Notas**: dígitos pequeños en una casilla (se muestran hasta tres; la línea bajo la cuadrícula enumera todas las de la
casilla del cursor). Escribir un dígito lo quita de las notas de su alrededor.

**Pista** rellena una casilla y dice por qué: el único dígito que cabe en ella, o el único sitio que le queda a un
dígito en su fila, columna o bloque. **Comprobar** marca las casillas mal rellenadas, hasta su siguiente jugada.

## Volver a un sudoku

Cierre la ventana, o salga de Navigator, con un sudoku sin terminar, y volverá tal como lo dejó (notas, tiempo y todo)
la próxima vez que abra Sudoku. `F2` empieza uno nuevo en su lugar.

## Mejores tiempos

Se guardan los diez mejores tiempos de cada dificultad. Un sudoku resuelto con una pista no entra en la clasificación.

## Configurar

| Dificultad | Qué hace falta para resolverlo |
|---|---|
| Fácil | Solo casillas en las que cabe un único dígito; al menos 36 dígitos dados |
| Medio | También dígitos a los que les queda un solo sitio en una fila, columna o bloque |
| Difícil | Más que eso: parejas, cadenas o probar un dígito |

Aceptar crea un sudoku nuevo. Se guarda en `navigator.ini` como `difficulty` en `[plugin_sudoku]`.
