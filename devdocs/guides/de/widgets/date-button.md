<!-- source: 2d50aa797923 -->
# DateButton

Das `▐↓▌` neben einer Datumszeile und der `Calendar`, den es aufklappt: Turbo Visions `TCalendarView` mit einem Cursor,
der wählt. Die Schaltfläche liest ihre Zeile nach `date_format`, öffnet auf diesem Tag (oder heute) und schreibt den
gewählten Tag in derselben Schreibweise zurück. Ein [DateField](date-field.md) ist eine Beschriftung, eine Zeile und
diese Schaltfläche in einem.

![Eine Datumszeile mit aufgeklapptem Kalender, auf März 2026](../../en/widgets/shots/date-button.svg)

## In Markup

```nml
from navml.widgets.dialog.date_button import DateButton
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.label import Label
from navml.widgets.dialog.masked_line import MaskedLine, mask_for

#: A date line and its calendar, laid out by hand.
StartDialog(Dialog):
    modal_width: 40
    modal_height: 8
    title: "Start"

    Label:
        x: 2
        y: 2
        width: 10
        text: "~S~tarts on"
        link: day

    MaskedLine:
        id: day
        x: 13
        y: 2
        width: 12
        mask: mask_for("%d-%m-%Y")

    DateButton:
        id: picker
        x: 25
        y: 2
        width: 3
        height: 1
        link: day
        date_format: "%d-%m-%Y"
```

`link` nennt die Zeile, die die Schaltfläche liest und füllt. Alt+Down in der Zeile klappt den Kalender auf, wie ein
Klick auf die Schaltfläche.

## In Python

<!-- shot: 44x22 -->
```python
from navml.widgets.dialog.date_button import DateButton
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.label import Label
from navml.widgets.dialog.masked_line import MaskedLine, mask_for


def example() -> Dialog:
    dialog = Dialog(title="Start", modal_width=40, modal_height=8)
    day = MaskedLine(parent=dialog, x=13, y=2, width=12, mask=mask_for("%d-%m-%Y"), value="15-03-2026")
    Label(parent=dialog, x=2, y=2, width=10, text="~S~tarts on", link=day)
    DateButton(parent=dialog, x=25, y=2, width=3, height=1, link=day, date_format="%d-%m-%Y")
    return dialog
```

`button.open()` klappt den Kalender aus dem Code auf; es gibt den `Calendar` zurück, oder `None`, wenn die Zeile kein
Datum aufnehmen kann.

## Der Calendar

Der Kalender zeigt einen Monat: Monat und Jahr zwischen zwei Pfeilen in der obersten Zeile, die Namen der Wochentage,
sechs Wochen und darunter den Tag unter dem Cursor in `date_format` geschrieben -- das, was das Wählen schreiben wird.
Wochen beginnen am Montag (`first_weekday`, oder `CalendarView.default_first_weekday` für jeden Kalender). Ein Klick
auf den Monat oder das Jahr klappt eine Liste davon auf. `CalendarView` ist dasselbe Raster ohne Rahmen, für ein
eigenes Fenster.

| `CalendarView`-Eigenschaft | Standard | Bedeutung |
|---|---|---|
| `day` | `2000-01-01` | Der Tag unter dem Cursor; der gezeigte Monat ist sein Monat. |
| `first_weekday` | `0` | Der Wochentag der ersten Spalte: 0 ist Montag, 6 ist Sonntag. |
| `date_format` | `""` | Wie die Zeile unter den Wochen den Tag schreibt; leer, keine solche Zeile. |
| `system` | `"gregorian"` | Der Kalender, in dem das Raster steht, ein Schlüssel von `navml.calendars.SYSTEMS`. |
| `label` | `""` | Der Kalender, in dem die Zeile unter den Wochen den Tag schreibt. |
| `compact` | `False` | Nur die Wochen, die der Monat hat, die geschriebene Zeile direkt darunter. |

## Eigenschaften

| Eigenschaft | Standard | Bedeutung |
|---|---|---|
| `link` | `None` | Die Zeile, die die Schaltfläche liest und füllt. |
| `date_format` | `"%d-%m-%Y"` | Wie die Zeile ein Datum schreibt, in den Direktiven von `strftime`. |

## Tasten

In der Zeile:

| Taste | Wirkung |
|---|---|
| Alt+Down | Den Kalender aufklappen |
| Up, Down | Das Datum um die Stelle unter dem Caret weiterschalten |

Im Kalender:

| Taste | Wirkung |
|---|---|
| Left, Right, Up, Down | Ein Tag, eine Woche |
| PgUp, PgDn | Ein Monat |
| Ctrl+PgUp, Ctrl+PgDn | Ein Jahr |
| Home, End | Der erste und letzte Tag des Monats |
| T | Heute |
| M, Y | Die Liste der Monate oder Jahre aufklappen |
| Tab, Shift+Tab | Zwischen den Tagen, dem Monat und dem Jahr |
| Enter, Space | Den Tag wählen: Er kommt in die Zeile |
| Esc | Schließen, die Zeile bleibt, wie sie war |

Ein Klick auf einen Tag wählt ihn; ein Klick auf einen Pfeil, oder das Mausrad, blättert den Monat um.

## Siehe auch

- [`DateButton` in der Bibliotheksreferenz](../../../reference/navml/widgets/dialog/date_button/date_button.md#datebutton)
- [DateField](date-field.md), [TimeButton](time-button.md), [MaskedLine](masked-line.md),
  [HistoryList](history-list.md)
- [Dialoge und Steuerelemente](../09-dialogs-and-controls.md)
