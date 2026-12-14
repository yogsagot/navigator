<!-- source: 6d035ea79436 -->
# RadioButtons

Стовпець варіантів, з яких вибрано рівно один: `TRadioButtons` Turbo Vision. Його `value` -- індекс вибраного.
Це [Cluster](cluster.md), як і [CheckBoxes](check-boxes.md).

![Три перемикачі в діалозі, вибрано другий](../../en/widgets/shots/radio-buttons.svg)

## У розмітці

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

Читайте відповідь як індекс або як її надпис:

```python
from navml.widgets.dialog.radio_buttons import RadioButtons

order = RadioButtons(items=["~N~ame", "Si~z~e", "~D~ate"], value=2)
assert order.value == 2 and order.choice == "Date"
```

## Властивості

| Властивість | Типово | Що це |
|---|---|---|
| `items` | `[]` | Надписи, кожен із необов'язковою літерою `~A~`. |
| `value` | `0` | Індекс вибраного пункту. |
| `sel` | `0` | Пункт, на якому клавіатура; тут переміщення водночас і вибирає пункт. |
| `enable_mask` | `-1` | Пункти, які можна вибрати, по біту на кожен; скинутий біт робить пункт сірим. |
| `tooltips` | `[]` | Підказка кожного пункту, відповідно до `items`. |
| `choice` | | Вибраний надпис, без позначки `~` (лише для читання). |

Пункти, що не вміщаються в `height`, продовжуються в наступному стовпці.

## Клавіші

| Клавіша | Що робить |
|---|---|
| Up, Down, Home, End | Переміститися й вибрати пункт, на який перейшли |
| Left, Right | Наступний стовпець, коли їх кілька |
| Space | Вибрати пункт |
| Alt+літера, літера | Вибрати пункт, надпис якого її позначає |

Клацання вибирає пункт під вказівником миші.

## Див. також

- [`RadioButtons` у довіднику бібліотеки](../../../reference/navml/widgets/dialog/radio_buttons/radio_buttons.md#radiobuttons)
- [CheckBoxes](check-boxes.md), [ChoiceField](choice-field.md), [Cluster](cluster.md)
- [Діалоги та елементи керування](../09-dialogs-and-controls.md)
