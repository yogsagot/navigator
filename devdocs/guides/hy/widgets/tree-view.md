<!-- source: e94529c5565f -->
# TreeView

Անվանված հանգույցների ծառ՝ բացվող և փակվող ճյուղերով․ DOS Navigator-ի `TTreeView`-ն։ Այն [ListViewer](list-viewer.md) է, որի շարքերը ցուցադրվող հանգույցներն են, ուստի ունի ցուցակի շրջանակը, կուրսորը, ոլորման գոտին և անիվը․ հանգույցները պարզ `TreeNode` օբյեկտներ են, երբեք՝ վիջեթներ, և ճյուղը կարող է կարդալ իր զավակներին այն պահին, երբ առաջին անգամ բացվում է։

![Նախագծի դիրեկտորիաների ծառ՝ «widgets»-ը բաց է, կուրսորը «dialog»-ի վրա է](../../en/widgets/shots/tree-view.svg)

## Նշագրման մեջ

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

Ծառն ինքը փոխանցվում է Python-ից․ նշագրման մեջ `root`-ը նշանակում է փաստաթղթի արմատը, ուստի տողը չի կարող անվանել այդ հատկությունը։ Տվեք այն ձեռքով գրված կեսում՝ `super().__init__()`-ից հետո, կամ այն կողմից, որը բացում է երկխոսության պատուհանը (`dialog.tree.root = TreeNode(...)`)։ Enter-ը հանգույցի վրա արձակում է `ChosenEvent`, որը Python կեսին հասնում է որպես `on_tree_chosen`․

```python
from navml.widgets.dialog.tree_view import ChosenEvent


class FolderDialog:  # the hand-written half of the document above
    async def on_tree_chosen(self, event: ChosenEvent) -> bool:
        self.close("/".join(event.node.names()))
        return True
```

## Python-ում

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

`select(node)`-ը բացում է հանգույցից վերև գտնվող բոլոր ճյուղերը և կուրսորը դնում նրա վրա․ `selected_node`-ը կուրսորի տակի հանգույցն է։ Ճյուղը ցույց է տալիս `[+]`, երբ փակ է, և `[-]`, երբ բաց է։

### Զավակները կարդալ, երբ հարցնում են

Հանգույցը, որին իր զավակների փոխարեն տրված է `loader`, կարդում է դրանք, երբ նրա ճյուղն առաջին անգամ բացվում է․ այսպես է `/`-ից սկսվող դիրեկտորիաների ծառը խուսափում ամբողջ սկավառակը կարդալուց։ `probe`-ը պատասխանում է «ունի՞ որևէ մեկը» հարցին՝ `[+]`-ի համար, առանց բոլորին կարդալու․ առանց դրա `loader` ունեցող հանգույցը ցույց է տալիս `[+]`, մինչև բացվի և դատարկ գտնվի։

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

Այն ծառի համար, որի ընթերցումները կարող են սպասել (սերվեր, մեռած մոնտաժման կետ), տեսքի վրա սահմանեք `load_in_background`-ը և `probe_in_background`-ը․ ընթերցումները գնում են հոսք (thread), և ճյուղը բաց ու դատարկ է երևում, մինչև դրանք հասնեն։ Տեսքից թաքուն հանգույցները փոխելուց հետո (`node.forget()`, `node.set_children(...)`) կանչեք `tree.refresh()`։

## Հատկություններ

| Հատկություն | Լռելյայն | Ինչ է այն |
|---|---|---|
| `root` | `None` | Վերևի `TreeNode`-ը։ Ուրիշը վերագրելիս այն ցույց է տրվում վերևից։ |
| `collapsible` | `True` | Արդյոք ճյուղերը բացվում և փակվում են (`[+]`, `[-]`)․ անջատված լինելու դեպքում ամբողջ ծառը միշտ ցուցադրված է։ |
| `type_to_search` | `True` | Արդյոք մուտքագրելը սկսում է արագ որոնումը․ անջատված լինելու դեպքում՝ միայն Ctrl+S-ը։ |
| `load_in_background` | `False` | Արդյոք բացված հանգույցի զավակները կարդացվում են հոսքում։ |
| `probe_in_background` | `False` | Արդյոք չբացված հանգույցի `probe`-ը աշխատում է հոսքում։ |
| `framed`, `cursor`, `page_keys`, `error` | | Ինչպես [ListViewer](list-viewer.md)-ինը։ |

`TreeNode(name, children=None, *, loader=None, probe=None, data=None, expanded=False)`-ը `data`-ում պահում է այն, ինչ ծրագիրը կախում է դրանից․ `names()`-ը անունների ճանապարհն է արմատից մինչև այն։

## Իրադարձություններ և ստեղներ

| Ստեղն | Ինչ է անում |
|---|---|
| Up, Down, PgUp, PgDn, Home, End | Տեղափոխվում է, ինչպես ցուցակում |
| Right | Բացում է ճյուղը և անցնում նրա առաջին զավակին |
| Left | Անցնում է ծնող հանգույցին |
| Backspace | Փակում է ծնողի ճյուղը, կուրսորը՝ դրա վրա |
| Space, `+`, `-` | Բացում կամ փակում է կուրսորի տակի ճյուղը |
| `*` | Բացում է արդեն կարդացված բոլոր ճյուղերը |
| Enter, կրկնակի սեղմում | Արձակում է `ChosenEvent(node)` (`on_chosen` կամ ծնողի վրա `on_<id>_chosen`) |
| Ctrl+S կամ մուտքագրում | Արագ որոնումը՝ հաջորդ անունը, որն այդպես է սկսվում․ `/`-ը մտնում է համընկած ճյուղի մեջ, Esc-ն ավարտում է այն |

Շարքի `[+]`-ի վրա մկնիկով սեղմումը բացում է այն։

## Տե՛ս նաև

- [`TreeView` գրադարանի տեղեկատուում](../../../reference/navml/widgets/dialog/tree_view/tree_view.md#treeview)
- [ListViewer](list-viewer.md), [FileList](file-list.md)
- [Երկխոսության պատուհաններ և կառավարման տարրեր](../09-dialogs-and-controls.md)
