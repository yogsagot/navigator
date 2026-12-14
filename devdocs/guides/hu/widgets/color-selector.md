<!-- source: 54ae5f94b021 -->
# ColorSelector

A PC tizenhat színének négyszer négyes rácsa, egyikük kiválasztva: a Turbo Vision `TColorSelector`-a. A párja, a
`ColorDisplay` szövegmintát mutat az éppen választott színekben. A Navigatorban a *Beállítások > Színek* ezekből épül.

![Egy előtér- és egy háttérszín-választó, alattuk szövegminta a kiválasztott színpárban](../../en/widgets/shots/color-selector.svg)

## A jelölőnyelvben

A `color` egy index a `COLORS`-ba, a tizenhat név az attribútumbájt sorrendjében. Két választóhoz kötött
`ColorDisplay` követi azokat, ahogy változnak:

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

## Pythonban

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

Egy választó tizenkét oszlop (négy háromoszlopos cella) széles és négy sor magas. A `choose(index)` az, amit egy
billentyű vagy egy kattintás tesz; a `color` értéke `-1`, ha amit a hívó tart, egyik sem a tizenhat közül, és ekkor
egyetlen cella sincs megjelölve.

## Tulajdonságok

| Widget | Tulajdonság | Alapérték | Mi ez |
|---|---|---|---|
| `ColorSelector` | `color` | `-1` | A kiválasztott szín indexe a `COLORS`-ban, vagy `-1`, ha nincs. |
| `ColorDisplay` | `sample` | `Style()` | A stílus, amellyel a minta rajzolódik. |
| `ColorDisplay` | `text` | `" Text "` | Ami megjelenik, a nézeten végig ismételve (fordítva). |

A színek név szerint rajzolódnak, így a `blue` az, amit a terminál vagy egy rögzített paletta kéknek rajzol. Egy
`ColorDisplay` soha nem kapja meg a billentyűzetet.

## Billentyűk

| Billentyű | Mit csinál |
|---|---|
| Left, Right | Az előző vagy a következő szín, körbefordulva |
| Up, Down | Egy sorral feljebb vagy lejjebb; a szélen túl a következő oszlopra, így egy nyomva tartott billentyű minden színt bejár |

A kattintás a mutató alatti cellát választja ki; egy cella fölé állva a szín neve jelenik meg.

## Lásd még

- [`ColorSelector` a könyvtári referenciában](../../../reference/navml/widgets/dialog/color_selector/color_selector.md#colorselector)
- [RadioButtons](radio-buttons.md), [Control](control.md)
- [Stíluslapok](../06-stylesheets.md)
