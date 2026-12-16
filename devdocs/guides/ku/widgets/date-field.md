<!-- source: 9a294b3f4fbf -->
# DateField

Sernavek, rêzeke ku dîrokekê digire û bişkojka `▐↓▌` ku salnameyekê dadixe da ku dîrokek jê were hilbijartin: [Field](field.md)-ek ku bişkojka wê ya dîrokê [DateButton](date-button.md)-ek e. Rêz [MaskedLine](masked-line.md)-ek e ku reqem li wan cihan in ku `date_format` dide wan.

![Qadeke dîrokê ya ku 15-03-2026 di diyalogekê de digire](../../en/widgets/shots/date-field.svg)

## Di nîşankirinê de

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

Berevajî [Field](field.md)-ê, `DateField` bilindahiyeke xwe tune: `height: 1` binivîse. `value` nivîsa rêzê ye, bi rêzimana `date_format`-ê. Wê ji Python-ê bi cih bike (`dialog.due.value = "15-03-2026"`) û bi heman awayî paşve bixwîne; `datetime.datetime.strptime(value, format)` wê dike dîrokek.

## Di Python-ê de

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

## Taybetmendî

| Taybetmendî | Pêşdanasîn | Çi ye |
|---|---|---|
| `label_text` | `""` | Sernav, bi yek beşa `~A~`. |
| `label_width` | `12` | Sernav çend stûnan digire berî ku rêz dest pê bike. |
| `date_format` | `"%d-%m-%Y"` | Rêz dîrokekê çawa dinivîse, bi rêwerzên `strftime`-ê. |
| `value` | `""` | Nivîsa di rêzê de (nasnaveke `value`-a `MaskedLine`-a wê). |

Zarokên wê id hene: `caption` ([Label](label.md)), `entry` ([MaskedLine](masked-line.md)) û `picker` ([DateButton](date-button.md)).

## Bişkojk

| Bişkojk | Çi dike |
|---|---|
| reqem | Li ser wan cihan têne nivîsandin ku format dide wan |
| Up, Down | Dîrokê li gorî cihê di binê caret de diguherîne: rojek an deh, mehek an deh, salek heta hezarekê |
| Alt+Down | Salnameyê dadixe |
| Alt+tîp | Tîpa nîşankirî ya sernavê fokusê dide rêzê |

Guhertin wek salnameyekê derbas dibe: `31-10-2026` û rojek dibe `01-11-2026`.

## Binêre jî

- [`DateField` di referansa pirtûkxaneyê de](../../../reference/navml/widgets/dialog/date_field/date_field.md#datefield)
- [DateButton](date-button.md), [TimeField](time-field.md), [MaskedField](masked-field.md), [Field](field.md)
- [Diyalog û kontrol](../09-dialogs-and-controls.md)
