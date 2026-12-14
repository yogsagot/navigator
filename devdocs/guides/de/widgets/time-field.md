<!-- source: 2238d4e7a151 -->
# TimeField

Eine Beschriftung, eine Zeile mit einer Uhrzeit und die Schaltfläche `▐↓▌`, die ein Zifferblatt zum Auswählen aufklappt: ein [Field](field.md), dessen Verlaufsschaltfläche ein [TimeButton](time-button.md) ist. Die Zeile ist eine [MaskedLine](masked-line.md) mit Ziffern an den Stellen, die `time_format` ihnen gibt.

![Ein Zeitfeld mit 09:30:00 in einem Dialog](../../en/widgets/shots/time-field.svg)

## In Markup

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

Wie ein [DateField](date-field.md) hat ein `TimeField` keine eigene Höhe: Schreiben Sie `height: 1`. `value` ist der Text der Zeile in der Schreibweise von `time_format`; setzen Sie ihn, sobald das Feld aufgebaut ist.

Ein 12-Stunden-Format (`%I:%M %p`) wird mit `am`/`pm` gelesen und geschrieben; ein Format ohne `%S` lässt die Sekunden auch auf dem Zifferblatt weg.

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

## Eigenschaften

| Eigenschaft | Standard | Bedeutung |
|---|---|---|
| `label_text` | `""` | Die Beschriftung, mit einer `~A~`-Markierung. |
| `label_width` | `12` | Wie viele Spalten die Beschriftung einnimmt, bevor die Zeile beginnt. |
| `time_format` | `"%H:%M:%S"` | Wie die Zeile eine Uhrzeit schreibt, in den Direktiven von `strftime`. |
| `value` | `""` | Der Text in der Zeile (ein Alias von `value` ihrer `MaskedLine`). |

Seine Kinder haben Ids: `caption` (das [Label](label.md)), `entry` (die [MaskedLine](masked-line.md)) und `picker` (der [TimeButton](time-button.md)).

## Tasten

| Taste | Wirkung |
|---|---|
| Ziffern | Werden über die Stellen getippt, die das Format ihnen gibt |
| Up, Down | Die Uhrzeit um die Stelle unter der Einfügemarke ändern, über die Tagesgrenze hinweg umlaufend |
| Alt+Down | Das Zifferblatt aufklappen |
| Alt+Buchstabe | Der markierte Buchstabe der Beschriftung fokussiert die Zeile |

Das Weiterzählen überträgt wie eine Uhr: `23:59:30` plus eine Minute ist `00:00:30`.

## Siehe auch

- [`TimeField` in der Bibliotheksreferenz](../../../reference/navml/widgets/dialog/time_field/time_field.md#timefield)
- [TimeButton](time-button.md), [DateField](date-field.md), [MaskedField](masked-field.md), [Field](field.md)
- [Dialoge und Steuerelemente](../09-dialogs-and-controls.md)
