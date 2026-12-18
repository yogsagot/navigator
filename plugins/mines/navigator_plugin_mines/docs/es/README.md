# Buscaminas

El juego del campo de minas: algunas casillas del campo esconden minas. Descubra todas las casillas que no son minas;
una casilla descubierta indica cuántas minas la tocan. Si descubre una mina, pierde la partida. Elija
`≡ > Juegos > Buscaminas`.

## Cómo se juega

La primera casilla nunca es una mina y descubre una zona desde la que empezar. Una casilla sin minas alrededor
descubre también sus vecinas. Marque con una bandera una casilla de la que esté seguro; el contador encima del campo
muestra las minas que quedan, menos sus banderas.

| Ratón | Qué hace |
|---|---|
| Botón izquierdo | Descubre la casilla. Sobre un número descubierto con todas sus banderas puestas, descubre las demás casillas que lo rodean |
| Botón derecho | Pone una bandera en una casilla; otra vez, un signo de interrogación (véase Configurar); otra vez, nada |
| Botón central | Descubre alrededor de un número descubierto, como hace sobre él el botón izquierdo |

| Tecla | Qué hace |
|---|---|
| Flechas, `Home`, `End`, `PgUp`, `PgDn` | Mueven el cursor |
| `Space`, `Enter` | Descubre la casilla, o alrededor de un número descubierto |
| `F`, `Ins` | Bandera, signo de interrogación, nada |
| `F2` | Una partida nueva |
| `F4` | Los mejores tiempos |
| `F5` | Configurar |
| `Esc` | Cierra la ventana |

El reloj empieza con la primera casilla y se detiene mientras usted está en otra ventana.

## Mejores tiempos

Se guardan los diez mejores tiempos de cada campo. Un tiempo lo bastante bueno para la lista le pide su nombre.

## Configurar

| Opción | Qué hace |
|---|---|
| Campo | Principiante (9 × 9, 10 minas), Intermedio (16 × 16, 40 minas), Experto (30 × 16, 99 minas) o Personalizado |
| Ancho, Alto, Minas | El campo personalizado: de 5 a 30 de ancho, de 5 a 16 de alto, al menos una mina y una casilla libre |
| Signos de interrogación | El segundo clic derecho sobre una bandera pone un signo de interrogación; desactivado, quita la bandera |

Aceptar empieza una partida nueva. Las opciones se guardan en `navigator.ini` en `[plugin_mines]`.
