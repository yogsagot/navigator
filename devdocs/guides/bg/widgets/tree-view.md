<!-- source: e94529c5565f -->
# TreeView

Дърво от именувани възли с клонове, които се отварят и затварят: `TTreeView` на DOS Navigator. Това е
[ListViewer](list-viewer.md), чиито редове са показаните възли, така че има рамката, курсора, лентата за превъртане и
колелцето на списъка; възлите са обикновени обекти `TreeNode`, никога уиджети, а клонът може да прочете дъщерните си
възли при първото си отваряне.

![Дърво с директориите на проект, с отворен „widgets“ и курсор върху „dialog“](../../en/widgets/shots/tree-view.svg)

## В маркирането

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

Самото дърво се подава от Python: `root` в маркирането означава корена на документа, така че ред не може да назове
свойството. Дайте го в ръчно написаната половина, след `super().__init__()`, или от този, който отваря диалоговия
прозорец (`dialog.tree.root = TreeNode(...)`). Enter върху възел изпраща `ChosenEvent`, което стига до половината на
Python като `on_tree_chosen`:

```python
from navml.widgets.dialog.tree_view import ChosenEvent


class FolderDialog:  # the hand-written half of the document above
    async def on_tree_chosen(self, event: ChosenEvent) -> bool:
        self.close("/".join(event.node.names()))
        return True
```

## В Python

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

`select(node)` отваря всеки клон над възела и поставя курсора върху него; `selected_node` е възелът под курсора. Клонът
показва `[+]`, докато е затворен, и `[-]`, докато е отворен.

### Четене на дъщерните възли при поискване

Възел, на който е даден `loader` вместо дъщерните му възли, ги прочита при първото отваряне на клона си; така дърво
на директориите с корен `/` избягва да прочете целия диск. `probe` отговаря на „има ли изобщо?“ за `[+]`, без да ги
чете всичките; без него възел със зареждаща функция показва `[+]`, докато не бъде отворен и намерен празен.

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

За дърво, чието четене може да чака (сървър, мъртво монтиране), задайте `load_in_background` и `probe_in_background`
на изгледа: четенето отива в нишка, а клонът се показва отворен и празен, докато резултатите не пристигнат. След като
промените възлите зад гърба на изгледа (`node.forget()`, `node.set_children(...)`), извикайте `tree.refresh()`.

## Свойства

| Свойство | По подразбиране | Какво е |
|---|---|---|
| `root` | `None` | Горният `TreeNode`. Присвояването на друг го показва от началото. |
| `collapsible` | `True` | Дали клоновете се отварят и затварят (`[+]`, `[-]`); изключено, цялото дърво винаги се показва. |
| `type_to_search` | `True` | Дали писането започва бързо търсене; изключено, само Ctrl+S го започва. |
| `load_in_background` | `False` | Дали дъщерните възли на отворен възел се четат в нишка. |
| `probe_in_background` | `False` | Дали проверката (probe) на неотворен възел се изпълнява в нишка. |
| `framed`, `cursor`, `page_keys`, `error` | | Както при [ListViewer](list-viewer.md). |

`TreeNode(name, children=None, *, loader=None, probe=None, data=None, expanded=False)` пази в `data` каквото
програмата закачи на него; `names()` е пътят от имена от корена надолу до него.

## Събития и клавиши

| Клавиш | Какво прави |
|---|---|
| Up, Down, PgUp, PgDn, Home, End | Преместват, както в списък |
| Right | Отваря клона и отива на първия му дъщерен възел |
| Left | Отива на родителския възел |
| Backspace | Затваря клона на родителя, курсорът отива върху него |
| Space, `+`, `-` | Отваря или затваря клона под курсора |
| `*` | Отваря всеки вече прочетен клон |
| Enter, двойно щракване | Изпраща `ChosenEvent(node)` (`on_chosen` или `on_<id>_chosen` в родителя) |
| Ctrl+S или писане | Бързото търсене: следващото име, което започва така; `/` влиза в намерения клон, Esc го прекратява |

Щракване върху `[+]` на ред го отваря.

## Вижте също

- [`TreeView` в справочника на библиотеката](../../../reference/navml/widgets/dialog/tree_view/tree_view.md#treeview)
- [ListViewer](list-viewer.md), [FileList](file-list.md)
- [Диалогови прозорци и контроли](../09-dialogs-and-controls.md)
