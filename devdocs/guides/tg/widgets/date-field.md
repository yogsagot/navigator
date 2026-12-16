<!-- source: 9a294b3f4fbf -->
# DateField

Навиштаҷот, сатре, ки санаро нигоҳ медорад, ва тугмаи `▐↓▌`, ки тақвимро барои интихоби сана мекушояд:
[Field](field.md)-е, ки тугмаи таърихаш [DateButton](date-button.md) аст. Сатр [MaskedLine](masked-line.md) аст, ки
рақамҳояш дар ҷойҳое меистанд, ки `date_format` медиҳад.

![Майдони сана бо қимати 15-03-2026 дар равзанаи гуфтугӯ](../../en/widgets/shots/date-field.svg)

## Дар нишонагузорӣ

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

Баръакси [Field](field.md), `DateField` баландии худ надорад: `height: 1` нависед. `value` матни сатр аст, бо
навишти `date_format`. Қимати аввалаи онро аз Python диҳед (`dialog.due.value = "15-03-2026"`) ва ҳамон тавр баргардонда
хонед; `datetime.datetime.strptime(value, format)` онро ба сана табдил медиҳад.

## Дар Python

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

## Хосиятҳо

| Хосият | Пешфарз | Чист |
|---|---|---|
| `label_text` | `""` | Навиштаҷот, бо як пораи `~A~`. |
| `label_width` | `12` | Навиштаҷот пеш аз оғози сатр чанд сутун мегирад. |
| `date_format` | `"%d-%m-%Y"` | Сатр санаро чӣ гуна менависад, бо дастурҳои `strftime`. |
| `value` | `""` | Матни сатр (тахаллуси `value`-и `MaskedLine`-и он). |

Фарзандонаш идентификатор (id) доранд: `caption` ([Label](label.md)), `entry` ([MaskedLine](masked-line.md)) ва `picker`
([DateButton](date-button.md)).

## Тугмаҳо

| Тугма | Чӣ мекунад |
|---|---|
| рақамҳо | Дар ҷойҳое, ки формат медиҳад, ба ҷои рамзҳои мавҷуда чоп мешаванд |
| Up, Down | Санаро аз рӯи ҷойи зери курсори матн (caret) қадам мезананд: як рӯз ё даҳ, як моҳ ё даҳ, як сол то ҳазор |
| Alt+Down | Тақвимро мекушояд |
| Alt+ҳарф | Ҳарфи ишорашудаи навиштаҷот сатрро фокус медиҳад |

Қадамзанӣ мисли тақвим гузариш мекунад: `31-10-2026` ва як рӯз `01-11-2026` мешавад.

## Инчунин нигаред

- [`DateField` дар маълумотномаи китобхона](../../../reference/navml/widgets/dialog/date_field/date_field.md#datefield)
- [DateButton](date-button.md), [TimeField](time-field.md), [MaskedField](masked-field.md), [Field](field.md)
- [Равзанаҳои гуфтугӯ ва унсурҳои идоракунӣ](../09-dialogs-and-controls.md)
