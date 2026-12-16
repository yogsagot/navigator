<!-- source: 2238d4e7a151 -->
# TimeField

Навиштаҷот, сатре, ки вақтро нигоҳ медорад, ва тугмаи `▐↓▌`, ки сафҳаи соатро барои интихоби вақт мекушояд: [Field](field.md)-е, ки тугмаи таърихаш [TimeButton](time-button.md) аст. Сатр [MaskedLine](masked-line.md) аст бо рақамҳо дар ҷойҳое, ки `time_format` ба онҳо медиҳад.

![Майдони вақт бо 09:30:00 дар равзанаи гуфтугӯ](../../en/widgets/shots/time-field.svg)

## Дар нишонагузорӣ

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

Мисли [DateField](date-field.md), `TimeField` баландии худро надорад: `height: 1` нависед. `value` матни сатр бо навишти `time_format` аст; онро пас аз сохта шудани майдон муқаррар кунед.

Формати 12-соата (`%I:%M %p`) бо `am`/`pm` хонда ва навишта мешавад; формати бе `%S` сонияҳоро аз сафҳаи соат низ берун мегузорад.

## Дар Python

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

## Хосиятҳо

| Хосият | Пешфарз | Чист |
|---|---|---|
| `label_text` | `""` | Навиштаҷот, бо як пораи `~A~`. |
| `label_width` | `12` | Навиштаҷот пеш аз оғози сатр чанд сутун мегирад. |
| `time_format` | `"%H:%M:%S"` | Сатр вақтро чӣ тавр менависад, бо дастурҳои `strftime`. |
| `value` | `""` | Матн дар сатр (тахаллуси `value`-и `MaskedLine`-и он). |

Фарзандонаш id доранд: `caption` ([Label](label.md)), `entry` ([MaskedLine](masked-line.md)) ва `picker` ([TimeButton](time-button.md)).

## Тугмаҳо

| Тугма | Чӣ мекунад |
|---|---|
| рақамҳо | Бар ҷойҳое, ки формат ба онҳо медиҳад, чоп мешаванд |
| Up, Down | Вақтро ба андозаи ҷои зери курсор қадам мезанад ва дар доираи шабонарӯз давр мезанад |
| Alt+Down | Сафҳаи соатро мекушояд |
| Alt+ҳарф | Ҳарфи қайдшудаи навиштаҷот ба сатр фокус медиҳад |

Қадамзанӣ мисли соат мегузарад: `23:59:30` ва як дақиқа `00:00:30` мешавад.

## Инчунин нигаред

- [`TimeField` дар маълумотномаи китобхона](../../../reference/navml/widgets/dialog/time_field/time_field.md#timefield)
- [TimeButton](time-button.md), [DateField](date-field.md), [MaskedField](masked-field.md), [Field](field.md)
- [Равзанаҳои гуфтугӯ ва унсурҳои идоракунӣ](../09-dialogs-and-controls.md)
