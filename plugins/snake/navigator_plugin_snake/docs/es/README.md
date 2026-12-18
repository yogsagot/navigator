# Serpiente

Guíe una serpiente por un campo hasta su comida. Cada bocado la alarga en uno y puntúa; chocar contra la pared o
contra sí misma termina la partida. Elija `≡ > Juegos > Serpiente`.

## Cómo se juega

La partida espera la primera flecha. Después la serpiente sigue en la dirección en que se giró por última vez:

| Tecla | Qué hace |
|---|---|
| Flechas | Giran. Dos giros rápidos se guardan los dos, así que un cambio de sentido cerrado funciona; girar directamente hacia atrás se ignora |
| `Space`, `F3` | Pausa, o continuar (una flecha también continúa) |
| `F2` | Nuevo: una partida nueva |
| `F4` | Las mejores puntuaciones |
| `F5` | Configurar |
| `Esc` | Cierra la ventana |

La partida se pone en pausa sola cada vez que usted cambia a otra ventana. Los puntos, la longitud de la serpiente,
la velocidad y la mejor puntuación hasta ahora se muestran encima del campo. Llene todo el campo y gana.

## Puntuación

Un bocado puntúa la velocidad (de 1 a 9), el doble con paredes: las partidas más rápidas y más difíciles puntúan
más.

## Mejores puntuaciones

Se guardan las diez mejores partidas, con paredes y sin ellas por separado. Una partida lo bastante buena para la
lista le pide su nombre.

## Configurar

| Opción | Qué hace |
|---|---|
| Velocidad | De 1 (la más lenta) a 9 |
| Paredes | Con ellas, el borde del campo termina la partida. Sin ellas, la serpiente sale por el otro lado (y puntúa la mitad) |

Aceptar empieza una partida nueva. Ambas opciones se guardan en `navigator.ini` en `[plugin_snake]` (`speed`,
`walls`).
