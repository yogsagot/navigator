<!-- source: 54ae5f94b021 -->
# ColorSelector

Mreža štiri krat štiri s šestnajstimi barvami PC-ja, od katerih je ena izbrana: `TColorSelector` iz Turbo Visiona.
Njegov partner `ColorDisplay` kaže vzorec besedila v barvah, ki se izbirajo. Iz njiju je v Navigatorju zgrajeno
pogovorno okno *Možnosti > Barve*.

![Izbirnik barve ospredja in izbirnik barve ozadja z vzorcem besedila v izbranem paru](../../en/widgets/shots/color-selector.svg)

## V oznakah

`color` je indeks v `COLORS`, šestnajst imen v vrstnem redu bajta atributov. `ColorDisplay`, vezan na dva izbirnika,
jima sledi, ko se spreminjata:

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

Izbirnik je širok dvanajst stolpcev (štiri celice po tri) in visok štiri vrstice. `choose(index)` je tisto, kar
naredi tipka ali klik; `color` je `-1`, ko tisto, kar ima klicatelj, ni nobena od šestnajstih barv, in tedaj ni
označena nobena celica.

## Lastnosti

| Gradnik | Lastnost | Privzeto | Kaj je |
|---|---|---|---|
| `ColorSelector` | `color` | `-1` | Indeks izbrane barve v `COLORS` ali `-1` za nobeno. |
| `ColorDisplay` | `sample` | `Style()` | Slog, v katerem je narisan vzorec. |
| `ColorDisplay` | `text` | `" Text "` | Kar je prikazano, ponovljeno čez pogled (prevedeno). |

Barve se rišejo po imenu, zato je `blue` tisto, kar terminal ali pripeta paleta nariše za modro. `ColorDisplay` nikoli
ne prevzame tipkovnice.

## Tipke

| Tipka | Kaj naredi |
|---|---|
| Left, Right | Prejšnja ali naslednja barva, s kroženjem |
| Up, Down | Vrstica gor ali dol; čez rob na naslednji stolpec, tako da držana tipka obhodi vse barve |

Klik izbere celico pod kazalcem miške; ko se z miško zadržite nad celico, se pokaže ime barve.

## Glejte tudi

- [`ColorSelector` v referenčnem priročniku knjižnice](../../../reference/navml/widgets/dialog/color_selector/color_selector.md#colorselector)
- [RadioButtons](radio-buttons.md), [Control](control.md)
- [Slogovne datoteke](../06-stylesheets.md)
