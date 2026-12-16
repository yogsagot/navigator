<!-- source: e94529c5565f -->
# TreeView

Nūsauktu mezglu kūks ar zorim, kuri atsataisa i aizsataisa: DOS Navigator `TTreeView`. Tys ir [ListViewer](list-viewer.md), kura rindys ir radzamī mezgli, tuo ka jam ir saroksta ruomis, kursors, ritjūsla i pelis ritenis; mezgli ir vīnkuorši `TreeNode` objekti, nikod na lūgreiki, i zors var nūlaseit sovus bārnus tod, kod jū attaisa pyrmū reizi.

![Projekta direktoreju kūks ar attaiseitu „widgets” i kursoru iz „dialog”](../../en/widgets/shots/tree-view.svg)

## Īzeimēšonā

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

Pošu kūku padūd nu Python: `root` īzeimēšonā nūzeimoj dokumenta sakni, tuo ka rinda itū eipašeibu nūsaukt navar. Dūdit jū ar rūku raksteitajā pusē piec `super().__init__()`, voi nu tuo, kas dialogu attaisa (`dialog.tree.root = TreeNode(...)`). Enter iz mezgla izsyuta `ChosenEvent`, kas nūīt da Python pusis kai `on_tree_chosen`:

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

`select(node)` attaisa vysus zorus viersā mezglam i nūlik iz juo kursoru; `selected_node` ir mezgls zam kursora. Zors ruoda `[+]`, cikom aiztaiseits, i `[-]`, cikom attaiseits.

### Bārnu nūlaseišona, kod prosa

Mezgls, kuram sovu bārnu vītā dūts `loader`, nūlasa jūs tod, kod juo zoru attaisa pyrmū reizi; tai direktoreju kūks ar sakni `/` izvairuos nu vysa diska nūlaseišonys. `probe` atbiļd iz „voi jam kaids ir?” deļ `[+]`, naleišūt vysus; bez juo mezgls ar `loader` ruoda `[+]`, cikom jū attaisa i atrūn tukšu.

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

Kūkam, kura nūlaseišona var gaideit (servers, nūmiris montiejums), īstotit skotā `load_in_background` i `probe_in_background`: nūlaseišona īt pavadīnī, i zors ruodās attaiseits i tukšs, cikom jei atguoja. Piec mezglu maiņys skotam aiz mugurys (`node.forget()`, `node.set_children(...)`) izsaucit `tree.refresh()`.

## Eipašeibys

| Eipašeiba | Nūklusiejums | Kas tys ir |
|---|---|---|
| `root` | `None` | Viersejais `TreeNode`. Pīškirūt cytu, jis teik paruodeits nu viersa. |
| `collapsible` | `True` | Voi zori atsataisa i aizsataisa (`[+]`, `[-]`); izslāgts, vyss kūks vysod ir paruodeits. |
| `type_to_search` | `True` | Voi raksteišona suoc uotru meklēšonu; izslāgts, tū dora viņ Ctrl+S. |
| `load_in_background` | `False` | Voi attaiseita mezgla bārnus nūlasa pavadīnī. |
| `probe_in_background` | `False` | Voi naattaiseita mezgla `probe` dorbojās pavadīnī. |
| `framed`, `cursor`, `page_keys`, `error` | | Kai [ListViewer](list-viewer.md). |

`TreeNode(name, children=None, *, loader=None, probe=None, data=None, expanded=False)` `data` globuoj vysu, kū programa pi juo pīkar; `names()` ir vuordu ceļš nu saknis da juo.

## Nūtykumi i tausteni

| Tausteņs | Kū dora |
|---|---|
| Up, Down, PgUp, PgDn, Home, End | Puorvītoj, kai sarokstā |
| Right | Attaisa zoru i īt iz juo pyrmū bārnu |
| Left | Īt iz vacuoka mezglu |
| Backspace | Aiztaisa vacuoka zoru, kursors iz juo |
| Space, `+`, `-` | Attaisa voi aiztaisa zoru zam kursora |
| `*` | Attaisa vysus jau nūlaseitūs zorus |
| Enter, dubultklikšķs | Izsyuta `ChosenEvent(node)` (`on_chosen` voi `on_<id>_chosen` vacuokā) |
| Ctrl+S voi raksteišona | Uotra meklēšona: nuokamais vuords, kurs tai suokās; `/` īt īškā atrostajā zorā, Esc jū beidz |

Klikšķs iz rindys `[+]` jū attaisa.

## Verīs ari

- [`TreeView` bibliotekys rūkysgruomotā](../../../reference/navml/widgets/dialog/tree_view/tree_view.md#treeview)
- [ListViewer](list-viewer.md), [FileList](file-list.md)
- [Dialogi i vadeiklys](../09-dialogs-and-controls.md)
