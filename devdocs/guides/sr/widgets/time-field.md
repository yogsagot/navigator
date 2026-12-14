<!-- source: 2238d4e7a151 -->
# TimeField

Натпис, ред са временом и дугме `▐↓▌` које спушта бројчаник сата за избор времена: [Field](field.md) чије је дугме
историје [TimeButton](time-button.md). Ред је [MaskedLine](masked-line.md) са цифрама на местима која им даје
`time_format`.

![Поље за време са вредношћу 09:30:00 у дијалогу](../../en/widgets/shots/time-field.svg)

## У означавању

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.time_field import TimeField

#: Ask when the alarm rings.
AlarmDialog(Dialog):
    modal_width: 40
    modal_height: 8
    title: "Alarm"

    TimeField:
        id: rings
        x: 2
        y: 2
        width: 24
        height: 1
        label_text: "~R~ings at"
        label_width: 10
        time_format: "%H:%M:%S"
```

Као и [DateField](date-field.md), `TimeField` нема сопствену висину: напишите `height: 1`. `value` је текст реда
написан онако како га пише `time_format`; поставите га када је поље направљено.

Формат од 12 сати (`%I:%M %p`) чита се и пише са `am`/`pm`; формат без `%S` изоставља секунде и са бројчаника.

## У Python-у

<!-- shot: 44x10 -->
```python
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.time_field import TimeField


def example() -> Dialog:
    dialog = Dialog(title="Alarm", modal_width=40, modal_height=8)
    rings = TimeField(parent=dialog, x=2, y=2, width=24, height=1, label_text="~R~ings at", label_width=10,
                      time_format="%H:%M:%S")
    rings.value = "09:30:00"    # an alias of the line's value: set once the field is built
    return dialog
```

## Својства

| Својство | Подразумевано | Шта је |
|---|---|---|
| `label_text` | `""` | Натпис, са једним низом `~A~`. |
| `label_width` | `12` | Колико колона натпис заузима пре него што ред почне. |
| `time_format` | `"%H:%M:%S"` | Како ред пише време, директивама функције `strftime`. |
| `value` | `""` | Текст у реду (алијас за `value` његовог `MaskedLine`). |

Његова деца имају id-ове: `caption` ([Label](label.md)), `entry` ([MaskedLine](masked-line.md)) и `picker`
([TimeButton](time-button.md)).

## Тастери

| Тастер | Шта ради |
|---|---|
| цифре | Уписују се преко места која им формат даје |
| Up, Down | Мења време за место под текстуалним курсором, прелазећи у круг преко дана |
| Alt+Down | Спушта бројчаник сата |
| Alt+слово | Означено слово натписа даје фокус реду |

Корак се преноси као на сату: `23:59:30` плус један минут је `00:00:30`.

## Видети такође

- [`TimeField` у референтном приручнику библиотеке](../../../reference/navml/widgets/dialog/time_field/time_field.md#timefield)
- [TimeButton](time-button.md), [DateField](date-field.md), [MaskedField](masked-field.md), [Field](field.md)
- [Дијалози и контроле](../09-dialogs-and-controls.md)
