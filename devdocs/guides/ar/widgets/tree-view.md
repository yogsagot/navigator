<!-- source: e94529c5565f -->
# TreeView

شجرة من العُقد المسماة، فروعها تُفتح وتُغلق: `TTreeView` في DOS Navigator. وهو [ListViewer](list-viewer.md) صفوفه هي العُقد المعروضة، فله إطار القائمة ومؤشرها وشريط تمريرها وعجلتها؛ والعُقد كائنات `TreeNode` عادية، وليست ويدجتات أبدا، ويستطيع الفرع أن يقرأ أبناءه في أول مرة يُفتح فيها.

![شجرة مجلدات مشروع، "widgets" مفتوح والمؤشر على "dialog"](../../en/widgets/shots/tree-view.svg)

## في الترميز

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

الشجرة نفسها تُسلَّم من Python: `root` في الترميز يعني جذر المستند، فلا يستطيع سطر أن يسمّي الخاصية. أعطها في النصف المكتوب يدويا، بعد `super().__init__()`، أو ممن يفتح مربع الحوار (`dialog.tree.root = TreeNode(...)`). وEnter على عقدة يرسل `ChosenEvent`، الذي يصل إلى نصف Python على أنه `on_tree_chosen`:

```python
from navml.widgets.dialog.tree_view import ChosenEvent


class FolderDialog:  # the hand-written half of the document above
    async def on_tree_chosen(self, event: ChosenEvent) -> bool:
        self.close("/".join(event.node.names()))
        return True
```

## في Python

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

`select(node)` يفتح كل فرع فوق العقدة ويضع المؤشر عليها؛ و`selected_node` هي العقدة التي تحت المؤشر. والفرع يعرض `[+]` وهو مغلق و`[-]` وهو مفتوح.

### قراءة الأبناء عند الطلب

العقدة التي أُعطيت `loader` بدلا من أبنائها تقرؤهم في أول مرة يُفتح فيها فرعها، وهكذا تتجنب شجرة مجلدات جذرها `/` قراءة القرص كله. و`probe` يجيب عن سؤال "هل لها أي أبناء؟" لأجل `[+]` دون قراءتهم كلهم؛ ومن دونه تعرض العقدة ذات المُحمِّل `[+]` حتى تُفتح فيتبيّن أنها فارغة.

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

لشجرة قد تنتظر قراءاتها (خادم، نقطة تركيب ميتة)، اضبط `load_in_background` و`probe_in_background` على العرض: تذهب القراءات إلى خيط، ويظهر الفرع مفتوحا وفارغا حتى تصل. وبعد تغيير العُقد من وراء ظهر العرض (`node.forget()`، `node.set_children(...)`)، استدعِ `tree.refresh()`.

## الخصائص

| الخاصية | القيمة الافتراضية | ما هي |
|---|---|---|
| `root` | `None` | الـ`TreeNode` العليا. وإسناد غيرها يعرضها من الأعلى. |
| `collapsible` | `True` | هل تُفتح الفروع وتُغلق (`[+]`، `[-]`)؛ وإن أُطفئ عُرضت الشجرة كلها دائما. |
| `type_to_search` | `True` | هل تبدأ الكتابة البحث السريع؛ وإن أُطفئ لم يبدأه إلا Ctrl+S. |
| `load_in_background` | `False` | هل يُقرأ أبناء العقدة المفتوحة في خيط. |
| `probe_in_background` | `False` | هل يعمل probe العقدة غير المفتوحة في خيط. |
| `framed`، `cursor`، `page_keys`، `error` | | كما في [ListViewer](list-viewer.md). |

`TreeNode(name, children=None, *, loader=None, probe=None, data=None, expanded=False)` يحفظ ما يعلّقه البرنامج عليه في `data`؛ و`names()` مسار الأسماء من الجذر نزولا إليها.

## الأحداث والمفاتيح

| المفتاح | ما يفعله |
|---|---|
| Up، Down، PgUp، PgDn، Home، End | التحرك، كما في القائمة |
| Right | فتح الفرع والانتقال إلى أول أبنائه |
| Left | الانتقال إلى العقدة الأب |
| Backspace | إغلاق فرع الأب، والمؤشر عليه |
| Space، `+`، `-` | فتح الفرع الذي تحت المؤشر أو إغلاقه |
| `*` | فتح كل فرع قُرئ من قبل |
| Enter، نقر مزدوج | إرسال `ChosenEvent(node)` (`on_chosen`، أو `on_<id>_chosen` على الأب) |
| Ctrl+S، أو الكتابة | البحث السريع: الاسم التالي الذي يبدأ هكذا؛ و`/` يدخل الفرع المطابق، وEsc ينهيه |

النقر على `[+]` في صف يفتحه.

## انظر أيضا

- [`TreeView` في مرجع المكتبة](../../../reference/navml/widgets/dialog/tree_view/tree_view.md#treeview)
- [ListViewer](list-viewer.md)، [FileList](file-list.md)
- [مربعات الحوار وعناصر التحكم](../09-dialogs-and-controls.md)
