<!-- source: e94529c5565f -->
# TreeView

Unha árbore de nodos con nome e ramas que se abren e se pechan: o `TTreeView` de DOS Navigator. É un
[ListViewer](list-viewer.md) cuxas filas son os nodos visibles, así que ten o marco, o cursor, a barra de
desprazamento e a roda do rato da lista; os nodos son simples obxectos `TreeNode`, nunca widgets, e unha rama pode
ler os seus fillos a primeira vez que se abre.

![Unha árbore cos directorios dun proxecto, con "widgets" aberto e o cursor en "dialog"](../../en/widgets/shots/tree-view.svg)

## En marcado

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

A árbore en si pásase desde Python: `root` significa a raíz do documento no marcado, así que unha liña non pode nomear
a propiedade. Dea a árbore na metade escrita a man, despois de `super().__init__()`, ou desde quen abra a caixa de
diálogo (`dialog.tree.root = TreeNode(...)`). Enter sobre un nodo emite `ChosenEvent`, que chega á metade de Python
como `on_tree_chosen`:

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

`select(node)` abre todas as ramas por enriba dun nodo e pon o cursor nel; `selected_node` é o nodo baixo o cursor.
Unha rama mostra `[+]` mentres está pechada e `[-]` mentres está aberta.

### Ler os fillos cando se piden

Un nodo ao que se lle dá un `loader` no canto dos seus fillos le estes a primeira vez que se abre a súa rama, que é como
unha árbore de directorios con raíz en `/` evita ler o disco enteiro. Un `probe` responde «ten algún?» para o `[+]`
sen lelos todos; sen el, un nodo con `loader` mostra `[+]` ata que se abre e se atopa baleiro.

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

Para unha árbore cuxas lecturas poden ter que agardar (un servidor, unha montaxe morta), active `load_in_background` e
`probe_in_background` na vista: as lecturas van a un fío, e unha rama móstrase aberta e baleira ata que chegan. Despois
de cambiar os nodos ás costas da vista (`node.forget()`, `node.set_children(...)`), chame a `tree.refresh()`.

## Propiedades

| Propiedade | Por defecto | Que é |
|---|---|---|
| `root` | `None` | O `TreeNode` superior. Asignar outro móstrao desde arriba. |
| `collapsible` | `True` | Se as ramas se abren e se pechan (`[+]`, `[-]`); desactivado, a árbore enteira móstrase sempre. |
| `type_to_search` | `True` | Se escribir inicia a busca rápida; desactivado, só o fai Ctrl+S. |
| `load_in_background` | `False` | Se os fillos dun nodo aberto se len nun fío. |
| `probe_in_background` | `False` | Se o `probe` dun nodo sen abrir se executa nun fío. |
| `framed`, `cursor`, `page_keys`, `error` | | Como os de [ListViewer](list-viewer.md). |

`TreeNode(name, children=None, *, loader=None, probe=None, data=None, expanded=False)` garda en `data` o que o
programa lle colgue; `names()` é o camiño de nomes desde a raíz ata el.

## Eventos e teclas

| Tecla | Que fai |
|---|---|
| Up, Down, PgUp, PgDn, Home, End | Moverse, como nunha lista |
| Right | Abrir a rama e ir ao seu primeiro fillo |
| Left | Ir ao nodo pai |
| Backspace | Pechar a rama do pai, co cursor sobre ela |
| Space, `+`, `-` | Abrir ou pechar a rama baixo o cursor |
| `*` | Abrir todas as ramas xa lidas |
| Enter, un dobre clic | Emitir `ChosenEvent(node)` (`on_chosen`, ou `on_<id>_chosen` no pai) |
| Ctrl+S, ou escribir | A busca rápida: o seguinte nome que empeza así; `/` entra na rama atopada, Esc remátaa |

Un clic no `[+]` dunha fila ábrea.

## Vexa tamén

- [`TreeView` na referencia da biblioteca](../../../reference/navml/widgets/dialog/tree_view/tree_view.md#treeview)
- [ListViewer](list-viewer.md), [FileList](file-list.md)
- [Caixas de diálogo e controis](../09-dialogs-and-controls.md)
