<!-- source: 6d035ea79436 -->
# RadioButtons

Колона от възможности, от които е избрана точно една: `TRadioButtons` на Turbo Vision. Неговото `value` е индексът
на избраната. [Cluster](cluster.md), както са и [CheckBoxes](check-boxes.md).

![Три радио бутона в диалогов прозорец, избран е вторият](../../en/widgets/shots/radio-buttons.svg)

## В маркирането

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

## В Python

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

Прочетете отговора като индекс или като надписа му:

```python
from navml.widgets.dialog.radio_buttons import RadioButtons

order = RadioButtons(items=["~N~ame", "Si~z~e", "~D~ate"], value=2)
assert order.value == 2 and order.choice == "Date"
```

## Свойства

| Свойство | По подразбиране | Какво е |
|---|---|---|
| `items` | `[]` | Надписите, всеки с незадължителна буква `~A~`. |
| `value` | `0` | Индексът на избрания елемент. |
| `sel` | `0` | Елементът, на който е клавиатурата; тук преместването му избира и елемента. |
| `enable_mask` | `-1` | Елементите, които могат да бъдат избрани, по един бит за всеки; изчистеният бит прави елемента сив. |
| `tooltips` | `[]` | Подсказката на всеки елемент, в съответствие с `items`. |
| `choice` | | Избраният надпис, без знака `~` (само за четене). |

Редовете, повече от побиращите се във `height`, продължават в още една колона.

## Клавиши

| Клавиш | Какво прави |
|---|---|
| Up, Down, Home, End | Движение и избор на елемента, до който се стига |
| Left, Right | Следващата колона, когато са няколко |
| Space | Избира елемента |
| Alt+буква, буква | Избира елемента, чийто надпис я отбелязва |

Щракването избира елемента под показалеца на мишката.

## Вижте също

- [`RadioButtons` в справочника на библиотеката](../../../reference/navml/widgets/dialog/radio_buttons/radio_buttons.md#radiobuttons)
- [CheckBoxes](check-boxes.md), [ChoiceField](choice-field.md), [Cluster](cluster.md)
- [Диалогови прозорци и контроли](../09-dialogs-and-controls.md)
