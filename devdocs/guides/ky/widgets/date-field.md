<!-- source: 9a294b3f4fbf -->
# DateField

Аталыш, дата турган сап жана дата тандоо үчүн календарды ачкан `▐↓▌` баскычы: [Field](field.md), бирок анын тарых баскычы -- [DateButton](date-button.md). Сап -- `date_format` берген орундарда цифралары бар [MaskedLine](masked-line.md).

![Диалогдо 15-03-2026 датасын кармаган дата талаасы](../../en/widgets/shots/date-field.svg)

## Белгилөөдө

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

[Field](field.md) виджетинен айырмаланып, `DateField` виджетинин өз бийиктиги жок: `height: 1` деп жазыңыз. `value` -- саптын тексти, `date_format` жазган түрдө. Аны Python'дон баштапкы маани менен толтуруңуз (`dialog.due.value = "15-03-2026"`) жана ошол эле жол менен кайра окуңуз; `datetime.datetime.strptime(value, format)` аны датага айлантат.

## Python'до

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

## Касиеттер

| Касиет | Демейки | Эмне |
|---|---|---|
| `label_text` | `""` | Бир `~A~` бөлүгү бар аталыш. |
| `label_width` | `12` | Сап башталганга чейин аталыш канча мамыча ээлейт. |
| `date_format` | `"%d-%m-%Y"` | Сап датаны кантип жазат, `strftime` директиваларында. |
| `value` | `""` | Саптагы текст (анын `MaskedLine` виджетинин `value` маанисинин псевдоними). |

Анын балдарынын id'лери бар: `caption` ([Label](label.md)), `entry` ([MaskedLine](masked-line.md)) жана `picker` ([DateButton](date-button.md)).

## Баскычтар

| Баскыч | Эмне кылат |
|---|---|
| цифралар | Формат аларга берген орундардын үстүнө терилет |
| Up, Down | Датаны каретканын астындагы орун боюнча кадам менен өзгөртөт: бир же он күн, бир же он ай, бир жылдан миң жылга чейин |
| Alt+Down | Календарды ачат |
| Alt+тамга | Аталыштын белгиленген тамгасы сапка фокус берет |

Кадам календардагыдай эле кийинкиге өтөт: `31-10-2026` плюс бир күн -- `01-11-2026`.

## Ошондой эле караңыз

- [`DateField` китепкананын маалымдамасында](../../../reference/navml/widgets/dialog/date_field/date_field.md#datefield)
- [DateButton](date-button.md), [TimeField](time-field.md), [MaskedField](masked-field.md), [Field](field.md)
- [Диалогдор жана башкаруу элементтери](../09-dialogs-and-controls.md)
