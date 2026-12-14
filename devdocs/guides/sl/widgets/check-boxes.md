<!-- source: ab11515117ab -->
# CheckBoxes

Stolpec neodvisnih polj za vklop in izklop: `TCheckBoxes` iz Turbo Visiona. Njegova vrednost `value` je eno število,
en bit za vsak element, zato se tri polja, od katerih sta označeni prvo in zadnje, preberejo kot `0b101`. Je [Cluster](cluster.md), tako kot [RadioButtons](radio-buttons.md).

![Tri potrditvena polja v pogovornem oknu: prvo in zadnje označeno, srednje mešano](../../en/widgets/shots/check-boxes.svg)

## V oznakah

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

Oznake nastavite iz Pythona, kot število: `dialog.options.value = 0b101`.

## V Pythonu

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

Preberete jih po bitu ali po napisu:

```python
from navml.widgets.dialog.check_boxes import CheckBoxes

options = CheckBoxes(items=["Copy ~a~ccess rights", "Follow ~l~inks"], value=0b01)
assert options.chosen(0) and not options.chosen(1)
assert options.checked == ("Copy access rights",)
```

`mixed` prikaže polje kot `[?]`, ne vklopljeno ne izklopljeno: eno pogovorno okno nad več stvarmi, ki se ne ujemajo.
Tak bit je v `value` izklopljen. Pritisk ga premakne na vklopljeno; bit v `tristate` se lahko spet vrne na `[?]`.

## Lastnosti

| Lastnost | Privzeto | Kaj je |
|---|---|---|
| `items` | `[]` | Napisi, vsak z neobvezno črko `~A~`. |
| `value` | `0` | Označena polja, bit *i* za element *i*. |
| `mixed` | `0` | Polja, prikazana kot `[?]`. |
| `tristate` | `0` | Polja, ki jih pritisk lahko vrne na `[?]`. |
| `sel` | `0` | Element, na katerem je tipkovnica; premik nanj ne označi ničesar. |
| `enable_mask` | `-1` | Elementi, ki jih je mogoče spreminjati, po en bit; počiščen bit element zasivi. |
| `tooltips` | `[]` | Namig (tooltip) vsakega elementa, vzporedno z `items`. |
| `checked` | | Napisi označenih polj brez oznak `~` (samo za branje). |

Vrstice, ki jih `height` ne sprejme, se nadaljujejo v naslednjem stolpcu. Oznake sledijo aplikacijski možnosti
`--marks` (`[X]`, `[■]`...) ali slogovni lastnosti `look`.

## Tipke

| Tipka | Kaj naredi |
|---|---|
| Up, Down, Home, End | Premik med elementi |
| Left, Right | Naslednji stolpec, kadar jih je več |
| Space | Označi ali odznači element |
| Alt+črka, črka | Označi ali odznači element, katerega napis jo označuje |

Klik označi element pod kazalcem miške.

## Glejte tudi

- [`CheckBoxes` v referenčnem priročniku knjižnice](../../../reference/navml/widgets/dialog/check_boxes/check_boxes.md#checkboxes)
- [RadioButtons](radio-buttons.md), [Cluster](cluster.md), [GroupBox](group-box.md)
- [Pogovorna okna in kontrolniki](../09-dialogs-and-controls.md)
