<!-- source: 6d035ea79436 -->
# RadioButtons

Колона избора од којих је изабран тачно један: `TRadioButtons` из Turbo Vision-а. Његов `value` је индекс изабраног.
[Cluster](cluster.md), као што су то и [CheckBoxes](check-boxes.md).

![Три радио дугмета у дијалогу, друго изабрано](../../en/widgets/shots/radio-buttons.svg)

## У означавању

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

## У Python-у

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

Прочитајте одговор као индекс или као његов натпис:

```python
from navml.widgets.dialog.radio_buttons import RadioButtons

order = RadioButtons(items=["~N~ame", "Si~z~e", "~D~ate"], value=2)
assert order.value == 2 and order.choice == "Date"
```

## Својства

| Својство | Подразумевано | Шта је |
|---|---|---|
| `items` | `[]` | Натписи, сваки са необавезним словом `~A~`. |
| `value` | `0` | Индекс изабране ставке. |
| `sel` | `0` | Ставка на којој је тастатура; овде њено померање уједно и бира ставку. |
| `enable_mask` | `-1` | Ставке које се могу изабрати, по један бит за сваку; обрисан бит засивљује ставку. |
| `tooltips` | `[]` | Савет сваке ставке, упоредо са `items`. |
| `choice` | | Изабрани натпис, без ознаке `~` (само за читање). |

Редови којих има више него што `height` прима настављају се у следећој колони.

## Тастери

| Тастер | Шта ради |
|---|---|
| Up, Down, Home, End | Кретање и избор ставке на коју се стигне |
| Left, Right | Следећа колона, када их има више |
| Space | Бира ставку |
| Alt+слово, слово | Бира ставку чији натпис га означава |

Клик бира ставку под показивачем миша.

## Видети такође

- [`RadioButtons` у референтном приручнику библиотеке](../../../reference/navml/widgets/dialog/radio_buttons/radio_buttons.md#radiobuttons)
- [CheckBoxes](check-boxes.md), [ChoiceField](choice-field.md), [Cluster](cluster.md)
- [Дијалози и контроле](../09-dialogs-and-controls.md)
