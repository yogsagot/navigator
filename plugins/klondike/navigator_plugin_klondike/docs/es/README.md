# Solitario Klondike

El juego de solitario para un jugador. Elija `≡ > Juegos > Solitario Klondike`.

## Las reglas

La baraja se reparte en siete columnas, con la última carta de cada una boca arriba; el resto es el mazo, arriba a la
izquierda. Lleve las 52 cartas a las cuatro bases, arriba a la derecha: cada una empieza con un As y sube en un solo
palo hasta el Rey.

- En las columnas, una carta va sobre otra de un valor más y del otro color (un 7 rojo sobre un 8 negro). Una
  escalera formada así se mueve entera.
- Una columna vacía solo admite un Rey (con lo que tenga encima).
- Cuando se mueven las cartas boca arriba de una columna, la carta que había debajo se descubre.
- El mazo reparte al descarte que tiene al lado, de una carta en una o de tres en tres (véase Configurar); solo se
  puede jugar la carta superior del descarte. Cuando el mazo se vacía, recoge el descarte y vuelve a repartir.

## Cómo se juega

Con el ratón: haga clic en una carta para tomarla, junto con las cartas que tiene encima; haga clic en un montón para
dejarlas allí. Un clic en el mazo roba. Un doble clic envía una carta a su base.

| Tecla | Qué hace |
|---|---|
| `Left`, `Right` | Mueve el cursor de un montón a otro |
| `1`–`7` | Va a esa columna |
| `Up`, `Down` | En una columna, la carta que se toma (y con ella las que están debajo) |
| `Enter` | Toma, o deja en el montón del cursor |
| `Esc` | Devuelve lo que ha tomado (si no ha tomado nada: cierra la ventana) |
| `Space` | Roba del mazo |
| `F`, `Ins` | Envía la carta del cursor a su base |
| `Ctrl+Z`, `Alt+Backspace` | Deshacer |
| `F3` | Pasar el resto: cuando todas las cartas están boca arriba, todo lo que queda sube solo |
| `F2` | Una nueva partida |
| `F4` | Los resultados |
| `F5` | Configurar |

Lo que ha tomado se muestra en amarillo. Las cartas boca abajo de una columna se pliegan en una sola carta con su
número. Los movimientos y el tiempo se muestran encima de la mesa; el reloj empieza con su primer movimiento y se
detiene mientras usted está en otra ventana.

## Récord

Para cada forma de robar: las partidas jugadas y ganadas, la victoria más rápida y la victoria con menos movimientos.
Una partida cuenta como jugada en cuanto ha hecho un movimiento en ella.

## Configurar

*Robar*: *Una carta cada vez* o *Tres cartas cada vez (más difícil)*. Aceptar vuelve a repartir. Se guarda en
`navigator.ini` como `draw` en `[plugin_klondike]`.
