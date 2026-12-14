<!-- source: 9a294b3f4fbf -->
# DateField

Een opschrift, een regel met een datum en de knop `▐↓▌` die een kalender openklapt om er een uit te kiezen: een
[Field](field.md) waarvan de geschiedenisknop een [DateButton](date-button.md) is. De regel is een
[MaskedLine](masked-line.md) met cijfers op de plaatsen die `date_format` ze geeft.

![Een datumveld met 15-03-2026 in een dialoogvenster](../../en/widgets/shots/date-field.svg)

## In opmaak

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

Anders dan een [Field](field.md) heeft een `DateField` geen eigen hoogte: schrijf `height: 1`. `value` is de tekst van
de regel, gespeld volgens `date_format`. Vul hem vanuit Python (`dialog.due.value = "15-03-2026"`) en lees hem op
dezelfde manier terug; `datetime.datetime.strptime(value, format)` maakt er een datum van.

## In Python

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

## Eigenschappen

| Eigenschap | Standaard | Wat het is |
|---|---|---|
| `label_text` | `""` | Het opschrift, met één `~A~`-reeks. |
| `label_width` | `12` | Hoeveel kolommen het opschrift inneemt voordat de regel begint. |
| `date_format` | `"%d-%m-%Y"` | Hoe de regel een datum spelt, in de directieven van `strftime`. |
| `value` | `""` | De tekst in de regel (een alias van de `value` van zijn `MaskedLine`). |

Zijn kinderen hebben id's: `caption` (het [Label](label.md)), `entry` (de [MaskedLine](masked-line.md)) en `picker`
(de [DateButton](date-button.md)).

## Toetsen

| Toets | Wat het doet |
|---|---|
| cijfers | Overschrijven de plaatsen die het formaat ze geeft |
| Up, Down | Verzetten de datum met de plaats onder de invoerpositie: een dag of tien, een maand of tien, een jaar tot duizend |
| Alt+Down | Klapt de kalender open |
| Alt+letter | De gemarkeerde letter van het opschrift brengt de focus naar de regel |

Verzetten loopt door zoals een kalender: `31-10-2026` plus een dag is `01-11-2026`.

## Zie ook

- [`DateField` in de bibliotheekreferentie](../../../reference/navml/widgets/dialog/date_field/date_field.md#datefield)
- [DateButton](date-button.md), [TimeField](time-field.md), [MaskedField](masked-field.md), [Field](field.md)
- [Dialoogvensters en besturingselementen](../09-dialogs-and-controls.md)
