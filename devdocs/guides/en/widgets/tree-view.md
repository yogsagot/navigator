# TreeView

A tree of named nodes with branches that open and close: DOS Navigator's `TTreeView`. It is a
[ListViewer](list-viewer.md) whose rows are the nodes on show, so it has the list's frame, cursor, scroll bar and
wheel; the nodes are plain `TreeNode` objects, never widgets, and a branch can read its children the first time it
is opened.

![A tree of a project's directories, with "widgets" open and the cursor on "dialog"](shots/tree-view.svg)

## In markup

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.tree_view import TreeView

#: Pick a directory of a project.
FolderDialog(Dialog):
    modal_width: 36
    modal_height: 15
    title: "Choose folder"

    TreeView:
        id: tree
        framed: False
        x: 2
        y: 2
        height: 9
        anchors:
            right: 2
```

The tree itself is handed in from Python: `root` means the document's root in markup, so a line cannot name the
property. Give it in the hand-written half, after `super().__init__()`, or from whoever opens the dialog
(`dialog.tree.root = TreeNode(...)`). Enter on a node emits `ChosenEvent`, which reaches the Python half as
`on_tree_chosen`:

```python
from navml.widgets.dialog.tree_view import ChosenEvent


class FolderDialog:  # the hand-written half of the document above
    async def on_tree_chosen(self, event: ChosenEvent) -> bool:
        self.close("/".join(event.node.names()))
        return True
```

## In Python

<!-- shot: 40x17 -->
```python
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.tree_view import TreeNode, TreeView


def example() -> Dialog:
    dialog = Dialog(title="Choose folder", modal_width=36, modal_height=15)
    tree = TreeView(parent=dialog, x=2, y=2, width=32, height=9, framed=False)
    dialog_node = TreeNode("dialog", [TreeNode("button"), TreeNode("list_viewer"), TreeNode("tree_view")])
    tree.root = TreeNode("navml", [
        TreeNode("locales"),
        TreeNode("models"),
        TreeNode("widgets", [dialog_node, TreeNode("layout"), TreeNode("menu")]),
        TreeNode("tests"),
    ], expanded=True)
    tree.select(dialog_node)
    tree.focus()
    return dialog
```

`select(node)` opens every branch above a node and puts the cursor on it; `selected_node` is the node under the
cursor. A branch shows `[+]` while closed and `[-]` while open.

### Reading the children when asked

A node given a `loader` instead of its children reads them the first time its branch is opened, which is how a
directory tree rooted at `/` avoids reading the whole disk. A `probe` answers "has it any?" for the `[+]` without
reading them all; without one, a node with a loader shows `[+]` until it is opened and found empty.

```python
import os
from pathlib import Path

from navml.widgets.dialog.tree_view import TreeNode


def directories(node: TreeNode) -> list[TreeNode]:
    path = Path(node.data)
    return [
        TreeNode(entry.name, loader=directories, data=entry.path)
        for entry in sorted(os.scandir(path), key=lambda entry: entry.name)
        if entry.is_dir(follow_symlinks=False)
    ]


home = TreeNode("~", loader=directories, data=os.path.expanduser("~"), expanded=True)
```

For a tree whose reads may wait (a server, a dead mount), set `load_in_background` and `probe_in_background` on the
view: the reads go to a thread, and a branch shows open and empty until they land. After changing the nodes behind
the view's back (`node.forget()`, `node.set_children(...)`), call `tree.refresh()`.

## Properties

| Property | Default | What it is |
|---|---|---|
| `root` | `None` | The top `TreeNode`. Assigning another shows it from the top. |
| `collapsible` | `True` | Whether branches open and close (`[+]`, `[-]`); off, the whole tree is always shown. |
| `type_to_search` | `True` | Whether typing starts the quick search; off, only Ctrl+S does. |
| `load_in_background` | `False` | Whether an opened node's children are read on a thread. |
| `probe_in_background` | `False` | Whether an unopened node's probe runs on a thread. |
| `framed`, `cursor`, `page_keys`, `error` | | As [ListViewer](list-viewer.md)'s. |

`TreeNode(name, children=None, *, loader=None, probe=None, data=None, expanded=False)` keeps whatever the program
hangs on it in `data`; `names()` is the path of names from the root down to it.

## Events and keys

| Key | What it does |
|---|---|
| Up, Down, PgUp, PgDn, Home, End | Move, as in a list |
| Right | Open the branch and go to its first child |
| Left | Go to the parent node |
| Backspace | Close the parent's branch, the cursor onto it |
| Space, `+`, `-` | Open or close the branch under the cursor |
| `*` | Open every branch already read |
| Enter, a double click | Emit `ChosenEvent(node)` (`on_chosen`, or `on_<id>_chosen` on the parent) |
| Ctrl+S, or typing | The quick search: the next name that begins so; `/` goes into the branch matched, Esc ends it |

A click on a row's `[+]` opens it.

## See also

- [`TreeView` in the reference](../../../reference/navml/widgets/dialog/tree_view/tree_view.md#treeview)
- [ListViewer](list-viewer.md), [FileList](file-list.md)
- [Dialogs and controls](../09-dialogs-and-controls.md)
