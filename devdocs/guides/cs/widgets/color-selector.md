<!-- source: 54ae5f94b021 -->
# ColorSelector

Mřížka čtyři krát čtyři ze šestnácti barev PC, z nichž jedna je vybraná: `TColorSelector` z Turbo Vision. Jeho
partner `ColorDisplay` ukazuje vzorek textu ve vybíraných barvách. Z nich je v Navigatoru sestaveno *Volby > Barvy*.

![Výběr barvy popředí a barvy pozadí se vzorkem textu ve vybrané dvojici](../../en/widgets/shots/color-selector.svg)

## Ve značkování

`color` je index do `COLORS`, šestnácti jmen v pořadí bajtu atributu. `ColorDisplay` svázaný se dvěma výběry je
sleduje, jak se mění:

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

## V Pythonu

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

Výběr má dvanáct sloupců (čtyři buňky po třech) a čtyři řádky. `choose(index)` je to, co udělá klávesa nebo
kliknutí; `color` je `-1`, když to, co volající drží, není žádná ze šestnácti barev, a pak není označena žádná buňka.

## Vlastnosti

| Widget | Vlastnost | Výchozí | Co to je |
|---|---|---|---|
| `ColorSelector` | `color` | `-1` | Index vybrané barvy v `COLORS`, nebo `-1` pro žádnou. |
| `ColorDisplay` | `sample` | `Style()` | Styl, kterým se kreslí vzorek. |
| `ColorDisplay` | `text` | `" Text "` | Co se zobrazuje, opakovaně přes celé zobrazení (přeloženo). |

Barvy se kreslí podle jména, takže `blue` je cokoli, co pro modrou kreslí terminál nebo připnutá paleta.
`ColorDisplay` nikdy nepřevezme klávesnici.

## Klávesy

| Klávesa | Co dělá |
|---|---|
| Left, Right | Předchozí nebo další barva, s přechodem dokola |
| Up, Down | O řádek nahoru nebo dolů; přes okraj na další sloupec, takže držená klávesa projde všechny barvy |

Kliknutí vybere buňku pod ukazatelem; najetí na ni ukáže jméno barvy.

## Viz také

- [`ColorSelector` v referenční příručce knihovny](../../../reference/navml/widgets/dialog/color_selector/color_selector.md#colorselector)
- [RadioButtons](radio-buttons.md), [Control](control.md)
- [Šablony stylů](../06-stylesheets.md)
