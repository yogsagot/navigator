# Reversi

Un juego de tablero para dos bandos, negras y blancas. Juegue contra el ordenador o contra otra persona en el mismo
teclado. Elija `≡ > Juegos > Reversi`.

## Las reglas

Cada jugada coloca una ficha de su color en una casilla vacía de modo que encierre una línea recta (horizontal,
vertical o diagonal) de fichas del otro bando entre ella y otra ficha suya. Cada ficha encerrada se da la vuelta y
pasa a su color. Empiezan las negras. Un bando sin jugada pasa; cuando ninguno de los dos puede mover, la partida
termina y gana el bando con más fichas.

## Cómo se juega

Las casillas donde puede jugar están marcadas con un punto pequeño.

| Tecla | Qué hace |
|---|---|
| Flechas | Mueven el cursor |
| `Enter`, `Space` | Juega en la casilla del cursor |
| `Ctrl+Z`, `Alt+Backspace` | Deshacer: contra el ordenador, hasta su última jugada |
| `F2` | Nuevo: una partida nueva |
| `F4` | Su récord contra el ordenador |
| `F5` | Configurar |
| `Esc` | Cierra la ventana |

Un clic en una casilla juega allí. Las fichas de cada bando se cuentan encima del tablero. Debajo, la ventana indica
a quién le toca mover, en qué casilla jugó el ordenador, cuándo pasa un bando y quién ha ganado. La última jugada del
ordenador se muestra en otro color.

## Récord

Las partidas que ha ganado, perdido y empatado contra el ordenador se guardan para cada nivel.

## Configurar

| Opción | Qué hace |
|---|---|
| Rival | El ordenador u Otra persona (se turnan en el teclado) |
| Nivel | Fácil (mira una jugada por delante y no siempre acierta), Normal (tres jugadas por delante), Fuerte (piensa hasta un segundo por jugada, tan lejos como llegue) |
| Juega con | Negras, que empiezan, o Blancas |

Aceptar empieza una partida nueva. Las opciones se guardan en `navigator.ini` en `[plugin_reversi]`.
