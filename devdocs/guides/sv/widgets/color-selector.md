<!-- source: 54ae5f94b021 -->
# ColorSelector

Ett rutnät på fyra gånger fyra med PC:ns sexton färger, varav en är vald: Turbo Visions `TColorSelector`. Dess partner
`ColorDisplay` visar ett textprov i de färger som väljs. *Alternativ > Färger* i Navigator är byggt av dem.

![En väljare för förgrundsfärg och en för bakgrundsfärg, med ett textprov i det valda paret](../../en/widgets/shots/color-selector.svg)

## I märkspråket

`color` är ett index i `COLORS`, de sexton namnen i attributbytens ordning. En `ColorDisplay` som är bunden till två
väljare följer dem när de ändras:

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

## I Python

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

En väljare är tolv kolumner (fyra celler om tre) gånger fyra rader. `choose(index)` är det som en tangent eller ett
klick gör; `color` är `-1` när det anroparen har inte är någon av de sexton, och då är ingen cell markerad.

## Egenskaper

| Widget | Egenskap | Standard | Vad det är |
|---|---|---|---|
| `ColorSelector` | `color` | `-1` | Den valda färgens index i `COLORS`, eller `-1` för ingen. |
| `ColorDisplay` | `sample` | `Style()` | Stilen som provet ritas i. |
| `ColorDisplay` | `text` | `" Text "` | Det som visas, upprepat över vyn (översatt). |

Färgerna ritas med namn, så `blue` är vad terminalen, eller en fäst palett, ritar för blått. En `ColorDisplay` tar
aldrig tangentbordet.

## Tangenter

| Tangent | Vad den gör |
|---|---|
| Left, Right | Föregående eller nästa färg, runt från början igen |
| Up, Down | En rad upp eller ned; förbi en kant till nästa kolumn, så en nedhållen tangent går igenom varje färg |

Ett klick väljer cellen under pekaren; att hålla pekaren över en visar färgens namn.

## Se även

- [`ColorSelector` i biblioteksreferensen](../../../reference/navml/widgets/dialog/color_selector/color_selector.md#colorselector)
- [RadioButtons](radio-buttons.md), [Control](control.md)
- [Formatmallar](../06-stylesheets.md)
