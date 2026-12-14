<!-- source: 54ae5f94b021 -->
# ColorSelector

Mriežka štyri krát štyri zo šestnástich farieb PC, z ktorých je jedna vybraná: `TColorSelector` z Turbo Vision. Jeho
partner `ColorDisplay` ukazuje ukážku textu vo vyberaných farbách. *Možnosti > Farby* v Navigatore je postavené z nich.

![Výber farby popredia a pozadia s ukážkou textu vo vybranej dvojici](../../en/widgets/shots/color-selector.svg)

## V značkovaní

`color` je index do `COLORS`, šestnástich názvov v poradí bajtu atribútu. `ColorDisplay` naviazaný na dva výbery
farieb ich sleduje, ako sa menia:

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

## V Pythone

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

Výber farby má dvanásť stĺpcov (štyri bunky po troch) a štyri riadky. `choose(index)` je to, čo urobí kláves alebo
kliknutie; `color` je `-1`, keď to, čo má volajúci, nie je žiadna zo šestnástich, a vtedy nie je označená žiadna
bunka.

## Vlastnosti

| Widget | Vlastnosť | Predvolená hodnota | Čo to je |
|---|---|---|---|
| `ColorSelector` | `color` | `-1` | Index vybranej farby v `COLORS` alebo `-1` pre žiadnu. |
| `ColorDisplay` | `sample` | `Style()` | Štýl, ktorým sa kreslí ukážka. |
| `ColorDisplay` | `text` | `" Text "` | Čo sa ukazuje, opakované cez celú plochu (preložené). |

Farby sa kreslia podľa názvu, takže `blue` je to, čo terminál alebo pripnutá paleta kreslí ako modrú. `ColorDisplay`
nikdy neprevezme klávesnicu.

## Klávesy

| Kláves | Čo robí |
|---|---|
| Left, Right | Predchádzajúca alebo nasledujúca farba, dookola |
| Up, Down | O riadok hore alebo dole; cez okraj na ďalší stĺpec, takže držaný kláves prejde všetkými farbami |

Kliknutie vyberie bunku pod ukazovateľom; podržanie ukazovateľa nad ňou ukáže názov farby.

## Pozri tiež

- [`ColorSelector` v referenčnej príručke knižnice](../../../reference/navml/widgets/dialog/color_selector/color_selector.md#colorselector)
- [RadioButtons](radio-buttons.md), [Control](control.md)
- [Šablóny štýlov](../06-stylesheets.md)
