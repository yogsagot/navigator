<!-- source: 9a294b3f4fbf -->
# DateField

Eine Beschriftung, eine Zeile mit einem Datum und die Schaltfläche `▐↓▌`, die einen Kalender zum Auswählen aufklappt:
ein [Field](field.md), dessen Verlaufsschaltfläche ein [DateButton](date-button.md) ist. Die Zeile ist eine
[MaskedLine](masked-line.md) mit Ziffern an den Stellen, die `date_format` ihnen zuweist.

![Ein Datumsfeld mit 15-03-2026 in einem Dialog](../../en/widgets/shots/date-field.svg)

## In Markup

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

Anders als ein [Field](field.md) hat ein `DateField` keine eigene Höhe: Schreiben Sie `height: 1`. `value` ist der
Text der Zeile, in der Schreibweise von `date_format`. Belegen Sie ihn aus Python vor
(`dialog.due.value = "15-03-2026"`) und lesen Sie ihn auf dieselbe Weise zurück;
`datetime.datetime.strptime(value, format)` macht daraus ein Datum.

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

## Eigenschaften

| Eigenschaft | Standard | Bedeutung |
|---|---|---|
| `label_text` | `""` | Die Beschriftung, mit einem `~A~`-Abschnitt. |
| `label_width` | `12` | Wie viele Spalten die Beschriftung einnimmt, bevor die Zeile beginnt. |
| `date_format` | `"%d-%m-%Y"` | Wie die Zeile ein Datum schreibt, in den Direktiven von `strftime`. |
| `value` | `""` | Der Text in der Zeile (ein Alias für `value` ihrer `MaskedLine`). |

Seine Kinder haben ids: `caption` (das [Label](label.md)), `entry` (die [MaskedLine](masked-line.md)) und `picker`
(der [DateButton](date-button.md)).

## Tasten

| Taste | Wirkung |
|---|---|
| Ziffern | Werden über die Stellen getippt, die das Format ihnen gibt |
| Up, Down | Ändern das Datum um die Stelle unter der Einfügemarke: einen Tag oder zehn, einen Monat oder zehn, ein Jahr bis tausend |
| Alt+Down | Klappt den Kalender auf |
| Alt+Buchstabe | Der markierte Buchstabe der Beschriftung fokussiert die Zeile |

Das Weiterzählen läuft über wie in einem Kalender: `31-10-2026` plus ein Tag ist `01-11-2026`.

## Siehe auch

- [`DateField` in der Bibliotheksreferenz](../../../reference/navml/widgets/dialog/date_field/date_field.md#datefield)
- [DateButton](date-button.md), [TimeField](time-field.md), [MaskedField](masked-field.md), [Field](field.md)
- [Dialoge und Steuerelemente](../09-dialogs-and-controls.md)
