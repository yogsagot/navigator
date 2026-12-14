<!-- source: 54ae5f94b021 -->
# ColorSelector

Et rutenett på fire ganger fire med PC-ens seksten farger, én av dem valgt: Turbo Visions `TColorSelector`. Partneren `ColorDisplay` viser en tekstprøve i fargene som velges. *Alternativer > Farger* i Navigator er bygget av dem.

![En forgrunns- og en bakgrunnsfargevelger med en tekstprøve i det valgte paret](../../en/widgets/shots/color-selector.svg)

## I markering

`color` er en indeks i `COLORS`, de seksten navnene i attributtbytens rekkefølge. Et `ColorDisplay` bundet til to velgere følger dem når de endres:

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

En velger er tolv kolonner (fire celler på tre) og fire rader. `choose(index)` er det en tast eller et klikk gjør; `color` er `-1` når det kalleren har, ikke er noen av de seksten, og da er ingen celle markert.

## Egenskaper

| Widget | Egenskap | Standard | Hva den er |
|---|---|---|---|
| `ColorSelector` | `color` | `-1` | Den valgte fargens indeks i `COLORS`, eller `-1` for ingen. |
| `ColorDisplay` | `sample` | `Style()` | Stilen prøven tegnes i. |
| `ColorDisplay` | `text` | `" Text "` | Det som vises, gjentatt over visningen (oversatt). |

Fargene tegnes ved navn, så `blue` er det terminalen, eller en fastlåst palett, tegner for blått. Et `ColorDisplay` tar aldri tastaturet.

## Taster

| Tast | Hva den gjør |
|---|---|
| Left, Right | Forrige eller neste farge, rundt fra slutten til starten |
| Up, Down | En rad opp eller ned; over en kant og inn i neste kolonne, så en tast som holdes nede, går gjennom alle fargene |

Et klikk velger cellen under pekeren; å holde musen over en viser fargens navn.

## Se også

- [`ColorSelector` i bibliotekreferansen](../../../reference/navml/widgets/dialog/color_selector/color_selector.md#colorselector)
- [RadioButtons](radio-buttons.md), [Control](control.md)
- [Stilark](../06-stylesheets.md)
