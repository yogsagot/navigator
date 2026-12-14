<!-- source: 9a294b3f4fbf -->
# DateField

Надпис, ред с дата и бутонът `▐↓▌`, който разгъва календар, от който да изберете дата: [Field](field.md), чийто
бутон за история е [DateButton](date-button.md). Редът е [MaskedLine](masked-line.md) с цифри на местата, които им
отрежда `date_format`.

![Поле за дата със стойност 15-03-2026 в диалогов прозорец](../../en/widgets/shots/date-field.svg)

## В маркирането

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

За разлика от [Field](field.md), `DateField` няма собствена височина: напишете `height: 1`. `value` е текстът на
реда, изписан както го изписва `date_format`. Задайте началната стойност от Python (`dialog.due.value = "15-03-2026"`)
и я прочетете обратно по същия начин; `datetime.datetime.strptime(value, format)` я превръща в дата.

## В Python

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

## Свойства

| Свойство | По подразбиране | Какво е |
|---|---|---|
| `label_text` | `""` | Надписът, с една поредица `~A~`. |
| `label_width` | `12` | Колко колони заема надписът преди началото на реда. |
| `date_format` | `"%d-%m-%Y"` | Как редът изписва дата, с директивите на `strftime`. |
| `value` | `""` | Текстът в реда (псевдоним на `value` на неговия `MaskedLine`). |

Дъщерните му уиджети имат идентификатори: `caption` ([Label](label.md)), `entry` ([MaskedLine](masked-line.md)) и
`picker` ([DateButton](date-button.md)).

## Клавиши

| Клавиш | Какво прави |
|---|---|
| цифри | Въвеждат се върху местата, които форматът им отрежда |
| Up, Down | Променят датата със стъпка според мястото под текстовия курсор: ден или десет, месец или десет, година до хиляда |
| Alt+Down | Разгъва календара |
| Alt+буква | Отбелязаната буква на надписа дава фокус на реда |

Стъпката се пренася, както в календар: `31-10-2026` плюс един ден е `01-11-2026`.

## Вижте също

- [`DateField` в справочника на библиотеката](../../../reference/navml/widgets/dialog/date_field/date_field.md#datefield)
- [DateButton](date-button.md), [TimeField](time-field.md), [MaskedField](masked-field.md), [Field](field.md)
- [Диалогови прозорци и контроли](../09-dialogs-and-controls.md)
