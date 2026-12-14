<!-- source: 54ae5f94b021 -->
# ColorSelector

Una cuadrícula de cuatro por cuatro con los dieciséis colores del PC, uno de ellos elegido: el `TColorSelector` de Turbo Vision. Su compañero `ColorDisplay` muestra una muestra de texto en los colores que se están eligiendo. *Opciones > Colores* de Navigator está construido con ellos.

![Un selector de color de primer plano y otro de fondo, con una muestra de texto en el par elegido](../../en/widgets/shots/color-selector.svg)

## En el marcado

`color` es un índice en `COLORS`, los dieciséis nombres en el orden del byte de atributos. Un `ColorDisplay` enlazado a dos selectores los sigue cuando cambian:

```nml
from navkit.style import Style
from navkit.stylesheet import COLOR_NAMES
from navml.widgets.dialog.color_selector import COLORS, ColorDisplay, ColorSelector
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.label import Label

#: Pick a pair of colours.
ColoursDialog(Dialog):
    modal_width: 36
    modal_height: 14
    title: "Colours"

    Label:
        x: 2
        y: 2
        width: 12
        text: "~F~oreground"
        link: fore

    ColorSelector:
        id: fore
        x: 2
        y: 3
        width: 12
        height: 4
        color: 14

    Label:
        x: 18
        y: 2
        width: 12
        text: "~B~ackground"
        link: back

    ColorSelector:
        id: back
        x: 18
        y: 3
        width: 12
        height: 4
        color: 1

    ColorDisplay:
        x: 2
        y: 8
        width: 28
        height: 1
        sample: Style(fg=COLOR_NAMES[COLORS[max(0, fore.color)]], bg=COLOR_NAMES[COLORS[max(0, back.color)]])
```

## En Python

<!-- shot: 42x16 -->
```python
from navkit.reactive import bind
from navkit.style import Style
from navkit.stylesheet import COLOR_NAMES
from navml.widgets.dialog.color_selector import COLORS, ColorDisplay, ColorSelector
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.label import Label


def example() -> Dialog:
    dialog = Dialog(title="Colours", modal_width=36, modal_height=14)
    fore = ColorSelector(parent=dialog, x=2, y=3, width=12, height=4, color=COLORS.index("yellow"))
    back = ColorSelector(parent=dialog, x=18, y=3, width=12, height=4, color=COLORS.index("blue"))
    Label(parent=dialog, x=2, y=2, width=12, text="~F~oreground", link=fore)
    Label(parent=dialog, x=18, y=2, width=12, text="~B~ackground", link=back)
    sample = ColorDisplay(parent=dialog, x=2, y=8, width=28, height=1)
    sample.sample = bind(lambda _: Style(fg=COLOR_NAMES[COLORS[max(0, fore.color)]],
                                          bg=COLOR_NAMES[COLORS[max(0, back.color)]]))
    return dialog
```

Un selector mide doce columnas (cuatro celdas de tres) por cuatro filas. `choose(index)` es lo que hace una tecla o un clic; `color` vale `-1` cuando lo que tiene quien llama no es ninguno de los dieciséis, y entonces no se marca ninguna celda.

## Propiedades

| Widget | Propiedad | Predeterminado | Qué es |
|---|---|---|---|
| `ColorSelector` | `color` | `-1` | El índice del color elegido en `COLORS`, o `-1` si ninguno. |
| `ColorDisplay` | `sample` | `Style()` | El estilo con el que se dibuja la muestra. |
| `ColorDisplay` | `text` | `" Text "` | Lo que se muestra, repetido a lo ancho de la vista (traducido). |

Los colores se pintan por nombre, así que `blue` es lo que el terminal, o una paleta fijada, dibuje como azul. Un `ColorDisplay` nunca toma el teclado.

## Teclas

| Tecla | Qué hace |
|---|---|
| Left, Right | El color anterior o siguiente, dando la vuelta |
| Up, Down | Una fila arriba o abajo; al salir de un borde pasa a la columna siguiente, de modo que una tecla mantenida recorre todos los colores |

Un clic elige la celda bajo el puntero; al pasar sobre una se muestra el nombre del color.

## Véase también

- [`ColorSelector` en la referencia de la biblioteca](../../../reference/navml/widgets/dialog/color_selector/color_selector.md#colorselector)
- [RadioButtons](radio-buttons.md), [Control](control.md)
- [Hojas de estilos](../06-stylesheets.md)
