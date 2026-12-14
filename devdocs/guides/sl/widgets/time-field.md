<!-- source: 2238d4e7a151 -->
# TimeField

Napis, vrstica s časom in gumb `▐↓▌`, ki spusti številčnico ure, s katere ga izberete: [Field](field.md), katerega
gumb zgodovine je [TimeButton](time-button.md). Vrstica je [MaskedLine](masked-line.md) s števkami na mestih, ki
jim jih določi `time_format`.

![Časovno polje z vrednostjo 09:30:00 v pogovornem oknu](../../en/widgets/shots/time-field.svg)

## V oznakah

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

Tako kot [DateField](date-field.md) tudi `TimeField` nima lastne višine: napišite `height: 1`. `value` je besedilo
vrstice, zapisano tako, kot ga zapiše `time_format`; nastavite ga, ko je polje zgrajeno.

12-urna oblika (`%I:%M %p`) se bere in piše z `am`/`pm`; oblika brez `%S` izpusti sekunde tudi s številčnice.

## V Pythonu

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

## Lastnosti

| Lastnost | Privzeto | Kaj je |
|---|---|---|
| `label_text` | `""` | Napis, z enim zaporedjem `~A~`. |
| `label_width` | `12` | Koliko stolpcev zasede napis, preden se začne vrstica. |
| `time_format` | `"%H:%M:%S"` | Kako vrstica zapiše čas, z direktivami funkcije `strftime`. |
| `value` | `""` | Besedilo v vrstici (vzdevek za `value` njene `MaskedLine`). |

Njegovi otroci imajo id-je: `caption` ([Label](label.md)), `entry` ([MaskedLine](masked-line.md)) in `picker`
([TimeButton](time-button.md)).

## Tipke

| Tipka | Kaj naredi |
|---|---|
| števke | Se vtipkajo čez mesta, ki jim jih da oblika |
| Up, Down | Spremeni čas za enoto mesta pod kazalcem besedila (caret), s prehodom čez polnoč |
| Alt+Down | Spusti številčnico ure |
| Alt+črka | Označena črka napisa premakne fokus na vrstico |

Spreminjanje se prenaša kot pri uri: `23:59:30` in ena minuta je `00:00:30`.

## Glejte tudi

- [`TimeField` v referenčnem priročniku knjižnice](../../../reference/navml/widgets/dialog/time_field/time_field.md#timefield)
- [TimeButton](time-button.md), [DateField](date-field.md), [MaskedField](masked-field.md), [Field](field.md)
- [Pogovorna okna in kontrolniki](../09-dialogs-and-controls.md)
