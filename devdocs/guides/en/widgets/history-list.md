# HistoryList

The list of lines typed before, dropped over an input line by the `▐↓▌` button beside it: Turbo Vision's `THistory`
and `THistoryWindow`. You place the button, a `History`; the list, a `HistoryList`, is what it opens. Every button
naming the same `history_id` shares one list, kept in the database between sessions.

![A "Find" dialog with its history dropped over the line, the cursor on the second entry](shots/history-list.svg)

## In markup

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

The button goes straight after its line and names the line by `link`. A [Field](field.md) is a caption, a line and
this button in one: `history_id: "find"` on a field is all it takes.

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

`HISTORY` is the store every button uses: `add(id, text)` puts a line on top (a list keeps twenty, newest first),
`entries(id)` reads one back, `remove` and `clear` forget. The picture's list was dropped by `History.open()`, as Down
in the line does. It recorded the line's own `on_key` first, so the list opens on the second entry, the one before.

Nothing more has to be done to remember what is typed: accepting the dialog records every line with a history, and
cancelling it records nothing. Call `button.record()` to do it yourself.

### A fixed list instead

A button given `choices` drops those instead of a history: a list the program hands in, such as the users a file may
be given to. It records nothing, opens on the entry the line already holds, and typing searches it.

```python
from navml.widgets.dialog.history import History
from navml.widgets.dialog.input_line import InputLine

owner = InputLine(x=3, y=3, width=20, value="root")
users = History(x=23, y=3, width=3, link=owner, choices=["root", "daemon", "www-data", "nobody"])
```

## Properties

`History`, the button:

| Property | Default | What it is |
|---|---|---|
| `link` | `None` | The [InputLine](input-line.md) whose text it remembers and replaces. |
| `history_id` | `""` | Which list; every button naming the same id shares it. |
| `choices` | `[]` | A fixed list to drop instead of the history, when not empty. |

`store` is the `HistoryStore` it reads, `HISTORY` unless a program hands in another. The `HistoryList` it drops is a
[ListViewer](list-viewer.md) one column wider than the line on each side and eight rows tall, clipped to the dialog.

## Events and keys

| Key | What it does |
|---|---|
| Down in the line, or a click on `▐↓▌` | Record the line and drop the list |
| Enter, a double click | Put the entry in the line, selected whole, so typing replaces it |
| Esc | Close the list; the line stays as it was |
| Del | Forget the entry under the cursor (a history only) |
| Typing | Search a `choices` list: the first entry that begins so |

## See also

- [`History` and `HistoryList` in the reference](../../../reference/navml/widgets/dialog/history/history.md#history)
- [Field](field.md), [InputLine](input-line.md), [ListViewer](list-viewer.md)
- [The database](../12-database.md)
