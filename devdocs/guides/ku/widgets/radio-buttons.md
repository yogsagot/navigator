<!-- source: 6d035ea79436 -->
# RadioButtons

Stûneke hilbijartinan ku tam yek ji wan tê girtin: `TRadioButtons`-a Turbo Vision-ê. `value`-a wê îndeksa ya
girtî ye. [Cluster](cluster.md)-ek e, wekî [CheckBoxes](check-boxes.md).

![Sê bişkojkên radyoyê di diyalogekê de, ya duyem girtî](../../en/widgets/shots/radio-buttons.svg)

## Di nîşankirinê de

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

## Di Python-ê de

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

Bersivê wekî îndeksekê an wekî sernavê wê bixwîne:

```python
from navml.widgets.dialog.radio_buttons import RadioButtons

order = RadioButtons(items=["~N~ame", "Si~z~e", "~D~ate"], value=2)
assert order.value == 2 and order.choice == "Date"
```

## Taybetmendî

| Taybetmendî | Pêşdanasîn | Çi ye |
|---|---|---|
| `items` | `[]` | Sernav, her yek bi tîpeke `~A~` ya bijarte. |
| `value` | `0` | Îndeksa hêmana girtî. |
| `sel` | `0` | Hêmana ku klavye li ser e; li vir livandina wê hêmanê jî digire. |
| `enable_mask` | `-1` | Hêmanên ku dikarin werin girtin, ji bo her yekê bitek; bitek paqijkirî hêmanê gewr dike. |
| `tooltips` | `[]` | Şîreta her hêmanê, li gorî `items`. |
| `choice` | | Sernavê girtî, bê nîşana xwe ya `~` (tenê ji bo xwendinê). |

Rêzên ji ya ku `height` digire zêdetir di stûneke din de berdewam dikin.

## Bişkojk

| Bişkojk | Çi dike |
|---|---|
| Up, Down, Home, End | Diçe, û hêmana ku lê diçe digire |
| Left, Right | Stûna din, dema çend hebin |
| Space | Hêmanê digire |
| Alt+tîp, tîp | Hêmana ku sernavê wê wê tîpê nîşan dike digire |

Tikandinek hêmana di bin nîşankera mişkê de digire.

## Binêre jî

- [`RadioButtons` di referansa pirtûkxaneyê de](../../../reference/navml/widgets/dialog/radio_buttons/radio_buttons.md#radiobuttons)
- [CheckBoxes](check-boxes.md), [ChoiceField](choice-field.md), [Cluster](cluster.md)
- [Diyalog û kontrol](../09-dialogs-and-controls.md)
