<!-- source: 54ae5f94b021 -->
# ColorSelector

Unha grella de catro por catro coas dezaseis cores do PC, unha delas escollida: o `TColorSelector` de Turbo Vision.
O seu compañeiro `ColorDisplay` mostra unha mostra de texto nas cores que se están a escoller. *Opcións > Cores* en
Navigator está construído con eles.

![Un selector de cor de primeiro plano e outro de fondo cunha mostra de texto na parella escollida](../../en/widgets/shots/color-selector.svg)

## En marcado

`color` é un índice en `COLORS`, os dezaseis nomes na orde do byte de atributos. Un `ColorDisplay` vinculado a dous
selectores segue os seus cambios:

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

Un selector mide doce columnas (catro celas de tres) por catro filas. `choose(index)` é o que fai unha tecla ou un
clic; `color` vale `-1` cando o que ten quen o chama non é ningunha das dezaseis, e entón non se marca ningunha cela.

## Propiedades

| Widget | Propiedade | Por defecto | Que é |
|---|---|---|---|
| `ColorSelector` | `color` | `-1` | O índice da cor escollida en `COLORS`, ou `-1` para ningunha. |
| `ColorDisplay` | `sample` | `Style()` | O estilo co que se debuxa a mostra. |
| `ColorDisplay` | `text` | `" Text "` | O que se mostra, repetido ao longo da vista (traducido). |

As cores píntanse polo nome, así que `blue` é o que o terminal, ou unha paleta fixada, debuxe como azul. Un
`ColorDisplay` nunca toma o teclado.

## Teclas

| Tecla | Que fai |
|---|---|
| Left, Right | A cor anterior ou a seguinte, dando a volta |
| Up, Down | Unha fila arriba ou abaixo; ao saír por un bordo pasa á columna seguinte, así que unha tecla mantida percorre todas as cores |

Un clic escolle a cela baixo o punteiro; pasar o punteiro por enriba dunha mostra o nome da cor.

## Vexa tamén

- [`ColorSelector` na referencia da biblioteca](../../../reference/navml/widgets/dialog/color_selector/color_selector.md#colorselector)
- [RadioButtons](radio-buttons.md), [Control](control.md)
- [Follas de estilos](../06-stylesheets.md)
