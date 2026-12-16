<!-- source: e94529c5565f -->
# TreeView

Dareke girêkên bi nav ku şaxên wê vedibin û tên girtin: `TTreeView`-a DOS Navigator. Ew
[ListViewer](list-viewer.md)-ek e ku rêzên wê girêkên xuya ne, ji ber vê yekê çarçove, nîşanker, barika gerandinê û
teker ên lîsteyê hene; girêk objeyên `TreeNode` ên sade ne, qet ne widget, û şaxek dikare zarokên xwe cara yekem ku
vedibe bixwîne.

![Dareke peldankên projeyekê, "widgets" vekirî û nîşanker li ser "dialog"](../../en/widgets/shots/tree-view.svg)

## Di nîşankirinê de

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

Dar bi xwe ji Python-ê tê dayîn: di nîşankirinê de `root` tê wateya root-a belgeyê, ji ber vê yekê rêzek nikare navê
taybetmendiyê bide. Wê di nîvê bi destan nivîsandî de, piştî `super().__init__()`, an ji kesê ku diyalogê vedike
(`dialog.tree.root = TreeNode(...)`) bide. Enter li ser girêkekê `ChosenEvent` dişîne, ku wek `on_tree_chosen`
digihîje nîvê Python:

```python
from navml.widgets.dialog.tree_view import ChosenEvent


class FolderDialog:  # the hand-written half of the document above
    async def on_tree_chosen(self, event: ChosenEvent) -> bool:
        self.close("/".join(event.node.names()))
        return True
```

## Di Python-ê de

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

`select(node)` her şaxê li jor girêkekê vedike û nîşankerê datîne ser wê; `selected_node` girêka di bin nîşankerê de
ye. Şaxek dema girtî ye `[+]` û dema vekirî ye `[-]` nîşan dide.

### Xwendina zarokan dema tê pirsîn

Girêkeke ku li şûna zarokên xwe `loader`-ek jê re hatiye dayîn, wan cara yekem ku şaxa wê vedibe dixwîne; bi vî
awayî dareke peldankan a ku root-a wê `/` e ji xwendina hemû dîskê direve. `probe`-ek ji bo `[+]`-ê bersiva "tiştek
heye?" dide bêyî ku hemûyan bixwîne; bê wê, girêkeke bi loader `[+]` nîşan dide heta ku vebe û vala were dîtin.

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

Ji bo dareke ku xwendinên wê dikarin li bendê bimînin (serverek, mount-eke mirî), `load_in_background` û
`probe_in_background` li ser dîmenê diyar bike: xwendin diçin thread-ekê, û şaxek vekirî û vala xuya dike heta ku ew
bigihîjin. Piştî guhertina girêkan bêyî agahdariya dîmenê (`node.forget()`, `node.set_children(...)`),
`tree.refresh()` bang bike.

## Taybetmendî

| Taybetmendî | Pêşdanasîn | Çi ye |
|---|---|---|
| `root` | `None` | `TreeNode`-a herî jor. Dayîna yeke din wê ji jor ve nîşan dide. |
| `collapsible` | `True` | Gelo şax vedibin û tên girtin (`[+]`, `[-]`); girtî be, hemû dar her tim tê nîşandan. |
| `type_to_search` | `True` | Gelo nivîsandin lêgerîna bilez dide destpêkirin; girtî be, tenê Ctrl+S. |
| `load_in_background` | `False` | Gelo zarokên girêkeke vekirî li ser thread-ekê têne xwendin. |
| `probe_in_background` | `False` | Gelo probe-a girêkeke venekirî li ser thread-ekê dixebite. |
| `framed`, `cursor`, `page_keys`, `error` | | Wek yên [ListViewer](list-viewer.md)-ê. |

`TreeNode(name, children=None, *, loader=None, probe=None, data=None, expanded=False)` her tiştê ku bername pê ve
girê dide di `data`-yê de diparêze; `names()` rêça navan e ji root-ê heta wê.

## Bûyer û bişkojk

| Bişkojk | Çi dike |
|---|---|
| Up, Down, PgUp, PgDn, Home, End | Diçe, wek di lîsteyekê de |
| Right | Şaxê vedike û diçe zaroka wê ya yekem |
| Left | Diçe girêka dêûbav |
| Backspace | Şaxa dêûbav digire, nîşanker diçe ser wê |
| Space, `+`, `-` | Şaxa di bin nîşankerê de vedike an digire |
| `*` | Her şaxa ku jixwe hatiye xwendin vedike |
| Enter, du tikandin | `ChosenEvent(node)` dişîne (`on_chosen`, an `on_<id>_chosen` li ser dêûbav) |
| Ctrl+S, an nivîsandin | Lêgerîna bilez: navê din ê ku wisa dest pê dike; `/` dikeve şaxa lihevhatî, Esc wê diqedîne |

Tikandinek li ser `[+]`-a rêzekê wê vedike.

## Binêre jî

- [`TreeView` di referansa pirtûkxaneyê de](../../../reference/navml/widgets/dialog/tree_view/tree_view.md#treeview)
- [ListViewer](list-viewer.md), [FileList](file-list.md)
- [Diyalog û kontrol](../09-dialogs-and-controls.md)
