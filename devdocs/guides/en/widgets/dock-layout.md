# DockLayout

Children docked against the edges, and whatever is left in the middle filled. Each child says where with its `dock`
style hint and how thick with its `basis`. It paints nothing itself; here it holds two lists and two lines of text
in a dialog.

![A dialog with a line docked at the top, one at the bottom, a list on the left and a list filling the rest](shots/dock-layout.svg)

## In markup

The hints go in the child's `style:` block. The edge children carve their strips off what is left in the order they
come, so the first `top` is the topmost and a `left` after it starts below it.

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.list_viewer import ListViewer
from navml.widgets.dialog.static_text import StaticText
from navml.widgets.layout.dock_layout import DockLayout

#: A browser: folders on the left, their files filling the rest.
BrowseDialog(Dialog):
    modal_width: 50
    modal_height: 15
    title: "Browse"
    buttons: "ok"

    DockLayout:
        x: 2
        y: 2
        width: 46
        height: 8

        StaticText:
            text: "/home/user"
            style:
                dock: top
                basis: 1

        StaticText:
            text: "3 folders, 4 files"
            style:
                dock: bottom
                basis: 1

        ListViewer:
            id: folders
            items: ["bin", "docs", "src"]
            style:
                dock: left
                basis: 14

        ListViewer:
            id: files
            items: ["LICENSE", "Makefile", "README.md", "setup.cfg"]
```

## In Python

The same hints are given with `merge_style`, a mapping or a declaration string:

<!-- shot: 56x17 -->
```python
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.list_viewer import ListViewer
from navml.widgets.dialog.static_text import StaticText
from navml.widgets.layout.dock_layout import DockLayout


def example() -> Dialog:
    dialog = Dialog(title="Browse", buttons="ok", modal_width=50, modal_height=15)
    dock = DockLayout(parent=dialog, x=2, y=2, width=46, height=8)
    path = StaticText(parent=dock, text="/home/user")
    path.merge_style({"dock": "top", "basis": 1})
    count = StaticText(parent=dock, text="3 folders, 4 files")
    count.merge_style("dock: bottom; basis: 1")
    folders = ListViewer(parent=dock, items=["bin", "docs", "src"])
    folders.merge_style({"dock": "left", "basis": 14})
    ListViewer(parent=dock, items=["LICENSE", "Makefile", "README.md", "setup.cfg"])  # fills the rest
    return dialog
```

## Hints, read off each child

| Hint | Default | What it is |
|---|---|---|
| `dock` | `fill` | `top`, `bottom`, `left`, `right`, `fill` or `none`. |
| `basis` | `0` | The child's thickness against its edge: rows for `top` and `bottom`, columns for `left` and `right`. |

- Every `fill` child gets **the same** leftover rectangle, so several of them are layers, the later painted over the
  earlier; they are placed after every edge, wherever they come among the children.
- `none` leaves the child's geometry alone: for something floating over the rest.
- A hidden child gets no strip, and the others take its room.

The layout has no properties of its own.

## See also

- [`DockLayout` in the reference](../../../reference/navml/widgets/layout/dock_layout/dock_layout.md#docklayout)
- [StackLayout](stack-layout.md), [HorizontalLayout](horizontal-layout.md), [VerticalLayout](vertical-layout.md),
  [GridLayout](grid-layout.md)
- [Dialogs and controls](../09-dialogs-and-controls.md#layouts)
