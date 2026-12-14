# ColorSelector

A four-by-four grid of the PC's sixteen colours, one of them chosen: Turbo Vision's `TColorSelector`. Its partner
`ColorDisplay` shows a sample of text in the colours being chosen. Options > Colors in Navigator is built from them.

![A foreground and a background colour selector with a sample of text in the chosen pair](shots/color-selector.svg)

## In markup

`color` is an index into `COLORS`, the sixteen names in the attribute byte's order. A `ColorDisplay` bound to two
selectors follows them as they change:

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

A selector is twelve columns (four cells of three) by four rows. `choose(index)` is what a key or a click does;
`color` is `-1` when what the caller holds is none of the sixteen, and then no cell is marked.

## Properties

| Widget | Property | Default | What it is |
|---|---|---|---|
| `ColorSelector` | `color` | `-1` | The chosen colour's index in `COLORS`, or `-1` for none. |
| `ColorDisplay` | `sample` | `Style()` | The style the sample is drawn in. |
| `ColorDisplay` | `text` | `" Text "` | What is shown, repeated across the view (translated). |

The colours are painted by name, so `blue` is whatever the terminal, or a pinned palette, draws for blue. A
`ColorDisplay` never takes the keyboard.

## Keys

| Key | What it does |
|---|---|
| Left, Right | The previous or next colour, wrapping round |
| Up, Down | A row up or down; off an edge onto the next column, so a held key walks every colour |

A click chooses the cell under the pointer; hovering one shows the colour's name.

## See also

- [`ColorSelector` in the reference](../../../reference/navml/widgets/dialog/color_selector/color_selector.md#colorselector)
- [RadioButtons](radio-buttons.md), [Control](control.md)
- [Stylesheets](../06-stylesheets.md)
