<!-- source: 6d035ea79436 -->
# RadioButtons

Колона избори од кои е земен точно еден: `TRadioButtons` на Turbo Vision. Нејзиниот `value` е индексот на земениот.
Тоа е [Cluster](cluster.md), како и [CheckBoxes](check-boxes.md).

![Три радио копчиња во дијалог, земено е второто](../../en/widgets/shots/radio-buttons.svg)

## Во јазикот за означување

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

## Во Python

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

Прочитајте го одговорот како индекс или како неговиот натпис:

```python
from navml.widgets.dialog.radio_buttons import RadioButtons

order = RadioButtons(items=["~N~ame", "Si~z~e", "~D~ate"], value=2)
assert order.value == 2 and order.choice == "Date"
```

## Својства

| Својство | Основно | Што е |
|---|---|---|
| `items` | `[]` | Натписите, секој со можна буква `~A~`. |
| `value` | `0` | Индексот на земената ставка. |
| `sel` | `0` | Ставката на која е тастатурата; тука нејзиното поместување ја зема и ставката. |
| `enable_mask` | `-1` | Ставките што може да се земат, по еден бит за секоја; исчистен бит ја прави ставката сива. |
| `tooltips` | `[]` | Советот на секоја ставка, усогласено со `items`. |
| `choice` | | Земениот натпис, без ознаката `~` (само за читање). |

Повеќе редови отколку што собира `height` продолжуваат во друга колона.

## Тастери

| Тастер | Што прави |
|---|---|
| Up, Down, Home, End | Движење, и ја зема ставката до која се стигнало |
| Left, Right | Следната колона, кога ги има повеќе |
| Space | Ја зема ставката |
| Alt+буква, буква | Ја зема ставката чијшто натпис ја означува |

Клик ја зема ставката под покажувачот на глушецот.

## Видете исто така

- [`RadioButtons` во референцата за библиотеката](../../../reference/navml/widgets/dialog/radio_buttons/radio_buttons.md#radiobuttons)
- [CheckBoxes](check-boxes.md), [ChoiceField](choice-field.md), [Cluster](cluster.md)
- [Дијалози и контроли](../09-dialogs-and-controls.md)
