<!-- source: 2238d4e7a151 -->
# TimeField

En rubrik, en rad som håller en tid och knappen `▐↓▌` som fäller ut en urtavla att välja en från: ett
[Field](field.md) vars historikknapp är en [TimeButton](time-button.md). Raden är en
[MaskedLine](masked-line.md) med siffror på de platser som `time_format` ger dem.

![Ett tidsfält som håller 09:30:00 i en dialogruta](../../en/widgets/shots/time-field.svg)

## I märkspråket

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

Liksom ett [DateField](date-field.md) har ett `TimeField` ingen egen höjd: skriv `height: 1`. `value` är radens
text stavad enligt `time_format`; sätt den när fältet har byggts.

Ett 12-timmarsformat (`%I:%M %p`) läses och skrivs med `am`/`pm`; ett format utan `%S` utelämnar sekunderna även på
urtavlan.

## I Python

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

## Egenskaper

| Egenskap | Standard | Vad det är |
|---|---|---|
| `label_text` | `""` | Rubriken, med en `~A~`-markering. |
| `label_width` | `12` | Hur många kolumner rubriken tar innan raden börjar. |
| `time_format` | `"%H:%M:%S"` | Hur raden stavar en tid, med `strftime`s direktiv. |
| `value` | `""` | Texten i raden (ett alias för dess `MaskedLine`s `value`). |

Dess barn har id:n: `caption` ([Label](label.md)), `entry` ([MaskedLine](masked-line.md)) och `picker`
([TimeButton](time-button.md)).

## Tangenter

| Tangent | Vad den gör |
|---|---|
| siffror | Skrivs över de platser som formatet ger dem |
| Up, Down | Stega tiden med platsen under textmarkören, runt dygnet |
| Alt+Down | Fäll ut urtavlan |
| Alt+bokstav | Rubrikens markerade bokstav ger raden fokus |

Stegningen ger minnessiffra som en klocka gör: `23:59:30` plus en minut är `00:00:30`.

## Se även

- [`TimeField` i biblioteksreferensen](../../../reference/navml/widgets/dialog/time_field/time_field.md#timefield)
- [TimeButton](time-button.md), [DateField](date-field.md), [MaskedField](masked-field.md), [Field](field.md)
- [Dialogrutor och kontroller](../09-dialogs-and-controls.md)
