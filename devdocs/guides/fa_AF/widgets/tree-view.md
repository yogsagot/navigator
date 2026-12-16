<!-- source: e94529c5565f -->
# TreeView

درختی از گره‌های نام‌دار با شاخه‌هایی که باز و بسته می‌شوند: `TTreeView` در DOS Navigator. یک
[ListViewer](list-viewer.md) است که ردیف‌هایش گره‌های نمایان‌اند، پس قاب، مکان‌نما، نوار پیمایش و چرخ موسِ فهرست را
دارد؛ گره‌ها اشیای سادهٔ `TreeNode` هستند، هرگز ویجت نیستند، و یک شاخه می‌تواند فرزندانش را نخستین بار که باز
می‌شود بخواند.

![درختی از پوشه‌های یک پروژه، با «widgets» باز و مکان‌نما روی «dialog»](../../en/widgets/shots/tree-view.svg)

## در نشانه‌گذاری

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

خود درخت از Python داده می‌شود: `root` در نشانه‌گذاری به معنای ریشهٔ سند است، پس یک خط نمی‌تواند این ویژگی را نام
ببرد. آن را در نیمهٔ دست‌نویس، پس از `super().__init__()`، یا از سوی کسی که کادر گفتگو را باز می‌کند
(`dialog.tree.root = TreeNode(...)`) بدهید. Enter روی یک گره `ChosenEvent` را می‌فرستد که به صورت `on_tree_chosen`
به نیمهٔ Python می‌رسد:

```python
from navml.widgets.dialog.tree_view import ChosenEvent


class FolderDialog:  # the hand-written half of the document above
    async def on_tree_chosen(self, event: ChosenEvent) -> bool:
        self.close("/".join(event.node.names()))
        return True
```

## در Python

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

`select(node)` هر شاخهٔ بالای یک گره را باز می‌کند و مکان‌نما را روی آن می‌گذارد؛ `selected_node` گرهٔ زیر
مکان‌نماست. یک شاخه هنگام بسته بودن `[+]` و هنگام باز بودن `[-]` نشان می‌دهد.

### خواندن فرزندان هنگام درخواست

گره‌ای که به جای فرزندانش یک `loader` به آن داده شده، آن‌ها را نخستین بار که شاخه‌اش باز می‌شود می‌خواند؛ درختی از
پوشه‌ها با ریشهٔ `/` این‌گونه از خواندن کل دیسک پرهیز می‌کند. یک `probe` بی آنکه همه را بخواند برای `[+]` به پرسش
«آیا فرزندی دارد؟» پاسخ می‌دهد؛ بدون آن، گره‌ای که loader دارد تا وقتی باز شود و خالی از آب درآید `[+]` نشان
می‌دهد.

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

برای درختی که خواندنش ممکن است منتظر بماند (یک سرور، یک mount مرده)، `load_in_background` و `probe_in_background` را
روی نما تنظیم کنید: خواندن‌ها به یک رشته می‌روند و یک شاخه تا رسیدن آن‌ها باز و خالی نشان داده می‌شود. پس از تغییر
گره‌ها پشت سر نما (`node.forget()`، `node.set_children(...)`)، `tree.refresh()` را فرا بخوانید.

## ویژگی‌ها

| ویژگی | پیش‌فرض | چیست |
|---|---|---|
| `root` | `None` | `TreeNode` بالایی. مقداردهی یکی دیگر آن را از بالا نشان می‌دهد. |
| `collapsible` | `True` | آیا شاخه‌ها باز و بسته می‌شوند (`[+]`، `[-]`)؛ اگر خاموش باشد، کل درخت همیشه نشان داده می‌شود. |
| `type_to_search` | `True` | آیا تایپ کردن جستجوی سریع را آغاز می‌کند؛ اگر خاموش باشد، فقط Ctrl+S. |
| `load_in_background` | `False` | آیا فرزندان گرهٔ بازشده روی یک رشته خوانده می‌شوند. |
| `probe_in_background` | `False` | آیا probe گرهٔ بازنشده روی یک رشته اجرا می‌شود. |
| `framed`، `cursor`، `page_keys`، `error` | | مانند [ListViewer](list-viewer.md). |

`TreeNode(name, children=None, *, loader=None, probe=None, data=None, expanded=False)` هر چه برنامه به آن بیاویزد در
`data` نگه می‌دارد؛ `names()` مسیر نام‌ها از ریشه تا آن است.

## رویدادها و کلیدها

| کلید | کار آن |
|---|---|
| Up، Down، PgUp، PgDn، Home، End | جابه‌جایی، مانند یک فهرست |
| Right | باز کردن شاخه و رفتن به نخستین فرزندش |
| Left | رفتن به گرهٔ والد |
| Backspace | بستن شاخهٔ والد، با مکان‌نما روی آن |
| Space، `+`، `-` | باز یا بسته کردن شاخهٔ زیر مکان‌نما |
| `*` | باز کردن همهٔ شاخه‌هایی که از پیش خوانده شده‌اند |
| Enter، دوبار کلیک | فرستادن `ChosenEvent(node)` (`on_chosen`، یا `on_<id>_chosen` روی والد) |
| Ctrl+S، یا تایپ کردن | جستجوی سریع: نام بعدی که این‌گونه آغاز شود؛ `/` به شاخهٔ یافته‌شده می‌رود، Esc آن را پایان می‌دهد |

کلیک روی `[+]` یک ردیف آن را باز می‌کند.

## همچنین ببینید

- [`TreeView` در مرجع کتابخانه](../../../reference/navml/widgets/dialog/tree_view/tree_view.md#treeview)
- [ListViewer](list-viewer.md)، [FileList](file-list.md)
- [کادرهای گفتگو و کنترل‌ها](../09-dialogs-and-controls.md)
