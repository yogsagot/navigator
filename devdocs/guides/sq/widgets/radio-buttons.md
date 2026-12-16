<!-- source: 6d035ea79436 -->
# RadioButtons

Një kolonë zgjedhjesh nga të cilat merret saktësisht njëra: `TRadioButtons` i Turbo Vision. `value` i tij është
indeksi i asaj që është marrë. Një [Cluster](cluster.md), siç janë edhe [CheckBoxes](check-boxes.md).

![Tre butona radio në një kuti dialogu, me të dytin të zgjedhur](../../en/widgets/shots/radio-buttons.svg)

## Në shënjim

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

## Në Python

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

Lexojeni përgjigjen si indeks ose si titullin e saj:

```python
from navml.widgets.dialog.radio_buttons import RadioButtons

order = RadioButtons(items=["~N~ame", "Si~z~e", "~D~ate"], value=2)
assert order.value == 2 and order.choice == "Date"
```

## Vetitë

| Vetia | Parazgjedhja | Çfarë është |
|---|---|---|
| `items` | `[]` | Titujt, secili me një shkronjë `~A~` sipas dëshirës. |
| `value` | `0` | Indeksi i elementit të zgjedhur. |
| `sel` | `0` | Elementi ku ndodhet tastiera; këtu lëvizja e saj e zgjedh edhe elementin. |
| `enable_mask` | `-1` | Elementet që mund të zgjidhen, nga një bit për secilin; një bit i pastruar e bën elementin gri. |
| `tooltips` | `[]` | Këshilla e secilit element, në përputhje me `items`. |
| `choice` | | Titulli i zgjedhur, pa shenjën `~` (vetëm për lexim). |

Rreshtat që nuk i nxë `height` vazhdojnë në një kolonë tjetër.

## Tastet

| Tasti | Çfarë bën |
|---|---|
| Up, Down, Home, End | Lëvizje, dhe zgjedhja e elementit ku mbërrihet |
| Left, Right | Kolona tjetër, kur ka disa |
| Space | Zgjedh elementin |
| Alt+shkronja, shkronja | Zgjedh elementin titulli i të cilit e shënon atë |

Një klikim zgjedh elementin nën treguesin e miut.

## Shihni edhe

- [`RadioButtons` në referencën e bibliotekës](../../../reference/navml/widgets/dialog/radio_buttons/radio_buttons.md#radiobuttons)
- [CheckBoxes](check-boxes.md), [ChoiceField](choice-field.md), [Cluster](cluster.md)
- [Kutitë e dialogut dhe kontrollet](../09-dialogs-and-controls.md)
