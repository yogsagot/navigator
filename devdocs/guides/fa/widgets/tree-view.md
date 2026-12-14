<!-- source: e94529c5565f -->
# TreeView

درختی از گره‌های نام‌دار با شاخه‌هایی که باز و بسته می‌شوند: `TTreeView` در DOS Navigator. یک
[ListViewer](list-viewer.md) است که ردیف‌هایش گره‌های نمایان‌اند، پس قاب، مکان‌نما، نوار پیمایش و چرخ ماوسِ فهرست را
دارد؛ گره‌ها شیءهای سادهٔ `TreeNode` هستند، هرگز ویجت نیستند، و یک شاخه می‌تواند فرزندانش را نخستین بار که باز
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

خود درخت از Python داده می‌شود: `root` در نشانه‌گذاری یعنی ریشهٔ سند، پس یک خط نمی‌تواند این ویژگی را نام ببرد. آن
را در نیمهٔ دست‌نویس، پس از `super().__init__()`، یا از سوی هر کسی که کادر گفتگو را باز می‌کند
(`dialog.tree.root = TreeNode(...)`) بدهید. Enter روی یک گره `ChosenEvent` را می‌فرستد که به‌صورت `on_tree_chosen`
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

`select(node)` همهٔ شاخه‌های بالای یک گره را باز می‌کند و مکان‌نما را روی آن می‌گذارد؛ `selected_node` گرهٔ زیر
مکان‌نماست. شاخه وقتی بسته است `[+]` و وقتی باز است `[-]` نشان می‌دهد.

### خواندن فرزندان هنگام درخواست

گره‌ای که به جای فرزندانش یک `loader` گرفته باشد، آن‌ها را نخستین بار که شاخه‌اش باز شود می‌خواند؛ این‌گونه است که
درخت پوشه‌ای با ریشهٔ `/` از خواندن کل دیسک پرهیز می‌کند. یک `probe` بدون خواندن همهٔ فرزندان، برای `[+]` به پرسش
«آیا فرزندی دارد؟» پاسخ می‌دهد؛ بدون آن، گره‌ای که loader دارد تا وقتی باز و خالی یافته نشود `[+]` نشان می‌دهد.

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

برای درختی که خواندن‌هایش ممکن است منتظر بمانند (یک سرور، یک نقطهٔ اتصال مرده)، `load_in_background` و
`probe_in_background` را روی نما تنظیم کنید: خواندن‌ها به یک رشته می‌روند و شاخه تا رسیدن آن‌ها باز و خالی نشان
داده می‌شود. پس از تغییر دادن گره‌ها پشت سر نما (`node.forget()`، `node.set_children(...)`)، `tree.refresh()` را
فراخوانی کنید.

## ویژگی‌ها

| ویژگی | پیش‌فرض | چیست |
|---|---|---|
| `root` | `None` | `TreeNode` بالایی. مقداردهی گرهٔ دیگری آن را از بالا نشان می‌دهد. |
| `collapsible` | `True` | اینکه شاخه‌ها باز و بسته شوند (`[+]`، `[-]`) یا نه؛ اگر خاموش باشد، کل درخت همیشه نمایش داده می‌شود. |
| `type_to_search` | `True` | اینکه تایپ کردن جستجوی سریع را آغاز کند یا نه؛ اگر خاموش باشد، فقط Ctrl+S آن را آغاز می‌کند. |
| `load_in_background` | `False` | اینکه فرزندان گرهٔ بازشده در یک رشته خوانده شوند یا نه. |
| `probe_in_background` | `False` | اینکه probe گرهٔ بازنشده در یک رشته اجرا شود یا نه. |
| `framed`، `cursor`، `page_keys`، `error` | | مانند [ListViewer](list-viewer.md). |

`TreeNode(name, children=None, *, loader=None, probe=None, data=None, expanded=False)` هر چه برنامه به آن بیاویزد را
در `data` نگه می‌دارد؛ `names()` مسیر نام‌ها از ریشه تا خود آن است.

## رویدادها و کلیدها

| کلید | کار آن |
|---|---|
| Up، Down، PgUp، PgDn، Home، End | جابه‌جایی، مانند یک فهرست |
| Right | باز کردن شاخه و رفتن به نخستین فرزندش |
| Left | رفتن به گرهٔ والد |
| Backspace | بستن شاخهٔ والد، با رفتن مکان‌نما روی آن |
| Space، `+`، `-` | باز یا بسته کردن شاخهٔ زیر مکان‌نما |
| `*` | باز کردن همهٔ شاخه‌هایی که از پیش خوانده شده‌اند |
| Enter، دوبار کلیک | فرستادن `ChosenEvent(node)` (`on_chosen`، یا `on_<id>_chosen` روی والد) |
| Ctrl+S، یا تایپ کردن | جستجوی سریع: نام بعدی که این‌گونه آغاز می‌شود؛ `/` به شاخهٔ یافته‌شده می‌رود، Esc آن را پایان می‌دهد |

کلیک روی `[+]` یک ردیف آن را باز می‌کند.

## همچنین ببینید

- [`TreeView` در مرجع کتابخانه](../../../reference/navml/widgets/dialog/tree_view/tree_view.md#treeview)
- [ListViewer](list-viewer.md)، [FileList](file-list.md)
- [کادرهای گفتگو و کنترل‌ها](../09-dialogs-and-controls.md)
