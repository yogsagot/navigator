<!-- source: 6d035ea79436 -->
# RadioButtons

O coloană de opțiuni dintre care este aleasă exact una: `TRadioButtons` din Turbo Vision. Valoarea sa `value` este
indexul celei alese. Un [Cluster](cluster.md), așa cum sunt și [CheckBoxes](check-boxes.md).

![Trei butoane radio într-o casetă de dialog, al doilea fiind ales](../../en/widgets/shots/radio-buttons.svg)

## În marcaj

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

## În Python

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

Citiți răspunsul ca index sau ca titlul său:

```python
from navml.widgets.dialog.radio_buttons import RadioButtons

order = RadioButtons(items=["~N~ame", "Si~z~e", "~D~ate"], value=2)
assert order.value == 2 and order.choice == "Date"
```

## Proprietăți

| Proprietate | Implicit | Ce este |
|---|---|---|
| `items` | `[]` | Titlurile, fiecare cu o literă `~A~` opțională. |
| `value` | `0` | Indexul elementului ales. |
| `sel` | `0` | Elementul pe care se află tastatura; aici, mutarea lui alege și elementul. |
| `enable_mask` | `-1` | Elementele care pot fi alese, câte un bit fiecare; un bit șters face elementul gri. |
| `tooltips` | `[]` | Indiciul fiecărui element, în pas cu `items`. |
| `choice` | | Titlul ales, fără marcajul `~` (doar pentru citire). |

Rândurile care nu încap în `height` continuă într-o altă coloană.

## Taste

| Tastă | Ce face |
|---|---|
| Up, Down, Home, End | Mutare și alegerea elementului la care s-a ajuns |
| Left, Right | Coloana următoare, când sunt mai multe |
| Space | Alege elementul |
| Alt+literă, literă | Alege elementul al cărui titlu o marchează |

Un clic alege elementul de sub indicatorul mouse-ului.

## Vedeți și

- [`RadioButtons` în referința bibliotecii](../../../reference/navml/widgets/dialog/radio_buttons/radio_buttons.md#radiobuttons)
- [CheckBoxes](check-boxes.md), [ChoiceField](choice-field.md), [Cluster](cluster.md)
- [Casete de dialog și controale](../09-dialogs-and-controls.md)
