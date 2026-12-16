<!-- source: 2238d4e7a151 -->
# TimeField

Sernavek, rêzeke ku demekê digire û bişkojka `▐↓▌` ku rûyê saetê dadixe da ku tu demekê jê hilbijêrî:
[Field](field.md)-ek ku bişkojka wê ya dîrokê [TimeButton](time-button.md)-ek e. Rêz
[MaskedLine](masked-line.md)-ek e ku reqem li cihên ku `time_format` dide wan in.

![Qadeke demê ku 09:30:00 di diyalogekê de digire](../../en/widgets/shots/time-field.svg)

## Di nîşankirinê de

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

Wekî [DateField](date-field.md)-ê, `TimeField` bilindahiyeke xwe nîne: `height: 1` binivîse. `value` nivîsa rêzê ye bi
rêzimana `time_format`-ê; gava qad hat avakirin nirxê bide.

Formateke 12-saetî (`%I:%M %p`) bi `am`/`pm` tê xwendin û nivîsandin; formateke bê `%S` çirkeyan ji rûyê saetê jî
derdixe.

## Di Python-ê de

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

## Taybetmendî

| Taybetmendî | Pêşdanasîn | Çi ye |
|---|---|---|
| `label_text` | `""` | Sernav, bi yek beşa `~A~`. |
| `label_width` | `12` | Sernav çend stûnan digire berî ku rêz dest pê bike. |
| `time_format` | `"%H:%M:%S"` | Rêz demekê çawa dinivîse, bi rêwerzên `strftime`-ê. |
| `value` | `""` | Nivîsa di rêzê de (nasnaveke `value`-a `MaskedLine`-a wê). |

Zarokên wê id hene: `caption` ([Label](label.md)), `entry` ([MaskedLine](masked-line.md)) û `picker`
([TimeButton](time-button.md)).

## Bişkojk

| Bişkojk | Çi dike |
|---|---|
| reqem | Li ser cihên ku format dide wan tên nivîsandin |
| Up, Down | Demê bi qasî cihê di bin caret-ê de diguherîne, li dora rojê dizivire |
| Alt+Down | Rûyê saetê dadixe |
| Alt+tîp | Tîpa nîşankirî ya sernavê fokusê dide rêzê |

Gav wekî saetekê derbas dibin: `23:59:30` û deqeyek dibe `00:00:30`.

## Binêre jî

- [`TimeField` di referansa pirtûkxaneyê de](../../../reference/navml/widgets/dialog/time_field/time_field.md#timefield)
- [TimeButton](time-button.md), [DateField](date-field.md), [MaskedField](masked-field.md), [Field](field.md)
- [Diyalog û kontrol](../09-dialogs-and-controls.md)
