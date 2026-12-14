<!-- source: 10fdcd9cbfc8 -->
# MaskedLine

Eine Zeile, deren Ziffern feste Plätze haben: ein Datum, eine Uhrzeit, ein Dateimodus. Die Trennzeichen gehören zur
Zeile und lassen sich nicht überschreiben; nur eine Ziffer kommt hinein, und zwar an einen Platz für eine Ziffer.
Darunter liegt eine [InputLine](input-line.md), sodass sie dort sitzt, wo eine solche sitzen würde.

![Zwei maskierte Zeilen in einem Dialog: ein Datum und ein oktaler Dateimodus](../../en/widgets/shots/masked-line.svg)

## In Markup

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.label import Label
from navml.widgets.dialog.masked_line import MaskedLine

#: Set a file's date and mode.
StampDialog(Dialog):
    modal_width: 36
    modal_height: 11
    title: "Stamp"

    Label:
        x: 2
        y: 2
        width: 8
        text: "~D~ate"
        link: date

    MaskedLine:
        id: date
        x: 11
        y: 2
        width: 12
        mask: "99-99-9999"

    Label:
        x: 2
        y: 4
        width: 8
        text: "~M~ode"
        link: mode

    MaskedLine:
        id: mode
        x: 11
        y: 4
        width: 6
        mask: "9999"
        base: 8
```

`mask` ist die Form: `9` ist ein Platz für eine Ziffer, `A` ein Platz für das `a` oder `p` des `am`/`pm` einer
12-Stunden-Uhrzeit, und alles andere wird als es selbst gezeichnet und übersprungen. `mask_for("%d-%m-%Y")` (im
selben Modul) leitet eine Maske aus einem `strftime`-Format ab.

## In Python

<!-- shot: 42x13 -->
```python
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.label import Label
from navml.widgets.dialog.masked_line import MaskedLine


def example() -> Dialog:
    dialog = Dialog(title="Stamp", modal_width=36, modal_height=11)
    date = MaskedLine(parent=dialog, x=11, y=2, width=12, mask="99-99-9999", value="31-12-1999")
    mode = MaskedLine(parent=dialog, x=11, y=4, width=6, mask="9999", base=8, value="0644")
    Label(parent=dialog, x=2, y=2, width=8, text="~D~ate", link=date)
    Label(parent=dialog, x=2, y=4, width=8, text="~M~ode", link=mode)
    return dialog
```

`value` ist der ganze Text, Trennzeichen eingeschlossen. Eine leere Zeile bleibt leer, bis eine Ziffer
hineinkommt; danach ist ein leerer Platz ein Leerzeichen, prüfen Sie `value` also, bevor Sie es als Datum lesen.

## Eigenschaften

| Eigenschaft | Standard | Bedeutung |
|---|---|---|
| `mask` | `""` | Die Form: `9` der Platz einer Ziffer, `A` ein `am`/`pm`-Platz, alles andere ein Literal. |
| `base` | `10` | Welche Ziffern ein Platz annimmt, `0` bis `base - 1`; acht für einen Dateimodus. |
| `page_keys` | `True` | Ob PgUp und PgDn den Platz um zehn verstellen; ausgeschaltet, werden sie nach außen weitergereicht. |
| `value` | `""` | Der Text, wie bei der [InputLine](input-line.md). |

## Tasten

| Taste | Wirkung |
|---|---|
| Eine Ziffer | Überschreibt den Platz unter der Schreibmarke; die Schreibmarke geht zum nächsten weiter |
| `a`, `p` | Setzt den `am`/`pm`-Platz, wo auch immer die Schreibmarke steht |
| Left, Right, Home, End | Zwischen den Plätzen wechseln |
| Up, Down | Verstellen die Zahl unter der Schreibmarke um den Wert des Platzes, mit Übertrag und Umlauf |
| PgUp, PgDn | Verstellen um das Zehnfache davon |
| Delete, Backspace | Leeren den Platz unter der Schreibmarke; Backspace geht danach einen Schritt zurück |
| Alt+Down | Klappt die Auswahl ihrer Schaltfläche auf, in einem [DateField](date-field.md) oder einem [TimeField](time-field.md) |

Jede andere Taste wird abgewiesen, Buchstaben und Einfügen eingeschlossen, abgesehen von denen des Dialogs selbst.

## Siehe auch

- [`MaskedLine` in der Bibliotheksreferenz](../../../reference/navml/widgets/dialog/masked_line/masked_line.md#maskedline)
- [MaskedField](masked-field.md), [DateField](date-field.md), [TimeField](time-field.md), [InputLine](input-line.md)
- [Dialoge und Steuerelemente](../09-dialogs-and-controls.md)
