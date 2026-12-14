# ListViewer

A scrolling list with a cursor, inside a frame of its own: Turbo Vision's `TListViewer`. It paints its own rows, so a
row is any value, never a widget; a scroll bar appears on the right frame once the list is longer than its rows.
[TreeView](tree-view.md), [FileList](file-list.md) and [HistoryList](history-list.md) are lists of this kind.

![A list of colour schemes in a dialog, the cursor on "nord"](shots/list-viewer.svg)

## In markup

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.label import Label
from navml.widgets.dialog.list_viewer import ListViewer

#: Pick a colour scheme.
SchemeDialog(Dialog):
    modal_width: 36
    modal_height: 14
    title: "Colour scheme"

    Label:
        x: 2
        y: 2
        width: 20
        text: "~S~chemes"
        link: schemes

    ListViewer:
        id: schemes
        framed: False
        x: 3
        y: 3
        height: 6
        anchors:
            right: 3
        items: ["default", "dark", "norton", "nord", "gruvbox", "paper", "phosphor", "sepia"]
```

In a dialog a list goes without its own frame (`framed: False`), as DOS Navigator's did: the dialog's frame is
enough, and the scroll bar takes the last column. `items` and `cursor` are seeded, never bound: the list moves the cursor itself, and a list is replaced, not changed
in place, to count as changed (`schemes.items = [*schemes.items, "ember"]`).

## In Python

<!-- shot: 42x16 -->
```python
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.label import Label
from navml.widgets.dialog.list_viewer import ListViewer

SCHEMES = ["default", "dark", "norton", "nord", "gruvbox", "paper", "phosphor", "sepia"]


def example() -> Dialog:
    dialog = Dialog(title="Colour scheme", modal_width=36, modal_height=14)
    schemes = ListViewer(parent=dialog, x=3, y=3, width=30, height=6, framed=False, items=SCHEMES, cursor=3)
    Label(parent=dialog, x=2, y=2, width=20, text="~S~chemes", link=schemes)
    schemes.focus()
    return dialog
```

`selected` is the item under the cursor (`schemes.selected == "nord"`), or `None` in an empty list.

What a row says, the frame's captions and what Enter means are methods to override:

```python
from typing import Any

from navml.widgets.dialog.list_viewer import ListViewer


class SchemeList(ListViewer):
    def row_text(self, index: int, item: Any) -> str:
        return f" {index + 1}. {item}"       # str(item) by default

    def title_text(self) -> str:
        return "Schemes"                     # written into the top frame

    def footer_text(self) -> str:
        return f"{len(self.items)} schemes"  # written into the bottom frame

    async def choose(self) -> bool:
        """Enter, or a double click on a row: close the dialog with it."""
        self.parent.close(self.selected)
        return True
```

## Properties

| Property | Default | What it is |
|---|---|---|
| `items` | `[]` | What is listed. Seeded, never bound; replace it to change it. |
| `cursor` | `0` | The row the cursor is on. Seeded, never bound. |
| `scroll` | `0` | The first row shown; it follows the cursor by itself. |
| `header` | `0` | Lines kept under the top frame, for column headings. |
| `framed` | `True` | Whether the list draws its own frame; off, the scroll bar takes the last column. |
| `tooltips` | `[]` | A tooltip per item, in the items' order. |
| `page_keys` | `True` | Whether PgUp and PgDn page the list; off, they pass on outward (to a tab view). |
| `error` | `None` | A message shown in place of the rows. |

The cursor row shows only while the list has the keyboard.

## Keys

| Key | What it does |
|---|---|
| Up, Down | The previous or next row |
| PgUp, PgDn | A page up or down |
| Home, End | The first or last row |
| Enter | `choose()`: nothing, until a subclass says |

A click moves the cursor and a held button drags it, scrolling past the edges; a double click is `choose()`; the
wheel scrolls three rows.

## See also

- [`ListViewer` in the reference](../../../reference/navml/widgets/dialog/list_viewer/list_viewer.md#listviewer)
- [TreeView](tree-view.md), [FileList](file-list.md), [HistoryList](history-list.md), [ScrollBar](scroll-bar.md)
- [Dialogs and controls](../09-dialogs-and-controls.md)
