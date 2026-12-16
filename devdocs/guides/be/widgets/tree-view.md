<!-- source: e94529c5565f -->
# TreeView

Дрэва іменаваных вузлоў з галінамі, якія разгортваюцца і згортваюцца: `TTreeView` з DOS Navigator. Гэта [ListViewer](list-viewer.md), радкі якога — бачныя вузлы, таму ў яго ёсць рамка, курсор, паласа пракруткі і кола мышы спіса; вузлы — звычайныя аб'екты `TreeNode`, ніколі не віджэты, і галіна можа прачытаць сваіх даччыных пры першым разгортванні.

![Дрэва тэчак праекта: «widgets» разгорнута, курсор на «dialog»](../../en/widgets/shots/tree-view.svg)

## У разметцы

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

Само дрэва перадаецца з Python: у разметцы `root` азначае корань дакумента, таму радок не можа назваць гэтую ўласцівасць. Задайце яе ў напісанай уручную палове, пасля `super().__init__()`, або з таго месца, што адкрывае дыялог (`dialog.tree.root = TreeNode(...)`). Enter на вузле адпраўляе `ChosenEvent`, якая трапляе ў Python-палову як `on_tree_chosen`:

```python
from navml.widgets.dialog.tree_view import ChosenEvent


class FolderDialog:  # the hand-written half of the document above
    async def on_tree_chosen(self, event: ChosenEvent) -> bool:
        self.close("/".join(event.node.names()))
        return True
```

## У Python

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

`select(node)` разгортвае кожную галіну над вузлом і ставіць на яго курсор; `selected_node` — вузел пад курсорам. Галіна паказвае `[+]`, пакуль згорнутая, і `[-]`, пакуль разгорнутая.

### Чытанне даччыных вузлоў па запыце

Вузел, якому замест даччыных дадзены `loader`, чытае іх пры першым разгортванні сваёй галіны — так дрэва тэчак з коранем у `/` пазбягае чытання ўсяго дыска. `probe` адказвае на пытанне «ці ёсць хоць адзін?» для `[+]`, не чытаючы іх усіх; без яго вузел з `loader` паказвае `[+]`, пакуль яго не разгорнуць і не высветляць, што ён пусты.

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

Для дрэва, чытанне якога можа чакаць (сервер, мёртвае мантаванне), задайце віду `load_in_background` і `probe_in_background`: чытанне ідзе ў паток, а галіна паказваецца разгорнутай і пустой, пакуль яно не скончыцца. Пасля змены вузлоў за спінай віда (`node.forget()`, `node.set_children(...)`) выклікайце `tree.refresh()`.

## Уласцівасці

| Уласцівасць | Па змаўчанні | Што гэта |
|---|---|---|
| `root` | `None` | Верхні `TreeNode`. Прысвойванне іншага паказвае яго з самага верху. |
| `collapsible` | `True` | Ці разгортваюцца і згортваюцца галіны (`[+]`, `[-]`); калі выключана, усё дрэва паказваецца заўсёды. |
| `type_to_search` | `True` | Ці пачынае ўвод тэксту хуткі пошук; калі выключана, пачынае толькі Ctrl+S. |
| `load_in_background` | `False` | Ці чытаюцца даччыныя разгорнутага вузла ў патоку. |
| `probe_in_background` | `False` | Ці выконваецца `probe` неразгорнутага вузла ў патоку. |
| `framed`, `cursor`, `page_keys`, `error` | | Як у [ListViewer](list-viewer.md). |

`TreeNode(name, children=None, *, loader=None, probe=None, data=None, expanded=False)` захоўвае ў `data` усё, што праграма на яго вешае; `names()` — шлях імёнаў ад кораня да яго.

## Падзеі і клавішы

| Клавіша | Што яна робіць |
|---|---|
| Up, Down, PgUp, PgDn, Home, End | Перамяшчаюць, як у спісе |
| Right | Разгортвае галіну і пераходзіць да яе першага даччынага вузла |
| Left | Пераходзіць да бацькоўскага вузла |
| Backspace | Згортвае галіну бацькі, курсор пераходзіць на яго |
| Space, `+`, `-` | Разгортвае або згортвае галіну пад курсорам |
| `*` | Разгортвае кожную ўжо прачытаную галіну |
| Enter, падвойная пстрычка | Адпраўляе `ChosenEvent(node)` (`on_chosen` або `on_<id>_chosen` у бацькі) |
| Ctrl+S або ўвод тэксту | Хуткі пошук: наступнае імя, якое так пачынаецца; `/` уваходзіць у знойдзеную галіну, Esc заканчвае пошук |

Пстрычка па `[+]` радка разгортвае яго.

## Глядзіце таксама

- [`TreeView` у даведніку па бібліятэцы](../../../reference/navml/widgets/dialog/tree_view/tree_view.md#treeview)
- [ListViewer](list-viewer.md), [FileList](file-list.md)
- [Дыялогі і элементы кіравання](../09-dialogs-and-controls.md)
