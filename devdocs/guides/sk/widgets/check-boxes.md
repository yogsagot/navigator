<!-- source: ab11515117ab -->
# CheckBoxes

Stĺpec nezávislých políčok zapnuté/vypnuté: `TCheckBoxes` z Turbo Vision. Jeho `value` je jedno číslo, jeden bit na
položku, takže tri políčka so začiarknutým prvým a posledným dávajú `0b101`. Je to [Cluster](cluster.md), rovnako ako
[RadioButtons](radio-buttons.md).

![Tri začiarkavacie políčka v dialógovom okne, prvé a posledné začiarknuté, prostredné v zmiešanom stave](../../en/widgets/shots/check-boxes.svg)

## V značkovaní

```nml
from navml.widgets.dialog.check_boxes import CheckBoxes
from navml.widgets.dialog.dialog import Dialog

#: How to copy.
CopyOptions(Dialog):
    modal_width: 40
    modal_height: 10
    title: "Copy"

    CheckBoxes:
        id: options
        x: 2
        y: 2
        height: 3
        anchors:
            right: 2
        items: ["Copy ~a~ccess rights", "Follow ~l~inks", "~V~erify the copy"]
        tooltips: ["Keep the files' modes and owners", "", "Read each file back after writing it"]
```

Začiarknutia nastavte z Pythonu ako číslo: `dialog.options.value = 0b101`.

## V Pythone

<!-- shot: 46x12 -->
```python
from navml.widgets.dialog.check_boxes import CheckBoxes
from navml.widgets.dialog.dialog import Dialog


def example() -> Dialog:
    dialog = Dialog(title="Copy", modal_width=40, modal_height=10)
    CheckBoxes(parent=dialog, x=2, y=2, width=36, height=3,
               items=["Copy ~a~ccess rights", "Follow ~l~inks", "~V~erify the copy"],
               value=0b101, mixed=0b010)
    return dialog
```

Prečítajte ich späť podľa bitu alebo podľa popisu:

```python
from navml.widgets.dialog.check_boxes import CheckBoxes

options = CheckBoxes(items=["Copy ~a~ccess rights", "Follow ~l~inks"], value=0b01)
assert options.chosen(0) and not options.chosen(1)
assert options.checked == ("Copy access rights",)
```

`mixed` zobrazí políčko ako `[?]`, ani zapnuté, ani vypnuté: jedno dialógové okno nad viacerými vecami, ktoré sa
nezhodujú. Taký bit je vo `value` vypnutý. Stlačenie ho prepne na zapnutý; bit v `tristate` sa môže vrátiť znova na
`[?]`.

## Vlastnosti

| Vlastnosť | Predvolená hodnota | Čo to je |
|---|---|---|
| `items` | `[]` | Popisy, každý s voliteľným písmenom `~A~`. |
| `value` | `0` | Začiarknuté políčka, bit *i* pre položku *i*. |
| `mixed` | `0` | Políčka zobrazené ako `[?]`. |
| `tristate` | `0` | Políčka, ktoré stlačenie môže vrátiť na `[?]`. |
| `sel` | `0` | Položka, na ktorej je klávesnica; jej presun nič nezačiarkne. |
| `enable_mask` | `-1` | Položky, ktoré sa dajú meniť, po bite na každú; vynulovaný bit položku zošedí. |
| `tooltips` | `[]` | Bublinová nápoveda každej položky, v súlade s `items`. |
| `checked` | | Začiarknuté popisy bez značiek `~` (len na čítanie). |

Viac riadkov, než pojme `height`, pokračuje v ďalšom stĺpci. Značky sa riadia voľbou `--marks` aplikácie (`[X]`,
`[■]`...) alebo vlastnosťou štýlu `look`.

## Klávesy

| Kláves | Čo robí |
|---|---|
| Up, Down, Home, End | Presun medzi položkami |
| Left, Right | Ďalší stĺpec, ak ich je viac |
| Space | Začiarkne alebo zruší začiarknutie položky |
| Alt+písmeno, písmeno | Začiarkne alebo zruší začiarknutie položky, ktorej popis ho označuje |

Kliknutie začiarkne položku pod ukazovateľom.

## Pozri tiež

- [`CheckBoxes` v referenčnej príručke knižnice](../../../reference/navml/widgets/dialog/check_boxes/check_boxes.md#checkboxes)
- [RadioButtons](radio-buttons.md), [Cluster](cluster.md), [GroupBox](group-box.md)
- [Dialógové okná a ovládacie prvky](../09-dialogs-and-controls.md)
