<!-- source: 9a294b3f4fbf -->
# DateField

Надпис, рядок із датою і кнопка `▐↓▌`, яка розгортає календар, щоб вибрати в ньому дату: це
[Field](field.md), кнопка історії якого є [DateButton](date-button.md). Рядок -- це
[MaskedLine](masked-line.md) із цифрами в тих місцях, які їм відводить `date_format`.

![Поле дати зі значенням 15-03-2026 у діалозі](../../en/widgets/shots/date-field.svg)

## У розмітці

```nml
from navml.widgets.dialog.date_field import DateField
from navml.widgets.dialog.dialog import Dialog

#: Ask when a task is due.
DueDialog(Dialog):
    modal_width: 40
    modal_height: 8
    title: "Due date"

    DateField:
        id: due
        x: 2
        y: 2
        width: 26
        height: 1
        label_text: "~D~ue on"
        label_width: 10
        date_format: "%d-%m-%Y"
```

На відміну від [Field](field.md), `DateField` не має власної висоти: напишіть `height: 1`. `value` -- це текст рядка
в написанні `date_format`. Задайте його з Python (`dialog.due.value = "15-03-2026"`) і так само прочитайте назад;
`datetime.datetime.strptime(value, format)` перетворює його на дату.

## У Python

<!-- shot: 44x10 -->
```python
from navml.widgets.dialog.date_field import DateField
from navml.widgets.dialog.dialog import Dialog


def example() -> Dialog:
    dialog = Dialog(title="Due date", modal_width=40, modal_height=8)
    due = DateField(parent=dialog, x=2, y=2, width=26, height=1, label_text="~D~ue on", label_width=10,
                    date_format="%d-%m-%Y")
    due.value = "15-03-2026"    # an alias of the line's value: set once the field is built
    return dialog
```

## Властивості

| Властивість | Типово | Що це |
|---|---|---|
| `label_text` | `""` | Надпис з однією ділянкою `~A~`. |
| `label_width` | `12` | Скільки стовпців займає надпис перед початком рядка. |
| `date_format` | `"%d-%m-%Y"` | Як рядок записує дату, директивами `strftime`. |
| `value` | `""` | Текст у рядку (псевдонім `value` його `MaskedLine`). |

Його дочірні віджети мають ідентифікатори: `caption` ([Label](label.md)), `entry` ([MaskedLine](masked-line.md)) і
`picker` ([DateButton](date-button.md)).

## Клавіші

| Клавіша | Що робить |
|---|---|
| цифри | Вводяться поверх місць, які їм відводить формат |
| Up, Down | Змінюють дату на крок позиції під курсором введення: день чи десять, місяць чи десять, рік аж до тисячі |
| Alt+Down | Розгортає календар |
| Alt+літера | Позначена літера надпису передає фокус рядку |

Крок переноситься так, як у календарі: `31-10-2026` плюс день дає `01-11-2026`.

## Див. також

- [`DateField` у довіднику бібліотеки](../../../reference/navml/widgets/dialog/date_field/date_field.md#datefield)
- [DateButton](date-button.md), [TimeField](time-field.md), [MaskedField](masked-field.md), [Field](field.md)
- [Діалоги та елементи керування](../09-dialogs-and-controls.md)
