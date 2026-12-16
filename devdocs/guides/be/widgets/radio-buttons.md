<!-- source: 6d035ea79436 -->
# RadioButtons

Слупок варыянтаў, з якіх выбраны роўна адзін: `TRadioButtons` з Turbo Vision. Яго `value` — індэкс выбранага варыянта. Гэта [Cluster](cluster.md), як і [CheckBoxes](check-boxes.md).

![Тры пераключальнікі ў дыялогу, выбраны другі](../../en/widgets/shots/radio-buttons.svg)

## У разметцы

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

## У Python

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

Чытайце адказ як індэкс або як яго подпіс:

```python
from navml.widgets.dialog.radio_buttons import RadioButtons

order = RadioButtons(items=["~N~ame", "Si~z~e", "~D~ate"], value=2)
assert order.value == 2 and order.choice == "Date"
```

## Уласцівасці

| Уласцівасць | Па змаўчанні | Што гэта |
|---|---|---|
| `items` | `[]` | Подпісы, кожны з неабавязковай літарай `~A~`. |
| `value` | `0` | Індэкс выбранага пункта. |
| `sel` | `0` | Пункт, на якім стаіць клавіятура; тут перамяшчэнне адначасова выбірае пункт. |
| `enable_mask` | `-1` | Пункты, якія можна выбраць, па біце на кожны; скінуты біт робіць пункт шэрым. |
| `tooltips` | `[]` | Падказка кожнага пункта, у адпаведнасці з `items`. |
| `choice` | | Выбраны подпіс без пазнакі `~` (толькі для чытання). |

Радкі, якія не змяшчаюцца ў `height`, працягваюцца ў наступным слупку.

## Клавішы

| Клавіша | Што яна робіць |
|---|---|
| Up, Down, Home, End | Перамясціцца і выбраць пункт, на які перайшлі |
| Left, Right | Наступны слупок, калі іх некалькі |
| Space | Выбраць пункт |
| Alt+літара, літара | Выбраць пункт, подпіс якога пазначае гэтую літару |

Пстрычка выбірае пункт пад паказальнікам мышы.

## Глядзіце таксама

- [`RadioButtons` у даведніку па бібліятэцы](../../../reference/navml/widgets/dialog/radio_buttons/radio_buttons.md#radiobuttons)
- [CheckBoxes](check-boxes.md), [ChoiceField](choice-field.md), [Cluster](cluster.md)
- [Дыялогі і элементы кіравання](../09-dialogs-and-controls.md)
