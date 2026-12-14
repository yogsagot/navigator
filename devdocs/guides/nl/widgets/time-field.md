<!-- source: 2238d4e7a151 -->
# TimeField

Een opschrift, een regel met een tijd en de knop `▐↓▌` die een wijzerplaat openklapt om er een uit te kiezen: een
[Field](field.md) waarvan de geschiedenisknop een [TimeButton](time-button.md) is. De regel is een
[MaskedLine](masked-line.md) met cijfers op de plaatsen die `time_format` ze geeft.

![Een tijdveld met 09:30:00 in een dialoogvenster](../../en/widgets/shots/time-field.svg)

## In opmaak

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

Net als een [DateField](date-field.md) heeft een `TimeField` geen eigen hoogte: schrijf `height: 1`. `value` is de
tekst van de regel in de schrijfwijze van `time_format`; stel het in zodra het veld gebouwd is.

Een 12-uursnotatie (`%I:%M %p`) wordt gelezen en geschreven met `am`/`pm`; een notatie zonder `%S` laat ook de
seconden van de wijzerplaat weg.

## In Python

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

## Eigenschappen

| Eigenschap | Standaard | Wat het is |
|---|---|---|
| `label_text` | `""` | Het opschrift, met één `~A~`-markering. |
| `label_width` | `12` | Hoeveel kolommen het opschrift inneemt voordat de regel begint. |
| `time_format` | `"%H:%M:%S"` | Hoe de regel een tijd schrijft, in de directieven van `strftime`. |
| `value` | `""` | De tekst in de regel (een alias van de `value` van zijn `MaskedLine`). |

Zijn kinderen hebben id's: `caption` (het [Label](label.md)), `entry` (de [MaskedLine](masked-line.md)) en `picker`
(de [TimeButton](time-button.md)).

## Toetsen

| Toets | Wat het doet |
|---|---|
| cijfers | Getypt over de plaatsen die de notatie ze geeft |
| Up, Down | Verzet de tijd met de plaats onder de invoerpositie, rondgaand over de dag |
| Alt+Down | Klapt de wijzerplaat open |
| Alt+letter | De gemarkeerde letter van het opschrift geeft de regel de focus |

Verzetten loopt door zoals een klok: `23:59:30` plus een minuut is `00:00:30`.

## Zie ook

- [`TimeField` in de bibliotheekreferentie](../../../reference/navml/widgets/dialog/time_field/time_field.md#timefield)
- [TimeButton](time-button.md), [DateField](date-field.md), [MaskedField](masked-field.md), [Field](field.md)
- [Dialoogvensters en besturingselementen](../09-dialogs-and-controls.md)
