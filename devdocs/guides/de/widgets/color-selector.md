<!-- source: 54ae5f94b021 -->
# ColorSelector

Ein Raster von vier mal vier aus den sechzehn Farben des PCs, eine davon gewählt: Turbo Visions `TColorSelector`. Sein
Partner `ColorDisplay` zeigt ein Textmuster in den gerade gewählten Farben. *Optionen > Farben* in Navigator ist aus
ihnen gebaut.

![Ein Farbwähler für Vordergrund und einer für Hintergrund mit einem Textmuster im gewählten Paar](../../en/widgets/shots/color-selector.svg)

## In Markup

`color` ist ein Index in `COLORS`, die sechzehn Namen in der Reihenfolge des Attributbytes. Ein an zwei Wähler
gebundenes `ColorDisplay` folgt ihnen, wenn sie sich ändern:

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

## In Python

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

Ein Wähler ist zwölf Spalten (vier Zellen zu drei) mal vier Zeilen groß. `choose(index)` ist das, was eine Taste oder
ein Klick tut; `color` ist `-1`, wenn das, was der Aufrufer hält, keine der sechzehn ist, und dann ist keine Zelle
markiert.

## Eigenschaften

| Widget | Eigenschaft | Standard | Bedeutung |
|---|---|---|---|
| `ColorSelector` | `color` | `-1` | Der Index der gewählten Farbe in `COLORS`, oder `-1` für keine. |
| `ColorDisplay` | `sample` | `Style()` | Der Stil, in dem das Muster gezeichnet wird. |
| `ColorDisplay` | `text` | `" Text "` | Was gezeigt wird, über die Ansicht wiederholt (übersetzt). |

Die Farben werden nach Namen gezeichnet, also ist `blue` das, was das Terminal oder eine festgelegte Palette für Blau
zeichnet. Ein `ColorDisplay` nimmt nie die Tastatur.

## Tasten

| Taste | Wirkung |
|---|---|
| Left, Right | Die vorige oder nächste Farbe, am Ende wieder von vorn |
| Up, Down | Eine Zeile nach oben oder unten; über einen Rand hinaus in die nächste Spalte, sodass eine gehaltene Taste alle Farben durchläuft |

Ein Klick wählt die Zelle unter dem Zeiger; schwebt er über einer, wird der Name der Farbe gezeigt.

## Siehe auch

- [`ColorSelector` in der Bibliotheksreferenz](../../../reference/navml/widgets/dialog/color_selector/color_selector.md#colorselector)
- [RadioButtons](radio-buttons.md), [Control](control.md)
- [Stylesheets](../06-stylesheets.md)
