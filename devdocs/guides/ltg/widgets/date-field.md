<!-- source: 9a294b3f4fbf -->
# DateField

Paraksts, rinda ar datumu i poga `▐↓▌`, kas izmat kalendaru, kur datumu izavieleit: [Field](field.md), kura vāsturis
poga ir [DateButton](date-button.md). Rinda ir [MaskedLine](masked-line.md) ar cipariem tymuos vītuos, kurys jim dūd
`date_format`.

![Datuma lauks ar 15-03-2026 dialogā](../../en/widgets/shots/date-field.svg)

## Īzeimēšonā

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

Ataškireigi nu [Field](field.md), `DateField` nav sova augstuma: raksteit `height: 1`. `value` ir rindys teksts, taidā
pīrokstā, kai nūsoka `date_format`. Īstatit jū nu Python (`dialog.due.value = "15-03-2026"`) i nūlaseit tū pošu ceļu;
`datetime.datetime.strptime(value, format)` puorviers jū datumā.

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

## Eipašeibys

| Eipašeiba | Nūklusiejums | Kas tys ir |
|---|---|---|
| `label_text` | `""` | Paraksts ar vīnu `~A~` atzeimi. |
| `label_width` | `12` | Cik kolonu aizjam paraksts, pyrma suocās rinda. |
| `date_format` | `"%d-%m-%Y"` | Kai rinda pīroksta datumu, `strftime` direktivuos. |
| `value` | `""` | Teksts rindā (juos `MaskedLine` eipašeibys `value` aliass). |

Juo bārnim ir id: `caption` ([Label](label.md)), `entry` ([MaskedLine](masked-line.md)) i `picker`
([DateButton](date-button.md)).

## Tausteni

| Tausteņs | Kū dora |
|---|---|
| cipari | Īroksteiti vītuos, kurys jim dūd formats |
| Up, Down | Mainej datumu par vītu zam teksta kursora: dīnu voi desmit, mienesi voi desmit, godu leidz pat tyukstūšam |
| Alt+Down | Izmat kalendaru |
| Alt+burts | Paraksta atzeimātais burts nūdūd fokusu rindai |

Sūļuošona puornas kai kalendarā: `31-10-2026` i vīna dīna ir `01-11-2026`.

## Verīs ari

- [`DateField` bibliotekys rūkysgruomotā](../../../reference/navml/widgets/dialog/date_field/date_field.md#datefield)
- [DateButton](date-button.md), [TimeField](time-field.md), [MaskedField](masked-field.md), [Field](field.md)
- [Dialogi i vadeiklys](../09-dialogs-and-controls.md)
