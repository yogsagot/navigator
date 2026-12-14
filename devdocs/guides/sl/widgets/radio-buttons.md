<!-- source: 6d035ea79436 -->
# RadioButtons

Stolpec izbir, od katerih je izbrana natanko ena: `TRadioButtons` iz Turbo Visiona. Njegova `value` je indeks
izbrane. Je [Cluster](cluster.md), tako kot [CheckBoxes](check-boxes.md).

![Trije izbirni gumbi v pogovornem oknu, izbran drugi](../../en/widgets/shots/radio-buttons.svg)

## V oznakah

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.label import Label
from navml.widgets.dialog.radio_buttons import RadioButtons

#: How to sort.
SortDialog(Dialog):
    modal_width: 36
    modal_height: 10
    title: "Sort"

    Label:
        x: 2
        y: 2
        width: 10
        text: "~S~ort by"
        link: order

    RadioButtons:
        id: order
        x: 13
        y: 2
        height: 3
        anchors:
            right: 2
        items: ["~N~ame", "Si~z~e", "~D~ate"]
```

## V Pythonu

<!-- shot: 42x12 -->
```python
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.label import Label
from navml.widgets.dialog.radio_buttons import RadioButtons


def example() -> Dialog:
    dialog = Dialog(title="Sort", modal_width=36, modal_height=10)
    order = RadioButtons(parent=dialog, x=13, y=2, width=21, height=3,
                         items=["~N~ame", "Si~z~e", "~D~ate"], value=1)
    Label(parent=dialog, x=2, y=2, width=10, text="~S~ort by", link=order)
    return dialog
```

Odgovor preberite kot indeks ali kot njegov napis:

```python
from navml.widgets.dialog.radio_buttons import RadioButtons

order = RadioButtons(items=["~N~ame", "Si~z~e", "~D~ate"], value=2)
assert order.value == 2 and order.choice == "Date"
```

## Lastnosti

| Lastnost | Privzeto | Kaj je |
|---|---|---|
| `items` | `[]` | Napisi, vsak z neobvezno črko `~A~`. |
| `value` | `0` | Indeks izbranega elementa. |
| `sel` | `0` | Element, na katerem je tipkovnica; tu ga premik tudi izbere. |
| `enable_mask` | `-1` | Elementi, ki jih je mogoče izbrati, po en bit za vsakega; pobrisan bit element posivi. |
| `tooltips` | `[]` | Namig (tooltip) vsakega elementa, vzporedno z `items`. |
| `choice` | | Izbrani napis, brez oznake `~` (samo za branje). |

Vrstice, ki jih je več, kot jih sprejme `height`, se nadaljujejo v naslednjem stolpcu.

## Tipke

| Tipka | Kaj naredi |
|---|---|
| Up, Down, Home, End | Premik in izbira elementa, na katerega se premakne |
| Left, Right | Naslednji stolpec, kadar jih je več |
| Space | Izbere element |
| Alt+črka, črka | Izbere element, katerega napis jo označuje |

Klik izbere element pod kazalcem miške.

## Glejte tudi

- [`RadioButtons` v referenčnem priročniku knjižnice](../../../reference/navml/widgets/dialog/radio_buttons/radio_buttons.md#radiobuttons)
- [CheckBoxes](check-boxes.md), [ChoiceField](choice-field.md), [Cluster](cluster.md)
- [Pogovorna okna in kontrolniki](../09-dialogs-and-controls.md)
