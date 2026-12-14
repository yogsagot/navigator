<!-- source: e94529c5565f -->
# TreeView

Un arbre de nœuds nommés dont les branches s'ouvrent et se ferment : le `TTreeView` de DOS Navigator. C'est une [ListViewer](list-viewer.md) dont les lignes sont les nœuds affichés ; il a donc le cadre, le curseur, la barre de défilement et la molette de la liste. Les nœuds sont de simples objets `TreeNode`, jamais des widgets, et une branche peut lire ses enfants la première fois qu'elle est ouverte.

![Un arbre des répertoires d'un projet, avec « widgets » ouvert et le curseur sur « dialog »](../../en/widgets/shots/tree-view.svg)

## En balisage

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

L'arbre lui-même est fourni depuis Python : `root` désigne la racine du document dans le balisage, si bien qu'une ligne ne peut pas nommer la propriété. Donnez-le dans la moitié écrite à la main, après `super().__init__()`, ou depuis celui qui ouvre la boîte de dialogue (`dialog.tree.root = TreeNode(...)`). Enter sur un nœud émet `ChosenEvent`, qui parvient à la moitié Python sous la forme `on_tree_chosen` :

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

`select(node)` ouvre chaque branche au-dessus d'un nœud et met le curseur dessus ; `selected_node` est le nœud sous le curseur. Une branche affiche `[+]` tant qu'elle est fermée et `[-]` quand elle est ouverte.

### Lire les enfants à la demande

Un nœud doté d'un `loader` au lieu de ses enfants les lit la première fois que sa branche est ouverte ; c'est ainsi qu'un arbre de répertoires enraciné en `/` évite de lire tout le disque. Un `probe` répond à « en a-t-il ? » pour le `[+]` sans tous les lire ; sans lui, un nœud doté d'un loader affiche `[+]` jusqu'à ce qu'il soit ouvert et trouvé vide.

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

Pour un arbre dont les lectures peuvent attendre (un serveur, un point de montage mort), activez `load_in_background` et `probe_in_background` sur la vue : les lectures partent dans un thread, et une branche s'affiche ouverte et vide jusqu'à ce qu'elles arrivent. Après avoir modifié les nœuds dans le dos de la vue (`node.forget()`, `node.set_children(...)`), appelez `tree.refresh()`.

## Propriétés

| Propriété | Valeur par défaut | Ce que c'est |
|---|---|---|
| `root` | `None` | Le `TreeNode` du haut. En affecter un autre l'affiche depuis le haut. |
| `collapsible` | `True` | Si les branches s'ouvrent et se ferment (`[+]`, `[-]`) ; désactivé, l'arbre entier est toujours affiché. |
| `type_to_search` | `True` | Si la frappe lance la recherche rapide ; désactivé, seul Ctrl+S le fait. |
| `load_in_background` | `False` | Si les enfants d'un nœud ouvert sont lus dans un thread. |
| `probe_in_background` | `False` | Si le probe d'un nœud non ouvert s'exécute dans un thread. |
| `framed`, `cursor`, `page_keys`, `error` | | Comme ceux de [ListViewer](list-viewer.md). |

`TreeNode(name, children=None, *, loader=None, probe=None, data=None, expanded=False)` garde dans `data` tout ce que le programme y accroche ; `names()` est le chemin des noms depuis la racine jusqu'à lui.

## Événements et touches

| Touche | Ce qu'elle fait |
|---|---|
| Up, Down, PgUp, PgDn, Home, End | Se déplacer, comme dans une liste |
| Right | Ouvrir la branche et aller à son premier enfant |
| Left | Aller au nœud parent |
| Backspace | Fermer la branche du parent, le curseur se plaçant dessus |
| Space, `+`, `-` | Ouvrir ou fermer la branche sous le curseur |
| `*` | Ouvrir toutes les branches déjà lues |
| Enter, un double-clic | Émettre `ChosenEvent(node)` (`on_chosen`, ou `on_<id>_chosen` sur le parent) |
| Ctrl+S, ou la frappe | La recherche rapide : le prochain nom qui commence ainsi ; `/` entre dans la branche trouvée, Esc la termine |

Un clic sur le `[+]` d'une ligne l'ouvre.

## Voir aussi

- [`TreeView` dans la référence de la bibliothèque](../../../reference/navml/widgets/dialog/tree_view/tree_view.md#treeview)
- [ListViewer](list-viewer.md), [FileList](file-list.md)
- [Boîtes de dialogue et contrôles](../09-dialogs-and-controls.md)
