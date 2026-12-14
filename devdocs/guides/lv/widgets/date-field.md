<!-- source: 9a294b3f4fbf -->
# DateField

Paraksts, rinda ar datumu un poga `▐↓▌`, kas nolaiž kalendāru, no kura to izvēlēties: [Field](field.md), kura
vēstures poga ir [DateButton](date-button.md). Rinda ir [MaskedLine](masked-line.md) ar cipariem tajās vietās,
kuras tiem dod `date_format`.

![Datuma lauks ar 15-03-2026 dialogā](../../en/widgets/shots/date-field.svg)

## Iezīmēšanā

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

Atšķirībā no [Field](field.md) laukam `DateField` nav sava augstuma: rakstiet `height: 1`. `value` ir rindas teksts
`date_format` pierakstā. Iestatiet to no Python (`dialog.due.value = "15-03-2026"`) un nolasiet tāpat;
`datetime.datetime.strptime(value, format)` to pārvērš datumā.

## Python kodā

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

## Īpašības

| Īpašība | Noklusējums | Kas tā ir |
|---|---|---|
| `label_text` | `""` | Paraksts ar vienu `~A~` posmu. |
| `label_width` | `12` | Cik kolonnu aizņem paraksts, pirms sākas rinda. |
| `date_format` | `"%d-%m-%Y"` | Kā rinda pieraksta datumu, ar `strftime` direktīvām. |
| `value` | `""` | Teksts rindā (tās `MaskedLine` īpašības `value` aizstājvārds). |

Tā bērniem ir id: `caption` ([Label](label.md)), `entry` ([MaskedLine](masked-line.md)) un `picker`
([DateButton](date-button.md)).

## Taustiņi

| Taustiņš | Ko tas dara |
|---|---|
| cipari | Rakstīti pāri vietām, ko tiem dod formāts |
| Up, Down | Maina datumu par vietu zem kursora: dienu vai desmit, mēnesi vai desmit, gadu līdz tūkstotim |
| Alt+Down | Nolaiž kalendāru |
| Alt+burts | Parakstā iezīmētais burts fokusē rindu |

Solis pārnes tāpat kā kalendārs: `31-10-2026` plus diena ir `01-11-2026`.

## Skatīt arī

- [`DateField` bibliotēkas rokasgrāmatā](../../../reference/navml/widgets/dialog/date_field/date_field.md#datefield)
- [DateButton](date-button.md), [TimeField](time-field.md), [MaskedField](masked-field.md), [Field](field.md)
- [Dialogi un vadīklas](../09-dialogs-and-controls.md)
