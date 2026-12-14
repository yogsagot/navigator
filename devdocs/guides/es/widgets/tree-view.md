<!-- source: e94529c5565f -->
# TreeView

Un árbol de nodos con nombre y ramas que se abren y se cierran: el `TTreeView` de DOS Navigator. Es un
[ListViewer](list-viewer.md) cuyas filas son los nodos visibles, así que tiene el marco, el cursor, la barra de
desplazamiento y la rueda de la lista; los nodos son simples objetos `TreeNode`, nunca widgets, y una rama puede leer
sus hijos la primera vez que se abre.

![Un árbol de los directorios de un proyecto, con "widgets" abierto y el cursor en "dialog"](../../en/widgets/shots/tree-view.svg)

## En el marcado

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

El árbol en sí se entrega desde Python: `root` significa la raíz del documento en el marcado, así que una línea no
puede nombrar la propiedad. Délo en la mitad escrita a mano, después de `super().__init__()`, o desde quien abre el
cuadro de diálogo (`dialog.tree.root = TreeNode(...)`). Enter sobre un nodo emite `ChosenEvent`, que llega a la mitad
en Python como `on_tree_chosen`:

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

`select(node)` abre todas las ramas por encima de un nodo y pone el cursor en él; `selected_node` es el nodo bajo el
cursor. Una rama muestra `[+]` mientras está cerrada y `[-]` mientras está abierta.

### Leer los hijos cuando se piden

Un nodo al que se da un `loader` en lugar de sus hijos los lee la primera vez que se abre su rama, que es como un
árbol de directorios con raíz en `/` evita leer todo el disco. Un `probe` responde «¿tiene alguno?» para el `[+]` sin
leerlos todos; sin él, un nodo con cargador muestra `[+]` hasta que se abre y resulta vacío.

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

Para un árbol cuyas lecturas pueden quedar esperando (un servidor, un punto de montaje muerto), active
`load_in_background` y `probe_in_background` en la vista: las lecturas pasan a un hilo, y una rama se muestra abierta
y vacía hasta que llegan. Después de cambiar los nodos a espaldas de la vista (`node.forget()`,
`node.set_children(...)`), llame a `tree.refresh()`.

## Propiedades

| Propiedad | Predeterminado | Qué es |
|---|---|---|
| `root` | `None` | El `TreeNode` superior. Asignar otro lo muestra desde arriba. |
| `collapsible` | `True` | Si las ramas se abren y se cierran (`[+]`, `[-]`); desactivado, siempre se muestra el árbol entero. |
| `type_to_search` | `True` | Si escribir inicia la búsqueda rápida; desactivado, solo lo hace Ctrl+S. |
| `load_in_background` | `False` | Si los hijos de un nodo abierto se leen en un hilo. |
| `probe_in_background` | `False` | Si la sonda de un nodo sin abrir se ejecuta en un hilo. |
| `framed`, `cursor`, `page_keys`, `error` | | Como los de [ListViewer](list-viewer.md). |

`TreeNode(name, children=None, *, loader=None, probe=None, data=None, expanded=False)` guarda en `data` lo que el
programa le cuelgue; `names()` es el camino de nombres desde la raíz hasta él.

## Eventos y teclas

| Tecla | Qué hace |
|---|---|
| Up, Down, PgUp, PgDn, Home, End | Se mueven, como en una lista |
| Right | Abre la rama y va a su primer hijo |
| Left | Va al nodo padre |
| Backspace | Cierra la rama del padre, con el cursor sobre él |
| Space, `+`, `-` | Abren o cierran la rama bajo el cursor |
| `*` | Abre todas las ramas ya leídas |
| Enter, un doble clic | Emiten `ChosenEvent(node)` (`on_chosen`, u `on_<id>_chosen` en el padre) |
| Ctrl+S, o escribir | La búsqueda rápida: el siguiente nombre que empieza así; `/` entra en la rama encontrada, Esc la termina |

Un clic sobre el `[+]` de una fila la abre.

## Véase también

- [`TreeView` en la referencia de la biblioteca](../../../reference/navml/widgets/dialog/tree_view/tree_view.md#treeview)
- [ListViewer](list-viewer.md), [FileList](file-list.md)
- [Cuadros de diálogo y controles](../09-dialogs-and-controls.md)
