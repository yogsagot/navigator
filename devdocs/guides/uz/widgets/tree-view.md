<!-- source: e94529c5565f -->
# TreeView

Ochiladigan va yopiladigan shoxlari bor nomlangan tugunlar daraxti: DOS Navigator dagi `TTreeView`. Bu qatorlari
koʻrinib turgan tugunlar boʻlgan [ListViewer](list-viewer.md), shuning uchun unda roʻyxatning ramkasi, kursori,
aylantirish satri va gʻildiragi bor; tugunlar oddiy `TreeNode` obyektlari, hech qachon vidjetlar emas, va shox oʻz
bolalarini birinchi marta ochilganda oʻqishi mumkin.

![Loyiha jildlari daraxti, «widgets» ochiq va kursor «dialog» da](../../en/widgets/shots/tree-view.svg)

## Belgilashda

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

Daraxtning oʻzi Python dan beriladi: belgilashda `root` hujjatning ildizini bildiradi, shuning uchun bir qator bu
xususiyatni nomlay olmaydi. Uni qoʻlda yozilgan yarmida, `super().__init__()` dan keyin yoki muloqot oynasini
ochadigan koddan bering (`dialog.tree.root = TreeNode(...)`). Tugunda Enter `ChosenEvent` ni chiqaradi, u Python
yarmiga `on_tree_chosen` sifatida yetib keladi:

```python
from navml.widgets.dialog.tree_view import ChosenEvent


class FolderDialog:  # the hand-written half of the document above
    async def on_tree_chosen(self, event: ChosenEvent) -> bool:
        self.close("/".join(event.node.names()))
        return True
```

## Python da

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

`select(node)` tugun ustidagi har bir shoxni ochadi va kursorni unga qoʻyadi; `selected_node` kursor ostidagi tugun.
Shox yopiq paytda `[+]`, ochiq paytda `[-]` ni koʻrsatadi.

### Bola tugunlarni soʻralganda oʻqish

Bolalari oʻrniga `loader` berilgan tugun ularni shoxi birinchi marta ochilganda oʻqiydi: `/` da ildizlangan jildlar
daraxti butun diskni oʻqimaslikka shu tarzda erishadi. `probe` hammasini oʻqimasdan `[+]` uchun «unda bormi?»
savoliga javob beradi; usiz loader li tugun ochilib, boʻsh ekani aniqlanmaguncha `[+]` ni koʻrsatadi.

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

Oʻqishlari kutib qolishi mumkin boʻlgan daraxt uchun (server, ishlamay qolgan ulanish nuqtasi) koʻrinishda
`load_in_background` va `probe_in_background` ni oʻrnating: oʻqishlar oqimga ketadi va shox ular yetib kelguncha ochiq
va boʻsh koʻrinadi. Tugunlarni koʻrinishdan bexabar oʻzgartirgandan keyin (`node.forget()`, `node.set_children(...)`)
`tree.refresh()` ni chaqiring.

## Xususiyatlar

| Xususiyat | Standart | Nima u |
|---|---|---|
| `root` | `None` | Eng yuqori `TreeNode`. Boshqasini berish uni yuqoridan koʻrsatadi. |
| `collapsible` | `True` | Shoxlar ochiladi va yopiladimi (`[+]`, `[-]`); oʻchirilgan boʻlsa, butun daraxt doim koʻrsatiladi. |
| `type_to_search` | `True` | Yozish tezkor qidiruvni boshlaydimi; oʻchirilgan boʻlsa, faqat Ctrl+S boshlaydi. |
| `load_in_background` | `False` | Ochilgan tugunning bolalari oqimda oʻqiladimi. |
| `probe_in_background` | `False` | Ochilmagan tugunning probe i oqimda ishlaydimi. |
| `framed`, `cursor`, `page_keys`, `error` | | [ListViewer](list-viewer.md) dagi kabi. |

`TreeNode(name, children=None, *, loader=None, probe=None, data=None, expanded=False)` dastur unga nima ilsa, shuni
`data` da saqlaydi; `names()` ildizdan unga qadar boʻlgan nomlar yoʻli.

## Hodisalar va tugmalar

| Tugma | Nima qiladi |
|---|---|
| Up, Down, PgUp, PgDn, Home, End | Roʻyxatdagidek harakatlanish |
| Right | Shoxni ochish va uning birinchi bolasiga oʻtish |
| Left | Ota tugunga oʻtish |
| Backspace | Ota tugun shoxini yopish, kursor unga oʻtadi |
| Space, `+`, `-` | Kursor ostidagi shoxni ochish yoki yopish |
| `*` | Allaqachon oʻqilgan har bir shoxni ochish |
| Enter, ikki marta bosish | `ChosenEvent(node)` ni chiqarish (`on_chosen` yoki ota-vidjetda `on_<id>_chosen`) |
| Ctrl+S yoki yozish | Tezkor qidiruv: shunday boshlanadigan keyingi nom; `/` mos kelgan shoxga kiradi, Esc uni tugatadi |

Qatordagi `[+]` ni bosish uni ochadi.

## Shuningdek qarang

- [`TreeView` kutubxona maʼlumotnomasida](../../../reference/navml/widgets/dialog/tree_view/tree_view.md#treeview)
- [ListViewer](list-viewer.md), [FileList](file-list.md)
- [Muloqot oynalari va boshqaruv elementlari](../09-dialogs-and-controls.md)
