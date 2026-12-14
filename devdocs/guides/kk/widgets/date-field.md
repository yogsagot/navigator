<!-- source: 9a294b3f4fbf -->
# DateField

Жазу, күнді ұстайтын жол және таңдау үшін күнтізбені ашатын `▐↓▌` батырмасы: тарих батырмасы
[DateButton](date-button.md) болып табылатын [Field](field.md). Жол -- цифрлары `date_format` берген орындарда
тұратын [MaskedLine](masked-line.md).

![Диалог терезесіндегі 15-03-2026 күнін ұстайтын күн өрісі](../../en/widgets/shots/date-field.svg)

## Белгілеуде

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

[Field](field.md)-тен айырмашылығы, `DateField`-тің өз биіктігі жоқ: `height: 1` деп жазыңыз. `value` -- жолдың
мәтіні, `date_format` жазатын түрде. Оны Python-нан бастапқы мәнмен толтырыңыз (`dialog.due.value = "15-03-2026"`)
және солай қайта оқыңыз; `datetime.datetime.strptime(value, format)` оны күнге айналдырады.

## Python-да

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

## Қасиеттер

| Қасиет | Әдепкі | Бұл не |
|---|---|---|
| `label_text` | `""` | Бір `~A~` тізбегі бар жазу. |
| `label_width` | `12` | Жол басталмас бұрын жазу алатын бағандар саны. |
| `date_format` | `"%d-%m-%Y"` | Жолдың күнді жазу тәсілі, `strftime` директиваларымен. |
| `value` | `""` | Жолдағы мәтін (оның `MaskedLine`-ының `value`-ының бүркеншік аты). |

Оның еншілес виджеттерінің id-лері бар: `caption` ([Label](label.md)), `entry` ([MaskedLine](masked-line.md)) және
`picker` ([DateButton](date-button.md)).

## Пернелер

| Перне | Не істейді |
|---|---|
| цифрлар | Формат берген орындардың үстіне жазылады |
| Up, Down | Күнді мәтін меңзерінің астындағы орын бойынша қадамдайды: бір немесе он күн, бір немесе он ай, мыңға дейін жыл |
| Alt+Down | Күнтізбені ашады |
| Alt+әріп | Жазудың белгіленген әрпі жолға фокус береді |

Қадамдау күнтізбе сияқты келесі разрядқа ауысады: `31-10-2026` плюс бір күн -- `01-11-2026`.

## Сондай-ақ қараңыз

- [`DateField` кітапхана анықтамалығында](../../../reference/navml/widgets/dialog/date_field/date_field.md#datefield)
- [DateButton](date-button.md), [TimeField](time-field.md), [MaskedField](masked-field.md), [Field](field.md)
- [Диалог терезелері және басқару элементтері](../09-dialogs-and-controls.md)
