<!-- source: 9a294b3f4fbf -->
# DateField

Ýazgy, sene saklaýan setir we sene saýlamak üçin senenamany aşak açýan `▐↓▌` düwmesi: [Field](field.md), ýöne onuň taryh düwmesi [DateButton](date-button.md). Setir [MaskedLine](masked-line.md)-dyr, onuň sanlary `date_format`-yň berýän ýerlerinde durýar.

![Dialog penjiresinde 15-03-2026 senesini saklaýan sene meýdany](../../en/widgets/shots/date-field.svg)

## Belgilemede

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

[Field](field.md)-dan tapawutlylykda, `DateField`-iň öz beýikligi ýok: `height: 1` ýazyň. `value` setiriň tekstidir, `date_format`-yň ýazylyşynda. Oňa Python-dan başlangyç baha beriň (`dialog.due.value = "15-03-2026"`) we şol usulda yzyna okaň; `datetime.datetime.strptime(value, format)` ony senä öwürýär.

## Python-da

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

## Häsiýetler

| Häsiýet | Adaty baha | Näme |
|---|---|---|
| `label_text` | `""` | Bir `~A~` bölekli ýazgy. |
| `label_width` | `12` | Setir başlamazdan öň ýazgynyň eýeleýän sütün sany. |
| `date_format` | `"%d-%m-%Y"` | Setiriň senäni nähili ýazýandygy, `strftime`-yň direktiwalarynda. |
| `value` | `""` | Setirdäki tekst (onuň `MaskedLine`-ynyň `value`-synyň lakamy). |

Onuň çagalarynyň id-leri bar: `caption` ([Label](label.md)), `entry` ([MaskedLine](masked-line.md)) we `picker` ([DateButton](date-button.md)).

## Düwmeler

| Düwme | Näme edýär |
|---|---|
| sanlar | Formatyň olara berýän ýerleriniň üstünden ýazylýar |
| Up, Down | Senäni karetkanyň astyndaky orna görä üýtgedýär: bir ýa-da on gün, bir ýa-da on aý, bir ýyldan müň ýyla çenli |
| Alt+Down | Senenamany aşak açýar |
| Alt+harp | Ýazgynyň bellenen harpy setire fokus berýär |

Üýtgetmek senenamadaky ýaly geçirilýär: `31-10-2026` we bir gün `01-11-2026` bolýar.

## Şeýle hem serediň

- [`DateField` kitaphana salgylanmasynda](../../../reference/navml/widgets/dialog/date_field/date_field.md#datefield)
- [DateButton](date-button.md), [TimeField](time-field.md), [MaskedField](masked-field.md), [Field](field.md)
- [Dialog penjireleri we dolandyryş elementleri](../09-dialogs-and-controls.md)
