# Rompecabezas del quince

El rompecabezas de fichas deslizantes: fichas numeradas en un cuadrado con un hueco, que hay que deslizar hasta
volver a ponerlas en orden, el 1 arriba a la izquierda y el hueco abajo a la derecha. Elija `≡ > Juegos > Quince`.

## Cómo se juega

- Una tecla de flecha desliza al hueco la ficha que está junto a él: `Left` mueve a la izquierda la ficha que está a
  la derecha del hueco.
- Un clic en cualquier ficha de la fila o la columna del hueco la desliza, junto con las fichas que hay entre ella y
  el hueco, una posición cada una.
- Una ficha que ya está en su sitio se dibuja en otro color.

Los movimientos y el tiempo se muestran encima del tablero. El reloj empieza con el primer movimiento y se detiene
mientras usted está en otra ventana. Toda mezcla tiene solución.

| Tecla | Qué hace |
|---|---|
| `F2` | Un juego nuevo |
| `F4` | Las mejores puntuaciones |
| `F5` | Configurar |
| `Esc` | Cierra la ventana |

Lo mismo está en el menú *Juego* de la ventana y en su menú del clic derecho.

## Mejores puntuaciones

Se guardan los diez mejores juegos de cada tamaño de tablero: primero los de menos movimientos, con el tiempo al
lado. Un juego lo bastante bueno para la lista le pide su nombre.

## Configurar

El tamaño del tablero: 3 × 3 (ocho fichas), 4 × 4 (el quince clásico), 5 × 5 o 6 × 6. Aceptar empieza un juego nuevo
con ese tamaño. Se guarda en `navigator.ini` como `size` en `[plugin_fifteen]`.
