<!-- source: ab11515117ab -->
# CheckBoxes

Стовпчик незалежних прапорців «увімкнено/вимкнено»: `TCheckBoxes` із Turbo Vision. Його `value` — одне число, по біту на пункт, тож три прапорці, з яких позначено перший і останній, читаються як `0b101`. Це [Cluster](cluster.md), як і [RadioButtons](radio-buttons.md).

![Три прапорці в діалозі: перший і останній позначено, середній у змішаному стані](../../en/widgets/shots/check-boxes.svg)

## У розмітці

```nml
from navml.widgets.dialog.check_boxes import CheckBoxes
from navml.widgets.dialog.dialog import Dialog

#: How to copy.
CopyOptions(Dialog):
    modal_width: 40
    modal_height: 10
    title: "Copy"

    CheckBoxes:
        id: options
        x: 2
        y: 2
        height: 3
        anchors:
            right: 2
        items: ["Copy ~a~ccess rights", "Follow ~l~inks", "~V~erify the copy"]
        tooltips: ["Keep the files' modes and owners", "", "Read each file back after writing it"]
```

Позначки задаються з Python числом: `dialog.options.value = 0b101`.

## У Python

<!-- shot: 46x12 -->
```python
from navml.widgets.dialog.check_boxes import CheckBoxes
from navml.widgets.dialog.dialog import Dialog


def example() -> Dialog:
    dialog = Dialog(title="Copy", modal_width=40, modal_height=10)
    CheckBoxes(parent=dialog, x=2, y=2, width=36, height=3,
               items=["Copy ~a~ccess rights", "Follow ~l~inks", "~V~erify the copy"],
               value=0b101, mixed=0b010)
    return dialog
```

Прочитати стан можна за бітом або за надписом:

```python
from navml.widgets.dialog.check_boxes import CheckBoxes

options = CheckBoxes(items=["Copy ~a~ccess rights", "Follow ~l~inks"], value=0b01)
assert options.chosen(0) and not options.chosen(1)
assert options.checked == ("Copy access rights",)
```

`mixed` показує прапорець як `[?]`, ні ввімкненим, ні вимкненим: один діалог над кількома об'єктами, що не збігаються. Такий біт у `value` вимкнений. Натискання переводить його у ввімкнений стан; біт, що є в `tristate`, може знову повернутися до `[?]`.

## Властивості

| Властивість | Типово | Що це |
|---|---|---|
| `items` | `[]` | Надписи, кожен із необов'язковою літерою `~A~`. |
| `value` | `0` | Позначені прапорці, біт *i* для пункту *i*. |
| `mixed` | `0` | Прапорці, показані як `[?]`. |
| `tristate` | `0` | Прапорці, які натискання може повернути до `[?]`. |
| `sel` | `0` | Пункт, на якому стоїть клавіатура; його переміщення нічого не позначає. |
| `enable_mask` | `-1` | Пункти, які можна змінювати, по біту на кожен; скинутий біт робить пункт недоступним (сірим). |
| `tooltips` | `[]` | Підказка кожного пункту, відповідно до `items`. |
| `checked` | | Позначені надписи без позначок `~` (лише для читання). |

Рядки, що не вміщаються у `height`, продовжуються в наступному стовпчику. Позначки відповідають параметру застосунку `--marks` (`[X]`, `[■]`...) або властивості стилю `look`.

## Клавіші

| Клавіша | Що робить |
|---|---|
| Up, Down, Home, End | Переміщення між пунктами |
| Left, Right | Наступний стовпчик, коли їх кілька |
| Space | Позначає пункт або знімає позначку |
| Alt+літера, літера | Позначає або знімає позначку з пункту, надпис якого містить цю літеру |

Клацання позначає пункт під вказівником миші.

## Див. також

- [`CheckBoxes` у довіднику бібліотеки](../../../reference/navml/widgets/dialog/check_boxes/check_boxes.md#checkboxes)
- [RadioButtons](radio-buttons.md), [Cluster](cluster.md), [GroupBox](group-box.md)
- [Діалоги та елементи керування](../09-dialogs-and-controls.md)
