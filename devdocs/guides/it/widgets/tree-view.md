<!-- source: e94529c5565f -->
# TreeView

Un albero di nodi con nome, con rami che si aprono e si chiudono: il `TTreeView` di DOS Navigator. È una
[ListViewer](list-viewer.md) le cui righe sono i nodi visibili, quindi ha la cornice, il cursore, la barra di
scorrimento e la rotellina dell'elenco; i nodi sono semplici oggetti `TreeNode`, mai widget, e un ramo può leggere i
suoi figli la prima volta che viene aperto.

![Un albero delle directory di un progetto, con "widgets" aperta e il cursore su "dialog"](../../en/widgets/shots/tree-view.svg)

## Nel markup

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

L'albero vero e proprio viene passato da Python: nel markup `root` indica la radice del documento, quindi una riga non
può nominare la proprietà. Dallo nella metà scritta a mano, dopo `super().__init__()`, oppure da chi apre la finestra
di dialogo (`dialog.tree.root = TreeNode(...)`). Enter su un nodo emette `ChosenEvent`, che arriva alla metà Python
come `on_tree_chosen`:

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

`select(node)` apre ogni ramo sopra un nodo e ci mette il cursore; `selected_node` è il nodo sotto il cursore. Un
ramo mostra `[+]` quando è chiuso e `[-]` quando è aperto.

### Leggere i figli quando servono

Un nodo a cui si dà un `loader` invece dei suoi figli li legge la prima volta che il suo ramo viene aperto: è così che
un albero delle directory con radice in `/` evita di leggere l'intero disco. Un `probe` risponde a "ne ha?" per il
`[+]` senza leggerli tutti; senza, un nodo con un loader mostra `[+]` finché non viene aperto e trovato vuoto.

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

Per un albero le cui letture possono attendere (un server, un mount bloccato), imposta `load_in_background` e
`probe_in_background` sulla vista: le letture vanno a un thread, e un ramo si mostra aperto e vuoto finché non
arrivano. Dopo aver cambiato i nodi alle spalle della vista (`node.forget()`, `node.set_children(...)`), chiama
`tree.refresh()`.

## Proprietà

| Proprietà | Predefinito | Che cos'è |
|---|---|---|
| `root` | `None` | Il `TreeNode` in cima. Assegnarne un altro lo mostra dall'inizio. |
| `collapsible` | `True` | Se i rami si aprono e si chiudono (`[+]`, `[-]`); disattivato, l'intero albero è sempre mostrato. |
| `type_to_search` | `True` | Se digitare avvia la ricerca rapida; disattivato, lo fa solo Ctrl+S. |
| `load_in_background` | `False` | Se i figli di un nodo aperto vengono letti in un thread. |
| `probe_in_background` | `False` | Se il probe di un nodo non aperto viene eseguito in un thread. |
| `framed`, `cursor`, `page_keys`, `error` | | Come quelle di [ListViewer](list-viewer.md). |

`TreeNode(name, children=None, *, loader=None, probe=None, data=None, expanded=False)` conserva in `data` ciò che il
programma gli appende; `names()` è il percorso dei nomi dalla radice fino a esso.

## Eventi e tasti

| Tasto | Cosa fa |
|---|---|
| Up, Down, PgUp, PgDn, Home, End | Si sposta, come in un elenco |
| Right | Apre il ramo e va al suo primo figlio |
| Left | Va al nodo genitore |
| Backspace | Chiude il ramo del genitore, con il cursore su di esso |
| Space, `+`, `-` | Apre o chiude il ramo sotto il cursore |
| `*` | Apre ogni ramo già letto |
| Enter, un doppio clic | Emette `ChosenEvent(node)` (`on_chosen`, oppure `on_<id>_chosen` sul genitore) |
| Ctrl+S, o digitando | La ricerca rapida: il nome successivo che comincia così; `/` entra nel ramo trovato, Esc la termina |

Un clic sul `[+]` di una riga lo apre.

## Vedi anche

- [`TreeView` nel riferimento della libreria](../../../reference/navml/widgets/dialog/tree_view/tree_view.md#treeview)
- [ListViewer](list-viewer.md), [FileList](file-list.md)
- [Finestre di dialogo e controlli](../09-dialogs-and-controls.md)
