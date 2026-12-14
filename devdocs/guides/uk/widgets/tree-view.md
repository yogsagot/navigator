<!-- source: e94529c5565f -->
# TreeView

Дерево іменованих вузлів із гілками, що розкриваються і згортаються: `TTreeView` із DOS Navigator. Це [ListViewer](list-viewer.md), рядки якого — видимі вузли, тож він має рамку, курсор, смугу прокручування і коліщатко списку; вузли — звичайні об'єкти `TreeNode`, а не віджети, і гілка може прочитати свої дочірні вузли тоді, коли її вперше розкривають.

![Дерево каталогів проєкту: «widgets» розкрито, курсор на «dialog»](../../en/widgets/shots/tree-view.svg)

## У розмітці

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

Саме дерево передається з Python: `root` у розмітці означає корінь документа, тож рядок не може назвати цю властивість. Задайте її в написаній вручну половині, після `super().__init__()`, або там, де відкривають діалог (`dialog.tree.root = TreeNode(...)`). Enter на вузлі надсилає `ChosenEvent`, який доходить до половини на Python як `on_tree_chosen`:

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

`select(node)` розкриває кожну гілку над вузлом і ставить на нього курсор; `selected_node` — вузол під курсором. Гілка показує `[+]`, поки згорнута, і `[-]`, поки розкрита.

### Читання дочірніх віджетів на запит

Вузол, якому замість дочірніх вузлів дано `loader`, читає їх, коли його гілку вперше розкривають, — так дерево каталогів із коренем у `/` уникає читання всього диска. `probe` відповідає на питання «чи є там щось?» для `[+]`, не читаючи всього; без нього вузол із завантажувачем показує `[+]`, доки його не розкриють і не виявлять порожнім.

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

Для дерева, читання якого можуть чекати (сервер, мертва точка монтування), увімкніть у поданні `load_in_background` і `probe_in_background`: читання йдуть у потік, а гілка показується розкритою й порожньою, доки вони не завершаться. Змінивши вузли поза поданням (`node.forget()`, `node.set_children(...)`), викличте `tree.refresh()`.

## Властивості

| Властивість | Типово | Що це |
|---|---|---|
| `root` | `None` | Верхній `TreeNode`. Присвоєння іншого показує його з верху. |
| `collapsible` | `True` | Чи розкриваються й згортаються гілки (`[+]`, `[-]`); якщо вимкнено, усе дерево показано завжди. |
| `type_to_search` | `True` | Чи починає введення тексту швидкий пошук; якщо вимкнено, його починає лише Ctrl+S. |
| `load_in_background` | `False` | Чи читаються дочірні вузли розкритого вузла в потоці. |
| `probe_in_background` | `False` | Чи виконується перевірка нерозкритого вузла в потоці. |
| `framed`, `cursor`, `page_keys`, `error` | | Як у [ListViewer](list-viewer.md). |

`TreeNode(name, children=None, *, loader=None, probe=None, data=None, expanded=False)` зберігає в `data` все, що програма до нього чіпляє; `names()` — шлях імен від кореня до нього.

## Події та клавіші

| Клавіша | Що робить |
|---|---|
| Up, Down, PgUp, PgDn, Home, End | Переміщення, як у списку |
| Right | Розкриває гілку й переходить до її першого дочірнього вузла |
| Left | Переходить до батьківського вузла |
| Backspace | Згортає гілку батьківського вузла й ставить на нього курсор |
| Space, `+`, `-` | Розкриває або згортає гілку під курсором |
| `*` | Розкриває всі вже прочитані гілки |
| Enter, подвійне клацання | Надсилає `ChosenEvent(node)` (`on_chosen` або `on_<id>_chosen` у батьківського віджета) |
| Ctrl+S або введення тексту | Швидкий пошук: наступне ім'я, що так починається; `/` входить у знайдену гілку, Esc завершує пошук |

Клацання по `[+]` рядка розкриває його.

## Див. також

- [`TreeView` у довіднику бібліотеки](../../../reference/navml/widgets/dialog/tree_view/tree_view.md#treeview)
- [ListViewer](list-viewer.md), [FileList](file-list.md)
- [Діалоги та елементи керування](../09-dialogs-and-controls.md)
