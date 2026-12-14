<!-- source: 54ae5f94b021 -->
# ColorSelector

Mreža četiri puta četiri od šesnaest PC-jevih boja, od kojih je jedna odabrana: Turbo Visionov `TColorSelector`.
Njegov partner `ColorDisplay` prikazuje uzorak teksta u bojama koje se biraju. Od njih je izgrađen Navigatorov
dijaloški okvir *Mogućnosti > Boje*.

![Birač boje prednjeg plana i birač boje pozadine s uzorkom teksta u odabranom paru](../../en/widgets/shots/color-selector.svg)

## U označavanju

`color` je indeks u `COLORS`, šesnaest naziva poredanih kao u bajtu atributa. `ColorDisplay` vezan za dva birača
prati ih dok se mijenjaju:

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

## U Pythonu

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

Birač je širok dvanaest stupaca (četiri ćelije po tri) i visok četiri retka. `choose(index)` je ono što čini tipka
ili klik; `color` je `-1` kad ono što pozivatelj drži nije nijedna od šesnaest boja, i tada nijedna ćelija nije
označena.

## Svojstva

| Widget | Svojstvo | Zadano | Što je |
|---|---|---|---|
| `ColorSelector` | `color` | `-1` | Indeks odabrane boje u `COLORS`, ili `-1` ako nijedne. |
| `ColorDisplay` | `sample` | `Style()` | Stil kojim se crta uzorak. |
| `ColorDisplay` | `text` | `" Text "` | Ono što se prikazuje, ponovljeno preko cijelog prikaza (prevedeno). |

Boje se iscrtavaju po nazivu, pa je `blue` ono što terminal, ili prikvačena paleta, crta za plavu. `ColorDisplay`
nikad ne uzima tipkovnicu.

## Tipke

| Tipka | Što radi |
|---|---|
| Left, Right | Prethodna ili sljedeća boja, s prelaskom na početak |
| Up, Down | Redak gore ili dolje; preko ruba u sljedeći stupac, pa držana tipka prolazi kroz sve boje |

Klik odabire ćeliju pod pokazivačem miša; zadržavanje iznad ćelije prikazuje naziv boje.

## Vidi također

- [`ColorSelector` u referentnom priručniku knjižnice](../../../reference/navml/widgets/dialog/color_selector/color_selector.md#colorselector)
- [RadioButtons](radio-buttons.md), [Control](control.md)
- [Stilske tablice](../06-stylesheets.md)
