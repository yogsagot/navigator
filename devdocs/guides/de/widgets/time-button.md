<!-- source: 5f9aca1879be -->
# TimeButton

Das `▐↓▌` neben einer Zeitzeile und der `TimePicker`, den es aufklappt: ein kleines Zifferblatt mit Stunden, Minuten
und Sekunden nebeneinander und je einem Pfeil darüber und darunter. Die Schaltfläche liest ihre Zeile nach
`time_format`, öffnet auf dieser Zeit (oder jetzt) und schreibt die gewählte Zeit in derselben Schreibweise zurück.
Ein [TimeField](time-field.md) ist eine Beschriftung, eine Zeile und diese Schaltfläche in einem.

![Eine Zeitzeile mit aufgeklapptem Wähler auf 09:30:00](../../en/widgets/shots/time-button.svg)

## In Markup

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.label import Label
from navml.widgets.dialog.masked_line import MaskedLine, mask_for
from navml.widgets.dialog.time_button import TimeButton

#: A time line and its picker, laid out by hand.
MeetingDialog(Dialog):
    modal_width: 40
    modal_height: 8
    title: "Meeting"

    Label:
        x: 2
        y: 2
        width: 10
        text: "~B~egins at"
        link: hour

    MaskedLine:
        id: hour
        x: 13
        y: 2
        width: 10
        mask: mask_for("%H:%M:%S")

    TimeButton:
        id: picker
        x: 23
        y: 2
        width: 3
        height: 1
        link: hour
        time_format: "%H:%M:%S"
```

`link` nennt die Zeile, die die Schaltfläche liest und füllt. Alt+Down in der Zeile klappt den Wähler auf, wie ein
Klick auf die Schaltfläche.

## In Python

<!-- shot: 44x14 -->
```python
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.label import Label
from navml.widgets.dialog.masked_line import MaskedLine, mask_for
from navml.widgets.dialog.time_button import TimeButton


def example() -> Dialog:
    dialog = Dialog(title="Meeting", modal_width=40, modal_height=8)
    hour = MaskedLine(parent=dialog, x=13, y=2, width=10, mask=mask_for("%H:%M:%S"), value="09:30:00")
    Label(parent=dialog, x=2, y=2, width=10, text="~B~egins at", link=hour)
    TimeButton(parent=dialog, x=23, y=2, width=3, height=1, link=hour, time_format="%H:%M:%S")
    return dialog
```

`button.open()` klappt den Wähler aus dem Code auf; es gibt den `TimePicker` zurück, oder `None`, wenn die Zeile keine
Zeit aufnehmen kann.

## Der TimePicker

| `TimePicker`-Eigenschaft | Standard | Bedeutung |
|---|---|---|
| `values` | `(0, 0, 0)` | Stunden, Minuten und Sekunden, immer im 24-Stunden-Format. |
| `column` | `0` | Welchen davon die Tasten weiterschalten: 0, 1 oder 2. |
| `seconds` | `True` | Ob die Sekunden gezeigt und weitergeschaltet werden. |
| `twelve` | `False` | Ob die Stunde als 1 bis 12 gezeigt wird, mit einer Spalte `am`/`pm` am Ende. |

Die Schaltfläche setzt `seconds` und `twelve` nach ihrem Format: `%S` zeigt die Sekunden, `%p` die Spalte `am`/`pm`.

## Eigenschaften

| Eigenschaft | Standard | Bedeutung |
|---|---|---|
| `link` | `None` | Die Zeile, die die Schaltfläche liest und füllt. |
| `time_format` | `"%H:%M:%S"` | Wie die Zeile eine Zeit schreibt, in den Direktiven von `strftime`. |

## Tasten

In der Zeile:

| Taste | Wirkung |
|---|---|
| Alt+Down | Den Wähler aufklappen |
| Up, Down | Die Zeit um die Stelle unter dem Caret weiterschalten |

Im Wähler:

| Taste | Wirkung |
|---|---|
| Left, Right, Tab, Shift+Tab | Stunden, Minuten oder Sekunden auswählen |
| Up, Down | Den ausgewählten Wert um eins weiterschalten, am Ende wieder von vorn |
| PgUp, PgDn | Ihn um zehn weiterschalten |
| zwei Ziffern | Ihn setzen und zum nächsten weitergehen |
| N | Jetzt |
| A, P | Vormittag oder Nachmittag, bei einem 12-Stunden-Zifferblatt |
| Enter | Wählen: Die Zeit kommt in die Zeile |
| Esc | Schließen, die Zeile bleibt, wie sie war |

Ein Klick auf eine Zahl wählt sie aus, ein Klick auf `▲` oder `▼` schaltet sie weiter, und das Mausrad über einer
Zahl schaltet diese weiter.

## Siehe auch

- [`TimeButton` in der Bibliotheksreferenz](../../../reference/navml/widgets/dialog/time_button/time_button.md#timebutton)
- [TimeField](time-field.md), [DateButton](date-button.md), [MaskedLine](masked-line.md)
- [Dialoge und Steuerelemente](../09-dialogs-and-controls.md)
