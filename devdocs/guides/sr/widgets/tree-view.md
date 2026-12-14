<!-- source: e94529c5565f -->
# TreeView

Стабло именованих чворова са гранама које се отварају и затварају: `TTreeView` програма DOS Navigator. То је
[ListViewer](list-viewer.md) чији су редови приказани чворови, па има оквир, курсор, клизач и точкић миша као
списак; чворови су обични објекти `TreeNode`, никада виџети, а грана може да прочита своју децу први пут када се
отвори.

![Стабло фасцикли пројекта, са отвореним „widgets“ и курсором на „dialog“](../../en/widgets/shots/tree-view.svg)

## У означавању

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

Само стабло се предаје из Python-а: `root` у означавању значи корен документа, па ред не може да именује то својство.
Задајте га у ручно писаној половини, после `super().__init__()`, или из кода који отвара дијалог
(`dialog.tree.root = TreeNode(...)`). Enter на чвору емитује `ChosenEvent`, који до Python половине стиже као
`on_tree_chosen`:

```python
from navml.widgets.dialog.tree_view import ChosenEvent


class FolderDialog:  # the hand-written half of the document above
    async def on_tree_chosen(self, event: ChosenEvent) -> bool:
        self.close("/".join(event.node.names()))
        return True
```

## У Python-у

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

`select(node)` отвара сваку грану изнад чвора и ставља курсор на њега; `selected_node` је чвор испод курсора. Грана
приказује `[+]` док је затворена и `[-]` док је отворена.

### Читање деце на захтев

Чвор коме је уместо деце дат `loader` чита их први пут када се његова грана отвори; тако стабло фасцикли са кореном у
`/` избегава читање целог диска. `probe` одговара на питање „има ли их уопште?“ за `[+]`, а да их не чита све; без
њега чвор са `loader` приказује `[+]` док се не отвори и не покаже празним.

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

За стабло чија читања могу да чекају (сервер, мртво монтирање), поставите `load_in_background` и
`probe_in_background` на приказу: читања иду у нит, а грана се приказује отворена и празна док она не стигну. Када
промените чворове мимо приказа (`node.forget()`, `node.set_children(...)`), позовите `tree.refresh()`.

## Својства

| Својство | Подразумевано | Шта је |
|---|---|---|
| `root` | `None` | Горњи `TreeNode`. Додела другог приказује га од врха. |
| `collapsible` | `True` | Да ли се гране отварају и затварају (`[+]`, `[-]`); искључено, увек се приказује цело стабло. |
| `type_to_search` | `True` | Да ли куцање покреће брзу претрагу; искључено, покреће је само Ctrl+S. |
| `load_in_background` | `False` | Да ли се деца отвореног чвора читају у нити. |
| `probe_in_background` | `False` | Да ли се `probe` неотвореног чвора извршава у нити. |
| `framed`, `cursor`, `page_keys`, `error` | | Као код [ListViewer](list-viewer.md). |

`TreeNode(name, children=None, *, loader=None, probe=None, data=None, expanded=False)` чува у `data` шта год програм
окачи на њега; `names()` је путања имена од корена до њега.

## Догађаји и тастери

| Тастер | Шта ради |
|---|---|
| Up, Down, PgUp, PgDn, Home, End | Померају, као у списку |
| Right | Отвара грану и прелази на њено прво дете |
| Left | Прелази на родитељски чвор |
| Backspace | Затвара грану родитеља, са курсором на њему |
| Space, `+`, `-` | Отвара или затвара грану испод курсора |
| `*` | Отвара сваку већ прочитану грану |
| Enter, двоклик | Емитује `ChosenEvent(node)` (`on_chosen`, или `on_<id>_chosen` на родитељу) |
| Ctrl+S или куцање | Брза претрага: следеће име које тако почиње; `/` улази у пронађену грану, Esc је завршава |

Клик на `[+]` у реду отвара грану.

## Видети такође

- [`TreeView` у референтном приручнику библиотеке](../../../reference/navml/widgets/dialog/tree_view/tree_view.md#treeview)
- [ListViewer](list-viewer.md), [FileList](file-list.md)
- [Дијалози и контроле](../09-dialogs-and-controls.md)
