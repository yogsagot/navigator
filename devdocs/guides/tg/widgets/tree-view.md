<!-- source: e94529c5565f -->
# TreeView

Дарахти гиреҳҳои номдор бо шохаҳое, ки кушода ва пӯшида мешаванд: `TTreeView`-и DOS Navigator. Ин
[ListViewer](list-viewer.md) аст, ки сатрҳояш гиреҳҳои намоён мебошанд, бинобар ин он чаҳорчӯба, курсор, навори
варақзанӣ ва чархаки муши рӯйхатро дорад; гиреҳҳо объектҳои оддии `TreeNode` мебошанд, ҳеҷ гоҳ виҷет не, ва шоха
метавонад фарзандонашро бори аввал, ки кушода мешавад, хонад.

![Дарахти ҷузвдонҳои лоиҳа, ки «widgets» кушода аст ва курсор дар «dialog»](../../en/widgets/shots/tree-view.svg)

## Дар нишонагузорӣ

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

Худи дарахт аз Python дода мешавад: дар нишонагузорӣ `root` решаи ҳуҷҷатро ифода мекунад, бинобар ин сатр наметавонад
ин хосиятро ном барад. Онро дар нимаи дастнавис, пас аз `super().__init__()`, ё аз ҷониби касе, ки равзанаи
гуфтугӯро мекушояд (`dialog.tree.root = TreeNode(...)`), диҳед. Enter дар гиреҳ `ChosenEvent`-ро мефиристад, ки ба
нимаи Python ҳамчун `on_tree_chosen` мерасад:

```python
from navml.widgets.dialog.tree_view import ChosenEvent


class FolderDialog:  # the hand-written half of the document above
    async def on_tree_chosen(self, event: ChosenEvent) -> bool:
        self.close("/".join(event.node.names()))
        return True
```

## Дар Python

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

`select(node)` ҳар шохаи болои гиреҳро мекушояд ва курсорро ба он мегузорад; `selected_node` гиреҳи зери курсор
аст. Шоха ҳангоми пӯшида буданаш `[+]` ва ҳангоми кушода буданаш `[-]` нишон медиҳад.

### Хондани фарзандон ҳангоми дархост

Гиреҳе, ки ба ҷойи фарзандонаш `loader` гирифтааст, онҳоро бори аввал, ки шохааш кушода мешавад, мехонад; ҳамин тавр
дарахти ҷузвдонҳо бо решаи `/` аз хондани тамоми диск худдорӣ мекунад. `probe` ба саволи «оё ягон фарзанд дорад?»
барои `[+]` ҷавоб медиҳад, бе он ки ҳамаашонро хонад; бе он гиреҳи боркунандадор то кушода шудан ва холӣ баромаданаш
`[+]` нишон медиҳад.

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

Барои дарахте, ки хондани он метавонад интизор шавад (сервер, нуқтаи васли мурда), дар намуд `load_in_background`
ва `probe_in_background`-ро фаъол кунед: хондан ба ришта меравад ва шоха то омадани натиҷа кушода ва холӣ нишон
дода мешавад. Пас аз тағйир додани гиреҳҳо бе огоҳии намуд (`node.forget()`, `node.set_children(...)`),
`tree.refresh()`-ро даъват кунед.

## Хосиятҳо

| Хосият | Пешфарз | Чист |
|---|---|---|
| `root` | `None` | `TreeNode`-и болоӣ. Таъин кардани дигаре онро аз боло нишон медиҳад. |
| `collapsible` | `True` | Оё шохаҳо кушода ва пӯшида мешаванд (`[+]`, `[-]`); хомӯш бошад, тамоми дарахт ҳамеша нишон дода мешавад. |
| `type_to_search` | `True` | Оё чоп кардан ҷустуҷӯи зудро оғоз мекунад; хомӯш бошад, танҳо Ctrl+S. |
| `load_in_background` | `False` | Оё фарзандони гиреҳи кушодашуда дар ришта хонда мешаванд. |
| `probe_in_background` | `False` | Оё санҷиши пешакии гиреҳи кушоданашуда дар ришта иҷро мешавад. |
| `framed`, `cursor`, `page_keys`, `error` | | Мисли дар [ListViewer](list-viewer.md). |

`TreeNode(name, children=None, *, loader=None, probe=None, data=None, expanded=False)` ҳар чизеро, ки барнома ба он
меовезад, дар `data` нигоҳ медорад; `names()` роҳи номҳо аз реша то он аст.

## Ҳодисаҳо ва тугмаҳо

| Тугма | Чӣ мекунад |
|---|---|
| Up, Down, PgUp, PgDn, Home, End | Ҳаракат, мисли дар рӯйхат |
| Right | Шохаро мекушояд ва ба фарзанди аввалинаш меравад |
| Left | Ба гиреҳи волидӣ меравад |
| Backspace | Шохаи волидро мепӯшад, курсор ба он |
| Space, `+`, `-` | Шохаи зери курсорро мекушояд ё мепӯшад |
| `*` | Ҳар шохаи аллакай хондашударо мекушояд |
| Enter, ду бор зер кардан | `ChosenEvent(node)`-ро мефиристад (`on_chosen` ё `on_<id>_chosen` дар волид) |
| Ctrl+S ё чоп кардан | Ҷустуҷӯи зуд: номи навбатие, ки ҳамин тавр оғоз мешавад; `/` ба шохаи мувофиқ медарояд, Esc онро тамом мекунад |

Зер кардан ба `[+]`-и сатр онро мекушояд.

## Инчунин нигаред

- [`TreeView` дар маълумотномаи китобхона](../../../reference/navml/widgets/dialog/tree_view/tree_view.md#treeview)
- [ListViewer](list-viewer.md), [FileList](file-list.md)
- [Равзанаҳои гуфтугӯ ва унсурҳои идоракунӣ](../09-dialogs-and-controls.md)
