<!-- source: 2238d4e7a151 -->
# TimeField

Аталыш, убакытты кармаган сап жана убакыт тандоо үчүн саат бетин ачкан `▐↓▌` баскычы: тарых баскычы
[TimeButton](time-button.md) болгон [Field](field.md). Сап — `time_format` берген орундарда цифралары бар
[MaskedLine](masked-line.md).

![Диалогдо 09:30:00 кармаган убакыт талаасы](../../en/widgets/shots/time-field.svg)

## Белгилөөдө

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

[DateField](date-field.md) сыяктуу эле, `TimeField` элементинин өз бийиктиги жок: `height: 1` деп жазыңыз. `value` —
саптын тексти, `time_format` жазылышында; аны талаа курулгандан кийин коюңуз.

12 сааттык формат (`%I:%M %p`) `am`/`pm` менен окулат жана жазылат; `%S` жок формат секунддарды саат бетинен да
чыгарып салат.

## Python'до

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

## Касиеттер

| Касиет | Демейки | Эмне |
|---|---|---|
| `label_text` | `""` | Аталыш, бир `~A~` белгиси менен. |
| `label_width` | `12` | Сап башталганга чейин аталыш канча мамыча ээлейт. |
| `time_format` | `"%H:%M:%S"` | Сап убакытты кантип жазат, `strftime` директиваларында. |
| `value` | `""` | Саптагы текст (анын `MaskedLine` элементинин `value` псевдоними). |

Анын балдарынын id'лери бар: `caption` ([Label](label.md)), `entry` ([MaskedLine](masked-line.md)) жана `picker`
([TimeButton](time-button.md)).

## Баскычтар

| Баскыч | Эмне кылат |
|---|---|
| цифралар | Формат берген орундарга үстүнөн терилет |
| Up, Down | Убакытты каретка астындагы орун боюнча бир кадамга өзгөртүү, сутканы айланып |
| Alt+Down | Саат бетин ачуу |
| Alt+тамга | Аталыштын белгиленген тамгасы сапка фокус берет |

Кадам саат сыяктуу кийинки орунга өтөт: `23:59:30` плюс бир мүнөт — `00:00:30`.

## Ошондой эле караңыз

- [`TimeField` китепкананын маалымдамасында](../../../reference/navml/widgets/dialog/time_field/time_field.md#timefield)
- [TimeButton](time-button.md), [DateField](date-field.md), [MaskedField](masked-field.md), [Field](field.md)
- [Диалогдор жана башкаруу элементтери](../09-dialogs-and-controls.md)
