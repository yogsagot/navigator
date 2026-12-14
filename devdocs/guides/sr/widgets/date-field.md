<!-- source: 9a294b3f4fbf -->
# DateField

Натпис, ред који садржи датум и дугме `▐↓▌` које отвара календар из ког се датум бира: [Field](field.md) чије је
дугме историје [DateButton](date-button.md). Ред је [MaskedLine](masked-line.md) са цифрама на местима која им
`date_format` додељује.

![Поље за датум са вредношћу 15-03-2026 у дијалогу](../../en/widgets/shots/date-field.svg)

## У означавању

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

За разлику од [Field](field.md), `DateField` нема сопствену висину: напишите `height: 1`. `value` је текст реда,
записан онако како га пише `date_format`. Поставите га из Python-а (`dialog.due.value = "15-03-2026"`) и прочитајте
га на исти начин; `datetime.datetime.strptime(value, format)` претвара га у датум.

## У Python-у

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

## Својства

| Својство | Подразумевано | Шта је |
|---|---|---|
| `label_text` | `""` | Натпис, са једним низом `~A~`. |
| `label_width` | `12` | Колико колона натпис заузима пре него што ред почне. |
| `date_format` | `"%d-%m-%Y"` | Како ред записује датум, директивама функције `strftime`. |
| `value` | `""` | Текст у реду (алијас за `value` његовог `MaskedLine`). |

Његова деца имају id-ове: `caption` ([Label](label.md)), `entry` ([MaskedLine](masked-line.md)) и `picker`
([DateButton](date-button.md)).

## Тастери

| Тастер | Шта ради |
|---|---|
| цифре | Уписују се преко места која им формат додељује |
| Up, Down | Мењају датум за корак места под текстуалним курсором: дан или десет, месец или десет, годину, па све до хиљаду година |
| Alt+Down | Отвара календар |
| Alt+слово | Означено слово натписа даје фокус реду |

Корак се преноси као у календару: `31-10-2026` и један дан даје `01-11-2026`.

## Видети такође

- [`DateField` у референтном приручнику библиотеке](../../../reference/navml/widgets/dialog/date_field/date_field.md#datefield)
- [DateButton](date-button.md), [TimeField](time-field.md), [MaskedField](masked-field.md), [Field](field.md)
- [Дијалози и контроле](../09-dialogs-and-controls.md)
