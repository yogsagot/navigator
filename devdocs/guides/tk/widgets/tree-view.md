<!-- source: e94529c5565f -->
# TreeView

Açylyp-ýapylýan şahalary bolan atly düwünlerden ybarat agaç: DOS Navigator-yň `TTreeView`-i. Ol setirleri görkezilýän düwünler bolan [ListViewer](list-viewer.md)-dyr, şonuň üçin onda sanawyň çarçuwasy, kursory, aýlaýyş zolagy we syçanyň tigirjigi bar; düwünler hiç haçan widjet däl, ýönekeý `TreeNode` obýektleri, şaha bolsa öz çagalaryny ilkinji gezek açylanda okap biler.

![Taslamanyň kataloglarynyň agajy, "widgets" açyk we kursor "dialog"-yň üstünde](../../en/widgets/shots/tree-view.svg)

## Belgilemede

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

Agajyň özi Python-dan berilýär: belgilemede `root` resminamanyň köki diýmekdir, şonuň üçin setir bu häsiýeti atlandyryp bilmeýär. Ony el bilen ýazylan ýarymda, `super().__init__()`-den soň ýa-da dialog penjiresini açýan ýerden beriň (`dialog.tree.root = TreeNode(...)`). Düwündäki Enter `ChosenEvent`-i iberýär, ol Python ýarymyna `on_tree_chosen` bolup ýetýär:

```python
from navml.widgets.dialog.tree_view import ChosenEvent


class FolderDialog:  # the hand-written half of the document above
    async def on_tree_chosen(self, event: ChosenEvent) -> bool:
        self.close("/".join(event.node.names()))
        return True
```

## Python-da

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

`select(node)` düwüniň ýokarsyndaky ähli şahalary açýar we kursory onuň üstüne goýýar; `selected_node` kursoryň aşagyndaky düwündir. Şaha ýapyk wagty `[+]`, açyk wagty `[-]` görkezýär.

### Soralanda çagalary okamak

Çagalarynyň ýerine `loader` berlen düwün olary şahasy ilkinji gezek açylanda okaýar, `/`-da köki bolan katalog agajy bütin diski okamakdan şeýdip gaça durýar. `probe` olaryň hemmesini okaman, `[+]` üçin «olar barmy?» diýen soraga jogap berýär; ol bolmasa, `loader`-li düwün açylýança we boş bolup çykýança `[+]` görkezýär.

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

Okalyşy garaşyp biljek agaç üçin (serwer, jogap bermeýän mount) görnüşde `load_in_background` we `probe_in_background` goýuň: okamalar akyma gidýär, şaha bolsa olar gelýänçä açyk we boş görünýär. Düwünleri görnüşiň habary bolmazdan üýtgedeniňizden soň (`node.forget()`, `node.set_children(...)`) `tree.refresh()`-i çagyryň.

## Häsiýetler

| Häsiýet | Adaty baha | Näme |
|---|---|---|
| `root` | `None` | Iň ýokarky `TreeNode`. Başgasyny bermek ony ýokardan görkezýär. |
| `collapsible` | `True` | Şahalar açylyp-ýapylýarmy (`[+]`, `[-]`); öçük bolsa, bütin agaç hemişe görkezilýär. |
| `type_to_search` | `True` | Ýazmak çalt gözlegi başlaýarmy; öçük bolsa, diňe Ctrl+S başlaýar. |
| `load_in_background` | `False` | Açylan düwüniň çagalary akymda okalýarmy. |
| `probe_in_background` | `False` | Açylmadyk düwüniň `probe`-sy akymda işleýärmi. |
| `framed`, `cursor`, `page_keys`, `error` | | [ListViewer](list-viewer.md)-iňki ýaly. |

`TreeNode(name, children=None, *, loader=None, probe=None, data=None, expanded=False)` programmanyň oňa asýan zadyny `data`-da saklaýar; `names()` kökden oňa çenli atlaryň ýoludyr.

## Wakalar we düwmeler

| Düwme | Näme edýär |
|---|---|
| Up, Down, PgUp, PgDn, Home, End | Sanawdaky ýaly süýşýär |
| Right | Şahany açýar we onuň birinji çagasyna geçýär |
| Left | Ata düwüne geçýär |
| Backspace | Atanyň şahasyny ýapýar, kursor onuň üstüne |
| Space, `+`, `-` | Kursoryň aşagyndaky şahany açýar ýa-da ýapýar |
| `*` | Eýýäm okalan ähli şahalary açýar |
| Enter, iki gezek basmak | `ChosenEvent(node)` iberýär (`on_chosen` ýa-da ata widjetde `on_<id>_chosen`) |
| Ctrl+S ýa-da ýazmak | Çalt gözleg: şeýle başlaýan indiki at; `/` gabat gelen şahanyň içine girýär, Esc ony tamamlaýar |

Setiriň `[+]`-yna basmak ony açýar.

## Şeýle hem serediň

- [`TreeView` kitaphana salgylanmasynda](../../../reference/navml/widgets/dialog/tree_view/tree_view.md#treeview)
- [ListViewer](list-viewer.md), [FileList](file-list.md)
- [Dialog penjireleri we dolandyryş elementleri](../09-dialogs-and-controls.md)
