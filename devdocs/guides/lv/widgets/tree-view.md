<!-- source: e94529c5565f -->
# TreeView

Nosauktu mezglu koks ar zariem, kas atveras un aizveras: DOS Navigator `TTreeView`. Tas ir [ListViewer](list-viewer.md), kura rindas ir redzamie mezgli, tāpēc tam ir saraksta rāmis, kursors, ritjosla un ritenītis; mezgli ir vienkārši `TreeNode` objekti, nekad ne logrīki, un zars var nolasīt savus bērnus pirmajā reizē, kad tas tiek atvērts.

![Projekta direktoriju koks ar atvērtu "widgets" un kursoru uz "dialog"](../../en/widgets/shots/tree-view.svg)

## Iezīmēšanā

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

Pašu koku nodod no Python: iezīmēšanā `root` nozīmē dokumenta sakni, tāpēc rinda nevar nosaukt šo īpašību. Dodiet to ar roku rakstītajā pusē pēc `super().__init__()` vai no tā, kas atver dialogu (`dialog.tree.root = TreeNode(...)`). Enter uz mezgla izsūta `ChosenEvent`, kas Python pusi sasniedz kā `on_tree_chosen`:

```python
from navml.widgets.dialog.tree_view import ChosenEvent


class FolderDialog:  # the hand-written half of the document above
    async def on_tree_chosen(self, event: ChosenEvent) -> bool:
        self.close("/".join(event.node.names()))
        return True
```

## Python kodā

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

`select(node)` atver katru zaru virs mezgla un novieto uz tā kursoru; `selected_node` ir mezgls zem kursora. Zars rāda `[+]`, kamēr ir aizvērts, un `[-]`, kamēr ir atvērts.

### Bērnu nolasīšana pēc pieprasījuma

Mezgls, kam bērnu vietā dots `loader`, nolasa tos pirmajā reizē, kad tā zars tiek atvērts; tā direktoriju koks ar sakni `/` izvairās no visa diska nolasīšanas. `probe` atbild uz jautājumu "vai tam vispār ir bērni?" priekš `[+]`, tos visus nenolasot; bez tā mezgls ar `loader` rāda `[+]`, līdz tiek atvērts un atrasts tukšs.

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

Kokam, kura nolasīšana var aizkavēties (serveris, nedzīvs montējums), skatam iestatiet `load_in_background` un `probe_in_background`: nolasīšana notiek pavedienā, un zars izskatās atvērts un tukšs, līdz rezultāti pienāk. Pēc mezglu maiņas skatam aiz muguras (`node.forget()`, `node.set_children(...)`) izsauciet `tree.refresh()`.

## Īpašības

| Īpašība | Noklusējums | Kas tā ir |
|---|---|---|
| `root` | `None` | Augšējais `TreeNode`. Piešķirot citu, tas tiek rādīts no augšas. |
| `collapsible` | `True` | Vai zari atveras un aizveras (`[+]`, `[-]`); izslēgts, viss koks vienmēr ir redzams. |
| `type_to_search` | `True` | Vai rakstīšana sāk ātro meklēšanu; izslēgts, to sāk tikai Ctrl+S. |
| `load_in_background` | `False` | Vai atvērta mezgla bērni tiek nolasīti pavedienā. |
| `probe_in_background` | `False` | Vai neatvērta mezgla `probe` darbojas pavedienā. |
| `framed`, `cursor`, `page_keys`, `error` | | Kā [ListViewer](list-viewer.md). |

`TreeNode(name, children=None, *, loader=None, probe=None, data=None, expanded=False)` glabā `data` visu, ko programma tam piekar; `names()` ir nosaukumu ceļš no saknes līdz tam.

## Notikumi un taustiņi

| Taustiņš | Ko tas dara |
|---|---|
| Up, Down, PgUp, PgDn, Home, End | Pārvietojas, kā sarakstā |
| Right | Atver zaru un pāriet uz tā pirmo bērnu |
| Left | Pāriet uz vecākmezglu |
| Backspace | Aizver vecākmezgla zaru, kursors uz tā |
| Space, `+`, `-` | Atver vai aizver zaru zem kursora |
| `*` | Atver katru jau nolasīto zaru |
| Enter, dubultklikšķis | Izsūta `ChosenEvent(node)` (`on_chosen` vai `on_<id>_chosen` vecākajā logrīkā) |
| Ctrl+S vai rakstīšana | Ātrā meklēšana: nākamais nosaukums, kas tā sākas; `/` ieiet atrastajā zarā, Esc to beidz |

Klikšķis uz rindas `[+]` to atver.

## Skatīt arī

- [`TreeView` bibliotēkas rokasgrāmatā](../../../reference/navml/widgets/dialog/tree_view/tree_view.md#treeview)
- [ListViewer](list-viewer.md), [FileList](file-list.md)
- [Dialogi un vadīklas](../09-dialogs-and-controls.md)
