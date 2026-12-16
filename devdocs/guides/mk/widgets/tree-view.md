<!-- source: e94529c5565f -->
# TreeView

Дрво од именувани јазли со гранки што се отвораат и затвораат: `TTreeView` од DOS Navigator. Тоа е
[ListViewer](list-viewer.md) чии редови се прикажаните јазли, па ги има рамката, курсорот, лентата за лизгање и
тркалцето на листата; јазлите се обични објекти `TreeNode`, никогаш виџети, а гранката може да ги прочита своите деца
првиот пат кога ќе се отвори.

![Дрво од папките на еден проект, со отворено „widgets“ и курсорот на „dialog“](../../en/widgets/shots/tree-view.svg)

## Во јазикот за означување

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

Самото дрво се предава од Python: `root` во јазикот за означување значи коренот на документот, па ред не може да го
именува својството. Дајте го во рачно напишаната половина, по `super().__init__()`, или од оној што го отвора дијалогот
(`dialog.tree.root = TreeNode(...)`). Enter на јазол емитува `ChosenEvent`, што стигнува до половината на Python како
`on_tree_chosen`:

```python
from navml.widgets.dialog.tree_view import ChosenEvent


class FolderDialog:  # the hand-written half of the document above
    async def on_tree_chosen(self, event: ChosenEvent) -> bool:
        self.close("/".join(event.node.names()))
        return True
```

## Во Python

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

`select(node)` ја отвора секоја гранка над јазолот и го става курсорот на него; `selected_node` е јазолот под
курсорот. Гранката покажува `[+]` додека е затворена и `[-]` додека е отворена.

### Читање на децата кога ќе се побара

Јазол на кој му е даден `loader` наместо децата ги чита првиот пат кога неговата гранка ќе се отвори, и така дрво на
папки со корен во `/` избегнува да го чита целиот диск. `probe` одговара на „има ли деца?“ за `[+]` без да ги чита
сите; без него, јазол со `loader` покажува `[+]` додека не се отвори и не се покаже дека е празен.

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

За дрво чие читање може да чека (сервер, мртво монтирање), поставете ги `load_in_background` и `probe_in_background`
на погледот: читањата одат во нишка, а гранката се прикажува отворена и празна додека не пристигнат. По менувањето на
јазлите зад грбот на погледот (`node.forget()`, `node.set_children(...)`), повикајте `tree.refresh()`.

## Својства

| Својство | Основно | Што е |
|---|---|---|
| `root` | `None` | Најгорниот `TreeNode`. Доделување на друг го прикажува од врвот. |
| `collapsible` | `True` | Дали гранките се отвораат и затвораат (`[+]`, `[-]`); исклучено, целото дрво секогаш е прикажано. |
| `type_to_search` | `True` | Дали пишувањето го започнува брзото барање; исклучено, тоа го прави само Ctrl+S. |
| `load_in_background` | `False` | Дали децата на отворен јазол се читаат во нишка. |
| `probe_in_background` | `False` | Дали `probe` на неотворен јазол се извршува во нишка. |
| `framed`, `cursor`, `page_keys`, `error` | | Како кај [ListViewer](list-viewer.md). |

`TreeNode(name, children=None, *, loader=None, probe=None, data=None, expanded=False)` чува во `data` што и да закачи
програмата на него; `names()` е патеката од имиња од коренот до него.

## Настани и тастери

| Тастер | Што прави |
|---|---|
| Up, Down, PgUp, PgDn, Home, End | Поместување, како во листа |
| Right | Ја отвора гранката и оди на нејзиното прво дете |
| Left | Оди на родителскиот јазол |
| Backspace | Ја затвора гранката на родителот, со курсорот на неа |
| Space, `+`, `-` | Ја отвора или затвора гранката под курсорот |
| `*` | Ја отвора секоја гранка што е веќе прочитана |
| Enter, двоен клик | Емитува `ChosenEvent(node)` (`on_chosen`, или `on_<id>_chosen` на родителот) |
| Ctrl+S, или пишување | Брзото барање: следното име што почнува така; `/` влегува во пронајдената гранка, Esc го завршува |

Клик на `[+]` на ред ја отвора гранката.

## Видете исто така

- [`TreeView` во референцата за библиотеката](../../../reference/navml/widgets/dialog/tree_view/tree_view.md#treeview)
- [ListViewer](list-viewer.md), [FileList](file-list.md)
- [Дијалози и контроли](../09-dialogs-and-controls.md)
