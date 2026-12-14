<!-- source: e94529c5565f -->
# TreeView

Un arbore de noduri cu nume, cu ramuri care se deschid și se închid: `TTreeView` din DOS Navigator. Este o
[ListViewer](list-viewer.md) ale cărei rânduri sunt nodurile afișate, așa că are cadrul, cursorul, bara de derulare și
rotița listei; nodurile sunt obiecte `TreeNode` simple, niciodată widgeturi, iar o ramură își poate citi copiii prima
dată când este deschisă.

![Un arbore cu directoarele unui proiect, cu „widgets” deschis și cursorul pe „dialog”](../../en/widgets/shots/tree-view.svg)

## În marcaj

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

Arborele însuși este dat din Python: în marcaj, `root` înseamnă rădăcina documentului, așa că o linie nu poate numi
proprietatea. Dați-l în jumătatea scrisă manual, după `super().__init__()`, sau din codul care deschide caseta de
dialog (`dialog.tree.root = TreeNode(...)`). Enter pe un nod emite `ChosenEvent`, care ajunge în jumătatea Python ca
`on_tree_chosen`:

```python
from navml.widgets.dialog.tree_view import ChosenEvent


class FolderDialog:  # the hand-written half of the document above
    async def on_tree_chosen(self, event: ChosenEvent) -> bool:
        self.close("/".join(event.node.names()))
        return True
```

## În Python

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

`select(node)` deschide fiecare ramură de deasupra unui nod și pune cursorul pe el; `selected_node` este nodul de sub
cursor. O ramură afișează `[+]` cât este închisă și `[-]` cât este deschisă.

### Citirea copiilor la cerere

Un nod care primește un `loader` în locul copiilor săi îi citește prima dată când ramura lui este deschisă; așa evită
un arbore de directoare cu rădăcina în `/` să citească tot discul. Un `probe` răspunde la „are vreunul?” pentru `[+]`
fără a-i citi pe toți; fără el, un nod cu `loader` afișează `[+]` până când este deschis și găsit gol.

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

Pentru un arbore ale cărui citiri pot aștepta (un server, un punct de montare mort), setați `load_in_background` și
`probe_in_background` pe vedere: citirile merg pe un fir de execuție (thread), iar o ramură apare deschisă și goală
până când sosesc. După ce schimbați nodurile pe la spatele vederii (`node.forget()`, `node.set_children(...)`), apelați
`tree.refresh()`.

## Proprietăți

| Proprietate | Implicit | Ce este |
|---|---|---|
| `root` | `None` | `TreeNode`-ul de sus. Atribuirea altuia îl afișează de sus. |
| `collapsible` | `True` | Dacă ramurile se deschid și se închid (`[+]`, `[-]`); dezactivată, tot arborele este afișat mereu. |
| `type_to_search` | `True` | Dacă tastarea pornește căutarea rapidă; dezactivată, doar Ctrl+S o pornește. |
| `load_in_background` | `False` | Dacă copiii unui nod deschis sunt citiți pe un fir. |
| `probe_in_background` | `False` | Dacă `probe`-ul unui nod nedeschis rulează pe un fir. |
| `framed`, `cursor`, `page_keys`, `error` | | Ca la [ListViewer](list-viewer.md). |

`TreeNode(name, children=None, *, loader=None, probe=None, data=None, expanded=False)` păstrează în `data` orice atașează
programul de el; `names()` este calea de nume de la rădăcină până la el.

## Evenimente și taste

| Tastă | Ce face |
|---|---|
| Up, Down, PgUp, PgDn, Home, End | Mută, ca într-o listă |
| Right | Deschide ramura și trece la primul ei copil |
| Left | Trece la nodul părinte |
| Backspace | Închide ramura părintelui, cu cursorul pe el |
| Space, `+`, `-` | Deschide sau închide ramura de sub cursor |
| `*` | Deschide fiecare ramură deja citită |
| Enter, un dublu clic | Emite `ChosenEvent(node)` (`on_chosen`, sau `on_<id>_chosen` pe părinte) |
| Ctrl+S sau tastarea | Căutarea rapidă: următorul nume care începe astfel; `/` intră în ramura găsită, Esc o încheie |

Un clic pe `[+]`-ul unui rând îl deschide.

## Vedeți și

- [`TreeView` în referința bibliotecii](../../../reference/navml/widgets/dialog/tree_view/tree_view.md#treeview)
- [ListViewer](list-viewer.md), [FileList](file-list.md)
- [Casete de dialog și controale](../09-dialogs-and-controls.md)
