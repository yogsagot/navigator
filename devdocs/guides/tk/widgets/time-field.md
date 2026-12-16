<!-- source: 2238d4e7a151 -->
# TimeField

Ýazgy, wagt saklaýan setir we wagt saýlamak üçin sagat ýüzüni açýan `▐↓▌` düwmesi: [Field](field.md),
onuň taryh düwmesi bolsa [TimeButton](time-button.md). Setir sanlary `time_format`-yň berýän ýerlerinde saklaýan
[MaskedLine](masked-line.md)-dyr.

![Dialog penjiresinde 09:30:00 saklaýan wagt meýdany](../../en/widgets/shots/time-field.svg)

## Belgilemede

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

[DateField](date-field.md) ýaly, `TimeField`-iň öz beýikligi ýok: `height: 1` ýazyň. `value` setiriň
`time_format`-yň ýazylyşyndaky tekstidir; meýdan gurlandan soň oňa baha beriň.

12 sagatlyk format (`%I:%M %p`) `am`/`pm` bilen okalýar we ýazylýar; `%S`-siz format sekuntlary sagat ýüzünden hem
aýyrýar.

## Python-da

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

## Häsiýetler

| Häsiýet | Adaty baha | Näme |
|---|---|---|
| `label_text` | `""` | Bir `~A~` bölekli ýazgy. |
| `label_width` | `12` | Setir başlamazdan öň ýazgynyň näçe sütün alýandygy. |
| `time_format` | `"%H:%M:%S"` | Setiriň wagty nähili ýazýandygy, `strftime`-yň direktiwalarynda. |
| `value` | `""` | Setirdäki tekst (onuň `MaskedLine`-ynyň `value`-iniň lakamy). |

Onuň çagalarynyň id-leri bar: `caption` ([Label](label.md)), `entry` ([MaskedLine](masked-line.md)) we `picker`
([TimeButton](time-button.md)).

## Düwmeler

| Düwme | Näme edýär |
|---|---|
| sanlar | Formatyň olara berýän ýerleriniň üstüne ýazylýar |
| Up, Down | Wagty karetkanyň astyndaky orun boýunça üýtgetmek, gün boýunça aýlanyp |
| Alt+Down | Sagat ýüzüni açmak |
| Alt+harp | Ýazgynyň bellenen harpy setire fokus berýär |

Üýtgetmek sagatdaky ýaly geçirilýär: `23:59:30` we bir minut `00:00:30` bolýar.

## Şeýle hem serediň

- [`TimeField` kitaphana salgylanmasynda](../../../reference/navml/widgets/dialog/time_field/time_field.md#timefield)
- [TimeButton](time-button.md), [DateField](date-field.md), [MaskedField](masked-field.md), [Field](field.md)
- [Dialog penjireleri we dolandyryş elementleri](../09-dialogs-and-controls.md)
