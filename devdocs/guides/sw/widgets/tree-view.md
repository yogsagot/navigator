<!-- source: e94529c5565f -->
# TreeView

Mti wa vifundo vyenye majina, wenye matawi yanayofunguka na kufungika: `TTreeView` ya DOS Navigator. Ni [ListViewer](list-viewer.md) ambayo safu zake ni vifundo vinavyoonyeshwa, kwa hiyo ina fremu, kishale, upau wa kusogeza na gurudumu la orodha; vifundo ni vitu vya kawaida vya `TreeNode`, kamwe si wijeti, na tawi linaweza kusoma watoto wake mara ya kwanza linapofunguliwa.

![Mti wa saraka za mradi, "widgets" ikiwa imefunguliwa na kishale kiko kwenye "dialog"](../../en/widgets/shots/tree-view.svg)

## Katika markup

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

Mti wenyewe hukabidhiwa kutoka Python: `root` katika markup humaanisha mzizi wa hati, kwa hiyo mstari hauwezi kutaja sifa hiyo. Uweke katika nusu iliyoandikwa kwa mkono, baada ya `super().__init__()`, au kutoka kwa yeyote anayefungua kisanduku cha mazungumzo (`dialog.tree.root = TreeNode(...)`). Enter kwenye kifundo hutoa `ChosenEvent`, ambalo hufika kwenye nusu ya Python kama `on_tree_chosen`:

```python
from navml.widgets.dialog.tree_view import ChosenEvent


class FolderDialog:  # the hand-written half of the document above
    async def on_tree_chosen(self, event: ChosenEvent) -> bool:
        self.close("/".join(event.node.names()))
        return True
```

## Katika Python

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

`select(node)` hufungua kila tawi lililo juu ya kifundo na huweka kishale juu yake; `selected_node` ni kifundo kilicho chini ya kishale. Tawi huonyesha `[+]` likiwa limefungwa na `[-]` likiwa wazi.

### Kusoma watoto wanapoombwa

Kifundo kilichopewa `loader` badala ya watoto wake huwasoma mara ya kwanza tawi lake linapofunguliwa; hivyo ndivyo mti wa saraka wenye mzizi `/` unavyoepuka kusoma diski nzima. `probe` hujibu "je, kina watoto wowote?" kwa ajili ya `[+]` bila kuwasoma wote; bila probe, kifundo chenye loader huonyesha `[+]` hadi kifunguliwe na kukutwa kitupu.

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

Kwa mti ambao usomaji wake unaweza kusubiri (seva, mount iliyokufa), weka `load_in_background` na `probe_in_background` kwenye mwonekano: usomaji huenda kwenye uzi, na tawi huonekana wazi na tupu hadi matokeo yafike. Baada ya kubadilisha vifundo bila mwonekano kujua (`node.forget()`, `node.set_children(...)`), ita `tree.refresh()`.

## Sifa

| Sifa | Chaguomsingi | Ni nini |
|---|---|---|
| `root` | `None` | `TreeNode` ya juu kabisa. Kukabidhi nyingine huionyesha kuanzia juu. |
| `collapsible` | `True` | Kama matawi hufunguka na kufungika (`[+]`, `[-]`); ikizimwa, mti mzima huonyeshwa daima. |
| `type_to_search` | `True` | Kama kuandika huanzisha utafutaji wa haraka; ikizimwa, ni Ctrl+S pekee hufanya hivyo. |
| `load_in_background` | `False` | Kama watoto wa kifundo kilichofunguliwa husomwa kwenye uzi. |
| `probe_in_background` | `False` | Kama probe ya kifundo kisichofunguliwa huendeshwa kwenye uzi. |
| `framed`, `cursor`, `page_keys`, `error` | | Kama za [ListViewer](list-viewer.md). |

`TreeNode(name, children=None, *, loader=None, probe=None, data=None, expanded=False)` huhifadhi katika `data` chochote ambacho programu hukining'iniza juu yake; `names()` ni njia ya majina kutoka mzizi hadi kwake.

## Matukio na vitufe

| Kitufe | Hufanya nini |
|---|---|
| Up, Down, PgUp, PgDn, Home, End | Husogea, kama katika orodha |
| Right | Hufungua tawi na kwenda kwa mtoto wake wa kwanza |
| Left | Huenda kwenye kifundo mzazi |
| Backspace | Hufunga tawi la mzazi, kishale kikiwekwa juu yake |
| Space, `+`, `-` | Hufungua au hufunga tawi lililo chini ya kishale |
| `*` | Hufungua kila tawi lililokwisha somwa |
| Enter, kubofya mara mbili | Hutoa `ChosenEvent(node)` (`on_chosen`, au `on_<id>_chosen` kwenye mzazi) |
| Ctrl+S, au kuandika | Utafutaji wa haraka: jina linalofuata linaloanza hivyo; `/` huingia katika tawi lililolingana, Esc huumaliza |

Kubofya `[+]` ya safu huifungua.

## Tazama pia

- [`TreeView` katika marejeo ya maktaba](../../../reference/navml/widgets/dialog/tree_view/tree_view.md#treeview)
- [ListViewer](list-viewer.md), [FileList](file-list.md)
- [Visanduku vya mazungumzo na vidhibiti](../09-dialogs-and-controls.md)
