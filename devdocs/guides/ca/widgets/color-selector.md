<!-- source: 54ae5f94b021 -->
# ColorSelector

Una graella de quatre per quatre amb els setze colors del PC, un dels quals és el triat: el `TColorSelector` de Turbo
Vision. La seva parella, `ColorDisplay`, mostra una mostra de text amb els colors que s'estan triant. *Opcions >
Colors* de Navigator es construeix amb tots dos.

![Un selector de color de primer pla i un de fons, amb una mostra de text en la parella triada](../../en/widgets/shots/color-selector.svg)

## En marcatge

`color` és un índex dins de `COLORS`, els setze noms en l'ordre del byte d'atributs. Un `ColorDisplay` vinculat a dos
selectors els segueix a mesura que canvien:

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

Un selector fa dotze columnes (quatre cel·les de tres) per quatre files. `choose(index)` és el que fa una tecla o un
clic; `color` val `-1` quan el que té qui el crida no és cap dels setze, i aleshores no hi ha cap cel·la marcada.

## Propietats

| Giny | Propietat | Per defecte | Què és |
|---|---|---|---|
| `ColorSelector` | `color` | `-1` | L'índex del color triat dins de `COLORS`, o `-1` per a cap. |
| `ColorDisplay` | `sample` | `Style()` | L'estil amb què es dibuixa la mostra. |
| `ColorDisplay` | `text` | `" Text "` | El que es mostra, repetit per tota la vista (traduït). |

Els colors es pinten pel nom, de manera que `blue` és el que el terminal, o una paleta fixada, dibuixi com a blau. Un
`ColorDisplay` no pren mai el teclat.

## Tecles

| Tecla | Què fa |
|---|---|
| Left, Right | El color anterior o el següent, tornant a començar pel principi |
| Up, Down | Una fila amunt o avall; en passar d'una vora, a la columna següent, de manera que una tecla mantinguda recorre tots els colors |

Un clic tria la cel·la que hi ha sota el punter; passar-hi per damunt mostra el nom del color.

## Vegeu també

- [`ColorSelector` a la referència de la biblioteca](../../../reference/navml/widgets/dialog/color_selector/color_selector.md#colorselector)
- [RadioButtons](radio-buttons.md), [Control](control.md)
- [Fulls d'estils](../06-stylesheets.md)
