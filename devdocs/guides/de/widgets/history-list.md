<!-- source: 712ab3f62a2c -->
# HistoryList

Die Liste der zuvor eingegebenen Zeilen, die die Schaltfläche `▐↓▌` daneben über einer Eingabezeile aufklappt:
`THistory` und `THistoryWindow` von Turbo Vision. Sie platzieren die Schaltfläche, eine `History`; die Liste, eine
`HistoryList`, ist das, was sie öffnet. Alle Schaltflächen, die dieselbe `history_id` nennen, teilen sich eine Liste,
die zwischen den Sitzungen in der Datenbank bleibt.

![Ein Dialog "Find" mit seinem Verlauf über der Zeile aufgeklappt, der Cursor auf dem zweiten Eintrag](../../en/widgets/shots/history-list.svg)

## In Markup

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.history import History
from navml.widgets.dialog.input_line import InputLine
from navml.widgets.dialog.label import Label

#: Ask what to look for, offering what was looked for before.
FindDialog(Dialog):
    modal_width: 44
    modal_height: 12
    title: "Find"

    Label:
        x: 2
        y: 2
        width: 20
        text: "~T~ext to find"
        link: text

    InputLine:
        id: text
        x: 3
        y: 3
        anchors:
            right: 6

    History:
        link: text
        history_id: "find"
        y: 3
        width: 3
        anchors:
            right: 3
```

Die Schaltfläche kommt direkt nach ihrer Zeile und nennt die Zeile mit `link`. Ein [Field](field.md) ist Beschriftung,
Zeile und diese Schaltfläche in einem: `history_id: "find"` an einem Feld genügt.

## In Python

<!-- shot: 48x14 -->
```python
from navml.history import HISTORY
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.history import History
from navml.widgets.dialog.input_line import InputLine
from navml.widgets.dialog.label import Label


def example() -> Dialog:
    for earlier in ("TODO", "def render", "class Widget", "import asyncio"):
        HISTORY.add("find", earlier)          # newest first: "import asyncio" on top
    dialog = Dialog(title="Find", modal_width=44, modal_height=12)
    text = InputLine(parent=dialog, x=3, y=3, width=35, value="on_key")
    Label(parent=dialog, x=2, y=2, width=20, text="~T~ext to find", link=text)
    History(parent=dialog, x=38, y=3, width=3, link=text, history_id="find")
    return dialog
```

`HISTORY` ist der Speicher, den jede Schaltfläche benutzt: `add(id, text)` legt eine Zeile obenauf (eine Liste behält
zwanzig, die neueste zuerst), `entries(id)` liest eine zurück, `remove` und `clear` vergessen. Die Liste im Bild wurde
von `History.open()` aufgeklappt, wie es Down in der Zeile tut. Es hat zuerst das eigene `on_key` der Zeile
gespeichert, daher öffnet sich die Liste auf dem zweiten Eintrag, dem davor.

Um das Getippte zu behalten, ist nichts weiter zu tun: Wird der Dialog bestätigt, wird jede Zeile mit Verlauf
gespeichert, wird er abgebrochen, nichts. Rufen Sie `button.record()` auf, um es selbst zu tun.

### Stattdessen eine feste Liste

Eine Schaltfläche, der `choices` gegeben wird, klappt diese statt eines Verlaufs auf: eine Liste, die das Programm
übergibt, etwa die Benutzer, denen eine Datei gehören darf. Sie speichert nichts, öffnet sich auf dem Eintrag, den die
Zeile schon enthält, und Tippen durchsucht sie.

```python
from navml.widgets.dialog.history import History
from navml.widgets.dialog.input_line import InputLine

owner = InputLine(x=3, y=3, width=20, value="root")
users = History(x=23, y=3, width=3, link=owner, choices=["root", "daemon", "www-data", "nobody"])
```

## Eigenschaften

`History`, die Schaltfläche:

| Eigenschaft | Standard | Bedeutung |
|---|---|---|
| `link` | `None` | Die [InputLine](input-line.md), deren Text sie sich merkt und ersetzt. |
| `history_id` | `""` | Welche Liste; alle Schaltflächen, die dieselbe id nennen, teilen sie sich. |
| `choices` | `[]` | Eine feste Liste, die statt des Verlaufs aufgeklappt wird, wenn sie nicht leer ist. |

`store` ist der `HistoryStore`, den sie liest, `HISTORY`, sofern ein Programm keinen anderen übergibt. Die
`HistoryList`, die sie aufklappt, ist ein [ListViewer](list-viewer.md), auf jeder Seite eine Spalte breiter als die
Zeile und acht Zeilen hoch, auf den Dialog zugeschnitten.

## Ereignisse und Tasten

| Taste | Wirkung |
|---|---|
| Down in der Zeile oder ein Klick auf `▐↓▌` | Speichert die Zeile und klappt die Liste auf |
| Enter, ein Doppelklick | Setzt den Eintrag in die Zeile, ganz ausgewählt, sodass Tippen ihn ersetzt |
| Esc | Schließt die Liste; die Zeile bleibt, wie sie war |
| Del | Vergisst den Eintrag unter dem Cursor (nur bei einem Verlauf) |
| Tippen | Durchsucht eine `choices`-Liste: der erste Eintrag, der so beginnt |

## Siehe auch

- [`History` und `HistoryList` in der Bibliotheksreferenz](../../../reference/navml/widgets/dialog/history/history.md#history)
- [Field](field.md), [InputLine](input-line.md), [ListViewer](list-viewer.md)
- [Die Datenbank](../12-database.md)
