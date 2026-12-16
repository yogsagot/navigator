<!-- source: e94529c5565f -->
# TreeView

Нээгдэж, хаагддаг салаатай, нэртэй зангилаануудын мод: DOS Navigator-ийн `TTreeView`. Энэ нь мөрүүд нь харагдаж буй зангилаанууд байдаг [ListViewer](list-viewer.md) тул жагсаалтын хүрээ, заагч, гүйлгэх мөр, хулганы дугуйтай; зангилаанууд нь энгийн `TreeNode` объектууд, хэзээ ч виджет биш, салаа анх нээгдэх үедээ хүүхдүүдээ уншиж болно.

![Төслийн директоруудын мод, «widgets» нээлттэй, заагч «dialog» дээр](../../en/widgets/shots/tree-view.svg)

## Тэмдэглэгээнд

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

Модыг өөрийг нь Python-оос өгнө: тэмдэглэгээнд `root` нь баримтын үндсийг (root) хэлдэг тул нэг мөр энэ шинж чанарыг нэрлэж чадахгүй. Үүнийг гараар бичсэн хагаст, `super().__init__()`-ийн дараа, эсвэл харилцах цонхыг нээж буй талаас (`dialog.tree.root = TreeNode(...)`) өгнө. Зангилаа дээр Enter дарахад `ChosenEvent` илгээгдэх бөгөөд энэ нь Python хагаст `on_tree_chosen` болж хүрнэ:

```python
from navml.widgets.dialog.tree_view import ChosenEvent


class FolderDialog:  # the hand-written half of the document above
    async def on_tree_chosen(self, event: ChosenEvent) -> bool:
        self.close("/".join(event.node.names()))
        return True
```

## Python-д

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

`select(node)` зангилааны дээрх бүх салааг нээж, заагчийг түүн дээр тавина; `selected_node` бол заагчийн доорх зангилаа. Салаа хаалттай үедээ `[+]`, нээлттэй үедээ `[-]` харуулна.

### Асуухад хүүхдүүдийг унших

Хүүхдүүдийн оронд `loader` өгөгдсөн зангилаа салаа нь анх нээгдэх үед тэднийг уншина; `/`-оос эхэлсэн директорын мод бүх дискийг уншихаас ингэж зайлсхийдэг. `probe` нь бүгдийг нь уншилгүйгээр `[+]`-д зориулж «хүүхэд байгаа юу?» гэдэгт хариулна; түүнгүй бол `loader`-тэй зангилаа нээгдэж, хоосон нь мэдэгдэх хүртэл `[+]` харуулна.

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

Унших нь удаж болох модонд (сервер, үхсэн холболт) харагдац дээр `load_in_background` ба `probe_in_background`-ийг тохируулна: уншилтууд урсгал руу очих бөгөөд тэд ирэх хүртэл салаа нээлттэй, хоосон харагдана. Харагдацаас нууцаар зангилаануудыг өөрчилсний дараа (`node.forget()`, `node.set_children(...)`) `tree.refresh()`-ийг дуудна.

## Шинж чанарууд

| Шинж чанар | Анхдагч утга | Юу вэ |
|---|---|---|
| `root` | `None` | Дээд `TreeNode`. Өөр нэгийг оноовол түүнийг дээрээс нь харуулна. |
| `collapsible` | `True` | Салаанууд нээгдэж, хаагдах эсэх (`[+]`, `[-]`); унтраалттай бол бүх мод үргэлж харагдана. |
| `type_to_search` | `True` | Бичихэд шуурхай хайлт эхлэх эсэх; унтраалттай бол зөвхөн Ctrl+S эхлүүлнэ. |
| `load_in_background` | `False` | Нээгдсэн зангилааны хүүхдүүдийг урсгал дээр унших эсэх. |
| `probe_in_background` | `False` | Нээгдээгүй зангилааны `probe` урсгал дээр ажиллах эсэх. |
| `framed`, `cursor`, `page_keys`, `error` | | [ListViewer](list-viewer.md)-ийнх шиг. |

`TreeNode(name, children=None, *, loader=None, probe=None, data=None, expanded=False)` програмын түүнд өлгөсөн бүх зүйлийг `data`-д хадгална; `names()` бол үндэснээс түүн хүртэлх нэрсийн зам.

## Үйл явдал ба товчнууд

| Товч | Юу хийдэг |
|---|---|
| Up, Down, PgUp, PgDn, Home, End | Жагсаалтад шиг шилжинэ |
| Right | Салааг нээж, эхний хүүхэд рүү нь очно |
| Left | Эцэг зангилаа руу очно |
| Backspace | Эцгийн салааг хааж, заагчийг түүн дээр тавина |
| Space, `+`, `-` | Заагчийн доорх салааг нээх эсвэл хаах |
| `*` | Аль хэдийн уншсан бүх салааг нээнэ |
| Enter, давхар дарах | `ChosenEvent(node)` илгээнэ (`on_chosen`, эсвэл эцэг дээр `on_<id>_chosen`) |
| Ctrl+S, эсвэл бичих | Шуурхай хайлт: тийм эхлэлтэй дараагийн нэр; `/` таарсан салаа руу орно, Esc дуусгана |

Мөрийн `[+]` дээр дарахад түүнийг нээнэ.

## Мөн үзнэ үү

- [Сангийн лавлах дахь `TreeView`](../../../reference/navml/widgets/dialog/tree_view/tree_view.md#treeview)
- [ListViewer](list-viewer.md), [FileList](file-list.md)
- [Харилцах цонх ба удирдлагын элементүүд](../09-dialogs-and-controls.md)
