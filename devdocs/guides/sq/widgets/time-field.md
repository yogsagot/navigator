<!-- source: 2238d4e7a151 -->
# TimeField

Një titull, një rresht që mban një orë dhe butoni `▐↓▌` që hap poshtë një fushë ore për të zgjedhur prej saj: një
[Field](field.md) butoni i historikut të së cilës është një [TimeButton](time-button.md). Rreshti është një
[MaskedLine](masked-line.md) me shifra në vendet që u jep `time_format`.

![Një fushë ore që mban 09:30:00 në një kuti dialogu](../../en/widgets/shots/time-field.svg)

## Në shënjim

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

Si një [DateField](date-field.md), një `TimeField` nuk ka lartësi të vetën: shkruani `height: 1`. `value` është teksti
i rreshtit në drejtshkrimin e `time_format`; caktojeni sapo të jetë ndërtuar fusha.

Një format 12-orësh (`%I:%M %p`) lexohet dhe shkruhet me `am`/`pm`; një format pa `%S` i lë sekondat jashtë edhe
fushës së orës.

## Në Python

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

## Vetitë

| Vetia | Parazgjedhja | Çfarë është |
|---|---|---|
| `label_text` | `""` | Titulli, me një varg `~A~`. |
| `label_width` | `12` | Sa kolona zë titulli para se të fillojë rreshti. |
| `time_format` | `"%H:%M:%S"` | Si e shkruan rreshti një orë, me direktivat e `strftime`. |
| `value` | `""` | Teksti në rresht (një pseudonim i `value` të `MaskedLine` së tij). |

Fëmijët e saj kanë id: `caption` ([Label](label.md)), `entry` ([MaskedLine](masked-line.md)) dhe `picker`
([TimeButton](time-button.md)).

## Tastet

| Tasti | Çfarë bën |
|---|---|
| shifrat | Shkruhen mbi vendet që u jep formati |
| Up, Down | E ndryshon orën me një hap sipas vendit nën kursorin e tekstit, duke u kthyer rreth ditës |
| Alt+Down | Hap poshtë fushën e orës |
| Alt+shkronja | Shkronja e shënuar e titullit fokuson rreshtin |

Hapat bartin siç bën një orë: `23:59:30` plus një minutë është `00:00:30`.

## Shihni edhe

- [`TimeField` në referencën e bibliotekës](../../../reference/navml/widgets/dialog/time_field/time_field.md#timefield)
- [TimeButton](time-button.md), [DateField](date-field.md), [MaskedField](masked-field.md), [Field](field.md)
- [Kutitë e dialogut dhe kontrollet](../09-dialogs-and-controls.md)
