<!-- source: e94529c5565f -->
# TreeView

نام والے نوڈز کا ایک درخت جس کی شاخیں کھلتی اور بند ہوتی ہیں: DOS Navigator کا `TTreeView`۔ یہ ایک [ListViewer](list-viewer.md) ہے جس کی قطاریں نظر آنے والے نوڈز ہیں، اس لیے اس کے پاس فہرست کا فریم، کرسر، اسکرول بار اور وہیل ہیں؛ نوڈز سادہ `TreeNode` آبجیکٹس ہیں، کبھی ویجٹ نہیں، اور کوئی شاخ پہلی بار کھلنے پر اپنے چائلڈز پڑھ سکتی ہے۔

![ایک پروجیکٹ کی ڈائریکٹریوں کا درخت، "widgets" کھلی ہوئی اور کرسر "dialog" پر](../../en/widgets/shots/tree-view.svg)

## مارک اپ میں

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

درخت خود Python سے دیا جاتا ہے: مارک اپ میں `root` کا مطلب دستاویز کا روٹ ہے، اس لیے کوئی لائن اس پراپرٹی کا نام نہیں لے سکتی۔ اسے ہاتھ سے لکھے گئے نصف میں `super().__init__()` کے بعد دیں، یا جو ڈائیلاگ باکس کھولتا ہے وہاں سے (`dialog.tree.root = TreeNode(...)`)۔ کسی نوڈ پر Enter `ChosenEvent` بھیجتا ہے، جو Python والے نصف تک `on_tree_chosen` کے طور پر پہنچتا ہے:

```python
from navml.widgets.dialog.tree_view import ChosenEvent


class FolderDialog:  # the hand-written half of the document above
    async def on_tree_chosen(self, event: ChosenEvent) -> bool:
        self.close("/".join(event.node.names()))
        return True
```

## Python میں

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

`select(node)` کسی نوڈ کے اوپر کی ہر شاخ کھولتا ہے اور کرسر اس پر رکھتا ہے؛ `selected_node` کرسر کے نیچے والا نوڈ ہے۔ شاخ بند ہونے پر `[+]` اور کھلی ہونے پر `[-]` دکھاتی ہے۔

### مانگے جانے پر چائلڈز پڑھنا

جس نوڈ کو اس کے چائلڈز کے بجائے ایک `loader` دیا گیا ہو وہ انہیں اپنی شاخ پہلی بار کھلنے پر پڑھتا ہے، اور اسی طرح `/` سے شروع ہونے والا ڈائریکٹری درخت پوری ڈسک پڑھنے سے بچتا ہے۔ ایک `probe` سب کو پڑھے بغیر `[+]` کے لیے "کیا اس میں کچھ ہے؟" کا جواب دیتا ہے؛ اس کے بغیر loader والا نوڈ تب تک `[+]` دکھاتا ہے جب تک اسے کھولا اور خالی نہ پایا جائے۔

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

ایسے درخت کے لیے جس کی ریڈنگ رک سکتی ہو (سرور، مردہ ماؤنٹ)، ویو پر `load_in_background` اور `probe_in_background` سیٹ کریں: ریڈنگ تھریڈ پر جاتی ہے، اور جب تک وہ مکمل نہ ہو شاخ کھلی اور خالی دکھتی ہے۔ ویو کی بے خبری میں نوڈز بدلنے کے بعد (`node.forget()`، `node.set_children(...)`)، `tree.refresh()` کال کریں۔

## پراپرٹیز

| پراپرٹی | ڈیفالٹ | یہ کیا ہے |
|---|---|---|
| `root` | `None` | سب سے اوپر والا `TreeNode`۔ دوسرا اسائن کرنے سے وہ اوپر سے دکھایا جاتا ہے۔ |
| `collapsible` | `True` | آیا شاخیں کھلتی اور بند ہوتی ہیں (`[+]`، `[-]`)؛ بند ہو تو پورا درخت ہمیشہ دکھایا جاتا ہے۔ |
| `type_to_search` | `True` | آیا ٹائپ کرنا فوری تلاش شروع کرتا ہے؛ بند ہو تو صرف Ctrl+S کرتی ہے۔ |
| `load_in_background` | `False` | آیا کھولے گئے نوڈ کے چائلڈز تھریڈ پر پڑھے جاتے ہیں۔ |
| `probe_in_background` | `False` | آیا نہ کھولے گئے نوڈ کا probe تھریڈ پر چلتا ہے۔ |
| `framed`, `cursor`, `page_keys`, `error` | | جیسے [ListViewer](list-viewer.md) کی۔ |

`TreeNode(name, children=None, *, loader=None, probe=None, data=None, expanded=False)` پروگرام اس پر جو کچھ لٹکائے اسے `data` میں رکھتا ہے؛ `names()` روٹ سے اس تک ناموں کا راستہ ہے۔

## ایونٹس اور کلیدیں

| کلید | یہ کیا کرتی ہے |
|---|---|
| Up, Down, PgUp, PgDn, Home, End | حرکت، جیسے فہرست میں |
| Right | شاخ کھولنا اور اس کے پہلے چائلڈ پر جانا |
| Left | پیرنٹ نوڈ پر جانا |
| Backspace | پیرنٹ کی شاخ بند کرنا، کرسر اس پر |
| Space, `+`, `-` | کرسر کے نیچے والی شاخ کھولنا یا بند کرنا |
| `*` | پہلے سے پڑھی گئی ہر شاخ کھولنا |
| Enter، ڈبل کلک | `ChosenEvent(node)` بھیجنا (`on_chosen`، یا پیرنٹ پر `on_<id>_chosen`) |
| Ctrl+S، یا ٹائپ کرنا | فوری تلاش: اگلا نام جو اسی طرح شروع ہو؛ `/` ملنے والی شاخ کے اندر جاتا ہے، Esc اسے ختم کرتا ہے |

کسی قطار کے `[+]` پر کلک اسے کھولتا ہے۔

## یہ بھی دیکھیں

- [لائبریری حوالہ میں `TreeView`](../../../reference/navml/widgets/dialog/tree_view/tree_view.md#treeview)
- [ListViewer](list-viewer.md)، [FileList](file-list.md)
- [ڈائیلاگ باکس اور کنٹرول](../09-dialogs-and-controls.md)
