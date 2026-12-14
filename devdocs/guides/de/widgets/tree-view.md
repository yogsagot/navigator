<!-- source: e94529c5565f -->
# TreeView

Ein Baum benannter Knoten mit Zweigen, die sich öffnen und schließen: `TTreeView` von DOS Navigator. Er ist ein
[ListViewer](list-viewer.md), dessen Zeilen die sichtbaren Knoten sind, und hat daher den Rahmen, den Cursor, die
Bildlaufleiste und das Mausrad der Liste; die Knoten sind einfache `TreeNode`-Objekte, nie Widgets, und ein Zweig
kann seine Kinder beim ersten Öffnen einlesen.

![Ein Baum der Verzeichnisse eines Projekts, "widgets" geöffnet und der Cursor auf "dialog"](../../en/widgets/shots/tree-view.svg)

## In Markup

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

Der Baum selbst wird aus Python übergeben: `root` bezeichnet im Markup die Wurzel des Dokuments, daher kann eine
Zeile die Eigenschaft nicht benennen. Setzen Sie ihn in der handgeschriebenen Hälfte nach `super().__init__()` oder
durch den, der den Dialog öffnet (`dialog.tree.root = TreeNode(...)`). Enter auf einem Knoten sendet `ChosenEvent`,
das die Python-Hälfte als `on_tree_chosen` erreicht:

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

`select(node)` öffnet jeden Zweig über einem Knoten und setzt den Cursor darauf; `selected_node` ist der Knoten unter
dem Cursor. Ein Zweig zeigt `[+]`, solange er geschlossen ist, und `[-]`, solange er geöffnet ist.

### Die Kinder erst bei Bedarf lesen

Ein Knoten, dem statt seiner Kinder ein `loader` gegeben wird, liest sie, wenn sein Zweig zum ersten Mal geöffnet
wird; so vermeidet ein Verzeichnisbaum mit der Wurzel `/`, die ganze Platte zu lesen. Ein `probe` beantwortet für das
`[+]` die Frage „Hat er welche?“, ohne sie alle zu lesen; ohne ihn zeigt ein Knoten mit Loader `[+]`, bis er geöffnet
und leer vorgefunden wird.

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

Für einen Baum, dessen Lesevorgänge warten können (ein Server, ein toter Mount), setzen Sie `load_in_background` und
`probe_in_background` auf der Ansicht: Die Lesevorgänge gehen an einen Thread, und ein Zweig zeigt sich geöffnet und
leer, bis sie eintreffen. Nachdem Sie die Knoten hinter dem Rücken der Ansicht geändert haben (`node.forget()`,
`node.set_children(...)`), rufen Sie `tree.refresh()` auf.

## Eigenschaften

| Eigenschaft | Standard | Bedeutung |
|---|---|---|
| `root` | `None` | Der oberste `TreeNode`. Wird ein anderer zugewiesen, wird er von oben gezeigt. |
| `collapsible` | `True` | Ob Zweige sich öffnen und schließen (`[+]`, `[-]`); ausgeschaltet, wird immer der ganze Baum gezeigt. |
| `type_to_search` | `True` | Ob Tippen die Schnellsuche startet; ausgeschaltet, tut das nur Ctrl+S. |
| `load_in_background` | `False` | Ob die Kinder eines geöffneten Knotens auf einem Thread gelesen werden. |
| `probe_in_background` | `False` | Ob der Probe eines ungeöffneten Knotens auf einem Thread läuft. |
| `framed`, `cursor`, `page_keys`, `error` | | Wie beim [ListViewer](list-viewer.md). |

`TreeNode(name, children=None, *, loader=None, probe=None, data=None, expanded=False)` hält in `data`, was immer das
Programm daran hängt; `names()` ist der Pfad der Namen von der Wurzel bis zu ihm.

## Ereignisse und Tasten

| Taste | Wirkung |
|---|---|
| Up, Down, PgUp, PgDn, Home, End | Bewegen, wie in einer Liste |
| Right | Den Zweig öffnen und zu seinem ersten Kind gehen |
| Left | Zum Elternknoten gehen |
| Backspace | Den Zweig des Elternknotens schließen, der Cursor auf ihn |
| Space, `+`, `-` | Den Zweig unter dem Cursor öffnen oder schließen |
| `*` | Jeden bereits gelesenen Zweig öffnen |
| Enter, ein Doppelklick | `ChosenEvent(node)` senden (`on_chosen` oder `on_<id>_chosen` auf dem Elternwidget) |
| Ctrl+S oder Tippen | Die Schnellsuche: der nächste Name, der so beginnt; `/` geht in den gefundenen Zweig, Esc beendet sie |

Ein Klick auf das `[+]` einer Zeile öffnet sie.

## Siehe auch

- [`TreeView` in der Bibliotheksreferenz](../../../reference/navml/widgets/dialog/tree_view/tree_view.md#treeview)
- [ListViewer](list-viewer.md), [FileList](file-list.md)
- [Dialoge und Steuerelemente](../09-dialogs-and-controls.md)
