<!-- source: e94529c5565f -->
# TreeView

Drevo poimenovanih vozlišč z vejami, ki se odpirajo in zapirajo: `TTreeView` iz DOS Navigatorja. Je
[ListViewer](list-viewer.md), katerega vrstice so prikazana vozlišča, zato ima okvir, kazalec, drsni trak in kolesce
miške seznama; vozlišča so navadni objekti `TreeNode`, nikoli gradniki, veja pa lahko svoje otroke prebere, ko se
prvič odpre.

![Drevo imenikov projekta, z odprtim „widgets“ in kazalcem na „dialog“](../../en/widgets/shots/tree-view.svg)

## V oznakah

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

Samo drevo se poda iz Pythona: `root` v oznakah pomeni koren dokumenta, zato vrstica lastnosti ne more imenovati.
Podajte ga v ročno napisani polovici, za `super().__init__()`, ali tisti, ki odpre pogovorno okno
(`dialog.tree.root = TreeNode(...)`). Enter na vozlišču odda `ChosenEvent`, ki pride do polovice v Pythonu kot
`on_tree_chosen`:

```python
from navml.widgets.dialog.tree_view import ChosenEvent


class FolderDialog:  # the hand-written half of the document above
    async def on_tree_chosen(self, event: ChosenEvent) -> bool:
        self.close("/".join(event.node.names()))
        return True
```

## V Pythonu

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

`select(node)` odpre vse veje nad vozliščem in nanj postavi kazalec; `selected_node` je vozlišče pod kazalcem. Veja
kaže `[+]`, dokler je zaprta, in `[-]`, dokler je odprta.

### Branje otrok, ko so zahtevani

Vozlišče, ki namesto otrok dobi `loader`, jih prebere, ko se njegova veja prvič odpre; tako se drevo imenikov s
korenom v `/` izogne branju celega diska. `probe` za `[+]` odgovori na vprašanje „ali jih sploh ima?“, ne da bi jih
prebral vse; brez njega vozlišče z nalagalnikom kaže `[+]`, dokler se ne odpre in izkaže za prazno.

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

Pri drevesu, katerega branje lahko čaka (strežnik, mrtva priklopna točka), na pogledu nastavite `load_in_background` in
`probe_in_background`: branje gre v nit, veja pa je prikazana odprta in prazna, dokler ne pride rezultat. Ko
spremenite vozlišča mimo pogleda (`node.forget()`, `node.set_children(...)`), pokličite `tree.refresh()`.

## Lastnosti

| Lastnost | Privzeto | Kaj je |
|---|---|---|
| `root` | `None` | Zgornje vozlišče `TreeNode`. Dodelitev drugega ga prikaže od vrha. |
| `collapsible` | `True` | Ali se veje odpirajo in zapirajo (`[+]`, `[-]`); izklopljeno je vedno prikazano vse drevo. |
| `type_to_search` | `True` | Ali tipkanje začne hitro iskanje; izklopljeno ga začne le Ctrl+S. |
| `load_in_background` | `False` | Ali se otroci odprtega vozlišča berejo v niti. |
| `probe_in_background` | `False` | Ali preizkus neodprtega vozlišča teče v niti. |
| `framed`, `cursor`, `page_keys`, `error` | | Kot pri [ListViewer](list-viewer.md). |

`TreeNode(name, children=None, *, loader=None, probe=None, data=None, expanded=False)` v `data` hrani karkoli program
obesi nanj; `names()` je pot imen od korena do njega.

## Dogodki in tipke

| Tipka | Kaj naredi |
|---|---|
| Up, Down, PgUp, PgDn, Home, End | Premik, kot v seznamu |
| Right | Odpre vejo in gre na njenega prvega otroka |
| Left | Gre na starševsko vozlišče |
| Backspace | Zapre vejo starša, kazalec gre nanj |
| Space, `+`, `-` | Odpre ali zapre vejo pod kazalcem |
| `*` | Odpre vse že prebrane veje |
| Enter, dvoklik | Odda `ChosenEvent(node)` (`on_chosen` ali `on_<id>_chosen` na staršu) |
| Ctrl+S ali tipkanje | Hitro iskanje: naslednje ime, ki se tako začne; `/` gre v najdeno vejo, Esc ga konča |

Klik na `[+]` vrstice jo odpre.

## Glejte tudi

- [`TreeView` v referenčnem priročniku knjižnice](../../../reference/navml/widgets/dialog/tree_view/tree_view.md#treeview)
- [ListViewer](list-viewer.md), [FileList](file-list.md)
- [Pogovorna okna in kontrolniki](../09-dialogs-and-controls.md)
