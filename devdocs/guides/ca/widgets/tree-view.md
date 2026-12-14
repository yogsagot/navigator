<!-- source: e94529c5565f -->
# TreeView

Un arbre de nodes amb nom i branques que s'obren i es tanquen: el `TTreeView` de DOS Navigator. És un
[ListViewer](list-viewer.md) les files del qual són els nodes visibles, de manera que té el marc, el cursor, la barra
de desplaçament i la roda del ratolí de la llista; els nodes són objectes `TreeNode` simples, mai ginys, i una branca
pot llegir els seus fills la primera vegada que s'obre.

![Un arbre dels directoris d'un projecte, amb «widgets» obert i el cursor sobre «dialog»](../../en/widgets/shots/tree-view.svg)

## En marcatge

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

L'arbre mateix es passa des de Python: `root` vol dir l'arrel del document en el marcatge, de manera que una línia no
pot anomenar la propietat. Doneu-lo a la meitat escrita a mà, després de `super().__init__()`, o des de qui obri el
quadre de diàleg (`dialog.tree.root = TreeNode(...)`). Enter sobre un node emet `ChosenEvent`, que arriba a la meitat
de Python com a `on_tree_chosen`:

```python
from navml.widgets.dialog.tree_view import ChosenEvent


class FolderDialog:  # the hand-written half of the document above
    async def on_tree_chosen(self, event: ChosenEvent) -> bool:
        self.close("/".join(event.node.names()))
        return True
```

## En Python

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

`select(node)` obre totes les branques per sobre d'un node i hi posa el cursor; `selected_node` és el node que hi ha
sota el cursor. Una branca mostra `[+]` mentre és tancada i `[-]` mentre és oberta.

### Llegir els fills quan es demanen

Un node que rep un `loader` en lloc dels seus fills els llegeix la primera vegada que s'obre la seva branca, que és com
un arbre de directoris amb arrel a `/` evita llegir tot el disc. Un `probe` respon «en té cap?» per al `[+]` sense
llegir-los tots; sense ell, un node amb carregador mostra `[+]` fins que s'obre i es troba buit.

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

Per a un arbre les lectures del qual poden haver d'esperar (un servidor, un muntatge mort), activeu
`load_in_background` i `probe_in_background` a la vista: les lectures van a un fil, i una branca es mostra oberta i
buida fins que arriben. Després de canviar els nodes d'amagat de la vista (`node.forget()`, `node.set_children(...)`),
crideu `tree.refresh()`.

## Propietats

| Propietat | Per defecte | Què és |
|---|---|---|
| `root` | `None` | El `TreeNode` de dalt de tot. Assignar-ne un altre el mostra des de dalt. |
| `collapsible` | `True` | Si les branques s'obren i es tanquen (`[+]`, `[-]`); desactivat, sempre es mostra tot l'arbre. |
| `type_to_search` | `True` | Si escriure inicia la cerca ràpida; desactivat, només ho fa Ctrl+S. |
| `load_in_background` | `False` | Si els fills d'un node obert es llegeixen en un fil. |
| `probe_in_background` | `False` | Si la comprovació d'un node no obert s'executa en un fil. |
| `framed`, `cursor`, `page_keys`, `error` | | Com les del [ListViewer](list-viewer.md). |

`TreeNode(name, children=None, *, loader=None, probe=None, data=None, expanded=False)` guarda a `data` el que el
programa hi vulgui penjar; `names()` és el camí de noms des de l'arrel fins al node.

## Esdeveniments i tecles

| Tecla | Què fa |
|---|---|
| Up, Down, PgUp, PgDn, Home, End | Es mou, com en una llista |
| Right | Obre la branca i va al seu primer fill |
| Left | Va al node pare |
| Backspace | Tanca la branca del pare, amb el cursor a sobre |
| Space, `+`, `-` | Obre o tanca la branca que hi ha sota el cursor |
| `*` | Obre totes les branques ja llegides |
| Enter, un doble clic | Emet `ChosenEvent(node)` (`on_chosen`, o `on_<id>_chosen` al pare) |
| Ctrl+S, o escriure | La cerca ràpida: el nom següent que comença així; `/` entra a la branca trobada, Esc l'acaba |

Un clic sobre el `[+]` d'una fila l'obre.

## Vegeu també

- [`TreeView` a la referència de la biblioteca](../../../reference/navml/widgets/dialog/tree_view/tree_view.md#treeview)
- [ListViewer](list-viewer.md), [FileList](file-list.md)
- [Quadres de diàleg i controls](../09-dialogs-and-controls.md)
