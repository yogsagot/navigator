<!-- source: 9a294b3f4fbf -->
# DateField

En rubrik, en rad som håller ett datum och knappen `▐↓▌` som fäller ut en kalender att välja ett datum ur: ett
[Field](field.md) vars historikknapp är en [DateButton](date-button.md). Raden är en
[MaskedLine](masked-line.md) med siffror på de platser som `date_format` ger dem.

![Ett datumfält som håller 15-03-2026 i en dialogruta](../../en/widgets/shots/date-field.svg)

## I märkspråket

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

Till skillnad från ett [Field](field.md) har ett `DateField` ingen egen höjd: skriv `height: 1`. `value` är radens
text, stavad enligt `date_format`. Ge den ett startvärde från Python (`dialog.due.value = "15-03-2026"`) och läs
tillbaka den på samma sätt; `datetime.datetime.strptime(value, format)` gör om den till ett datum.

## I Python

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

## Egenskaper

| Egenskap | Standard | Vad det är |
|---|---|---|
| `label_text` | `""` | Rubriken, med en `~A~`-sekvens. |
| `label_width` | `12` | Hur många kolumner rubriken tar innan raden börjar. |
| `date_format` | `"%d-%m-%Y"` | Hur raden stavar ett datum, med direktiven från `strftime`. |
| `value` | `""` | Texten i raden (ett alias för dess `MaskedLine`s `value`). |

Dess barn har id:n: `caption` ([Label](label.md)), `entry` ([MaskedLine](masked-line.md)) och `picker`
([DateButton](date-button.md)).

## Tangenter

| Tangent | Vad den gör |
|---|---|
| siffror | Skrivs över de platser som formatet ger dem |
| Up, Down | Stegar datumet med platsen under textmarkören: en dag eller tio, en månad eller tio, ett år upp till tusen |
| Alt+Down | Fäller ut kalendern |
| Alt+bokstav | Rubrikens markerade bokstav ger fokus åt raden |

Stegningen går vidare som i en kalender: `31-10-2026` plus en dag är `01-11-2026`.

## Se även

- [`DateField` i biblioteksreferensen](../../../reference/navml/widgets/dialog/date_field/date_field.md#datefield)
- [DateButton](date-button.md), [TimeField](time-field.md), [MaskedField](masked-field.md), [Field](field.md)
- [Dialogrutor och kontroller](../09-dialogs-and-controls.md)
