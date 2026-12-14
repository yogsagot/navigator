<!-- source: 5b7e60cc24ee -->
# ListViewer

قائمة قابلة للتمرير فيها مؤشر، داخل إطار خاص بها: `TListViewer` في Turbo Vision. ترسم صفوفها بنفسها، فالصف أي قيمة، ولا يكون ويدجت أبدا؛ ويظهر شريط تمرير على الإطار الأيمن حين تصبح القائمة أطول من صفوفها. [TreeView](tree-view.md) و[FileList](file-list.md) و[HistoryList](history-list.md) قوائم من هذا النوع.

![قائمة بأنظمة الألوان في مربع حوار والمؤشر على "nord"](../../en/widgets/shots/list-viewer.svg)

## في الترميز

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.label import Label
from navml.widgets.dialog.list_viewer import ListViewer

#: Pick a colour scheme.
SchemeDialog(Dialog):
    modal_width: 36
    modal_height: 14
    title: "Colour scheme"

    Label:
        x: 2
        y: 2
        width: 20
        text: "~S~chemes"
        link: schemes

    ListViewer:
        id: schemes
        framed: False
        x: 3
        y: 3
        height: 6
        anchors:
            right: 3
        items: ["default", "dark", "norton", "nord", "gruvbox", "paper", "phosphor", "sepia"]
```

في مربع الحوار تكون القائمة بلا إطار خاص بها (`framed: False`)، كما كانت في DOS Navigator: إطار مربع الحوار يكفي، ويأخذ شريط التمرير العمود الأخير. تُعطى `items` و`cursor` قيمة ابتدائية ولا تُربطان أبدا: القائمة تحرّك المؤشر بنفسها، والقائمة تُستبدل ولا تُعدَّل في مكانها حتى يُعدّ ذلك تغييرا (`schemes.items = [*schemes.items, "ember"]`).

## في Python

<!-- shot: 42x16 -->
```python
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.label import Label
from navml.widgets.dialog.list_viewer import ListViewer

SCHEMES = ["default", "dark", "norton", "nord", "gruvbox", "paper", "phosphor", "sepia"]


def example() -> Dialog:
    dialog = Dialog(title="Colour scheme", modal_width=36, modal_height=14)
    schemes = ListViewer(parent=dialog, x=3, y=3, width=30, height=6, framed=False, items=SCHEMES, cursor=3)
    Label(parent=dialog, x=2, y=2, width=20, text="~S~chemes", link=schemes)
    schemes.focus()
    return dialog
```

`selected` هو العنصر الذي تحت المؤشر (`schemes.selected == "nord"`)، أو `None` في قائمة فارغة.

ما يقوله الصف، وتسميات الإطار، ومعنى Enter كلها توابع تُعاد كتابتها:

```python
from typing import Any

from navml.widgets.dialog.list_viewer import ListViewer


class SchemeList(ListViewer):
    def row_text(self, index: int, item: Any) -> str:
        return f" {index + 1}. {item}"       # str(item) by default

    def title_text(self) -> str:
        return "Schemes"                     # written into the top frame

    def footer_text(self) -> str:
        return f"{len(self.items)} schemes"  # written into the bottom frame

    async def choose(self) -> bool:
        """Enter, or a double click on a row: close the dialog with it."""
        self.parent.close(self.selected)
        return True
```

## الخصائص

| الخاصية | القيمة الافتراضية | ما هي |
|---|---|---|
| `items` | `[]` | ما يُسرد. يُعطى قيمة ابتدائية ولا يُربط أبدا؛ استبدله لتغييره. |
| `cursor` | `0` | الصف الذي عليه المؤشر. يُعطى قيمة ابتدائية ولا يُربط أبدا. |
| `scroll` | `0` | أول صف معروض؛ يتبع المؤشر من تلقاء نفسه. |
| `header` | `0` | أسطر تبقى تحت الإطار العلوي، لعناوين الأعمدة. |
| `framed` | `True` | هل ترسم القائمة إطارها الخاص؛ وإن أُطفئ أخذ شريط التمرير العمود الأخير. |
| `tooltips` | `[]` | تلميح لكل عنصر، بترتيب العناصر. |
| `page_keys` | `True` | هل يقلّب PgUp وPgDn صفحات القائمة؛ وإن أُطفئ مرّا إلى الخارج (إلى عرض الألسنة). |
| `error` | `None` | رسالة تُعرض مكان الصفوف. |

لا يظهر صف المؤشر إلا ما دامت لوحة المفاتيح في القائمة.

## المفاتيح

| المفتاح | ما يفعله |
|---|---|
| Up، Down | الصف السابق أو التالي |
| PgUp، PgDn | صفحة إلى الأعلى أو الأسفل |
| Home، End | الصف الأول أو الأخير |
| Enter | `choose()`: لا شيء، حتى يقول صنف فرعي غير ذلك |

النقرة تحرّك المؤشر، والزر المضغوط يسحبه فيمرّر القائمة إذا تجاوز الحواف؛ والنقر المزدوج هو `choose()`؛ وعجلة الفأرة تمرّر ثلاثة صفوف.

## انظر أيضا

- [`ListViewer` في مرجع المكتبة](../../../reference/navml/widgets/dialog/list_viewer/list_viewer.md#listviewer)
- [TreeView](tree-view.md)، [FileList](file-list.md)، [HistoryList](history-list.md)، [ScrollBar](scroll-bar.md)
- [مربعات الحوار وعناصر التحكم](../09-dialogs-and-controls.md)
