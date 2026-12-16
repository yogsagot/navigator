<!-- source: 9a294b3f4fbf -->
# DateField

Натпис, линија што содржи датум и копчето `▐↓▌` што спушта календар од кој се избира датум: [Field](field.md) чие копче за историја е [DateButton](date-button.md). Линијата е [MaskedLine](masked-line.md) со цифри на местата што ги дава `date_format`.

![Поле за датум што содржи 15-03-2026 во дијалог](../../en/widgets/shots/date-field.svg)

## Во јазикот за означување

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

За разлика од [Field](field.md), `DateField` нема сопствена висина: напишете `height: 1`. `value` е текстот на линијата, напишан како што го пишува `date_format`. Поставете го од Python (`dialog.due.value = "15-03-2026"`) и прочитајте го назад на ист начин; `datetime.datetime.strptime(value, format)` го претвора во датум.

## Во Python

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

| Својство | Основно | Што е |
|---|---|---|
| `label_text` | `""` | Натписот, со една секвенца `~A~`. |
| `label_width` | `12` | Колку колони зафаќа натписот пред да почне линијата. |
| `date_format` | `"%d-%m-%Y"` | Како линијата пишува датум, со директивите на `strftime`. |
| `value` | `""` | Текстот во линијата (алијас на `value` на нејзиниот `MaskedLine`). |

Неговите деца имаат идентификатори: `caption` ([Label](label.md)), `entry` ([MaskedLine](masked-line.md)) и `picker` ([DateButton](date-button.md)).

## Тастери

| Тастер | Што прави |
|---|---|
| цифри | Се внесуваат преку местата што им ги дава форматот |
| Up, Down | Го менуваат датумот според местото под курсорот за текст: за ден или десет, за месец или десет, за година до илјада |
| Alt+Down | Го спушта календарот |
| Alt+буква | Означената буква на натписот дава фокус на линијата |

Менувањето се пренесува како во календар: `31-10-2026` и еден ден е `01-11-2026`.

## Видете исто така

- [`DateField` во референцата за библиотеката](../../../reference/navml/widgets/dialog/date_field/date_field.md#datefield)
- [DateButton](date-button.md), [TimeField](time-field.md), [MaskedField](masked-field.md), [Field](field.md)
- [Дијалози и контроли](../09-dialogs-and-controls.md)
