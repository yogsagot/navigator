<!-- source: 6d035ea79436 -->
# RadioButtons

Столбец вариантов, из которых выбран ровно один: `TRadioButtons` Turbo Vision. Его `value` -- индекс выбранного.
Это [Cluster](cluster.md), как и [CheckBoxes](check-boxes.md).

![Три переключателя в диалоге, выбран второй](../../en/widgets/shots/radio-buttons.svg)

## В разметке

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

## На Python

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

Ответ читается как индекс или как его надпись:

```python
from navml.widgets.dialog.radio_buttons import RadioButtons

order = RadioButtons(items=["~N~ame", "Si~z~e", "~D~ate"], value=2)
assert order.value == 2 and order.choice == "Date"
```

## Свойства

| Свойство | По умолчанию | Что это |
|---|---|---|
| `items` | `[]` | Надписи, каждая с необязательной буквой `~A~`. |
| `value` | `0` | Индекс выбранного пункта. |
| `sel` | `0` | Пункт, на котором стоит клавиатура; здесь её перемещение заодно и выбирает пункт. |
| `enable_mask` | `-1` | Пункты, которые можно выбрать, по биту на каждый; сброшенный бит делает пункт серым. |
| `tooltips` | `[]` | Подсказка каждого пункта, в соответствии с `items`. |
| `choice` | | Выбранная надпись без отметки `~` (только для чтения). |

Строки, которые не помещаются в `height`, продолжаются в следующем столбце.

## Клавиши

| Клавиша | Что делает |
|---|---|
| Up, Down, Home, End | Перейти и выбрать пункт, на который перешли |
| Left, Right | Следующий столбец, когда их несколько |
| Space | Выбрать пункт |
| Alt+буква, буква | Выбрать пункт, в надписи которого отмечена эта буква |

Щелчок выбирает пункт под указателем.

## См. также

- [`RadioButtons` в справочнике по библиотеке](../../../reference/navml/widgets/dialog/radio_buttons/radio_buttons.md#radiobuttons)
- [CheckBoxes](check-boxes.md), [ChoiceField](choice-field.md), [Cluster](cluster.md)
- [Диалоги и элементы управления](../09-dialogs-and-controls.md)
