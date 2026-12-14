<!-- source: c47ab470ac06 -->
# DockLayout

أبناء ملتصقون بالحواف، وما يبقى في الوسط يُملأ. يقول كل ابن أين بتلميح النمط `dock`، وما سُمكه بـ `basis`. لا يرسم هو نفسه شيئا؛ وهنا يحمل قائمتين وسطرين من النص في مربع حوار.

![مربع حوار فيه سطر ملتصق بالأعلى، وآخر بالأسفل، وقائمة على اليسار، وقائمة تملأ الباقي](../../en/widgets/shots/dock-layout.svg)

## في الترميز

توضع التلميحات في كتلة `style:` الخاصة بالابن. ويقتطع أبناء الحواف شرائطهم مما بقي بترتيب ورودهم، فأول `top` هو الأعلى، و`left` بعده يبدأ تحته.

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.list_viewer import ListViewer
from navml.widgets.dialog.static_text import StaticText
from navml.widgets.layout.dock_layout import DockLayout

#: A browser: folders on the left, their files filling the rest.
BrowseDialog(Dialog):
    modal_width: 50
    modal_height: 15
    title: "Browse"
    buttons: "ok"

    DockLayout:
        x: 2
        y: 2
        width: 46
        height: 8

        StaticText:
            text: "/home/user"
            style:
                dock: top
                basis: 1

        StaticText:
            text: "3 folders, 4 files"
            style:
                dock: bottom
                basis: 1

        ListViewer:
            id: folders
            items: ["bin", "docs", "src"]
            style:
                dock: left
                basis: 14

        ListViewer:
            id: files
            items: ["LICENSE", "Makefile", "README.md", "setup.cfg"]
```

## في Python

تُعطى التلميحات نفسها بـ `merge_style`، على هيئة قاموس أو سلسلة تصريحات:

<!-- shot: 56x17 -->
```python
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.list_viewer import ListViewer
from navml.widgets.dialog.static_text import StaticText
from navml.widgets.layout.dock_layout import DockLayout


def example() -> Dialog:
    dialog = Dialog(title="Browse", buttons="ok", modal_width=50, modal_height=15)
    dock = DockLayout(parent=dialog, x=2, y=2, width=46, height=8)
    path = StaticText(parent=dock, text="/home/user")
    path.merge_style({"dock": "top", "basis": 1})
    count = StaticText(parent=dock, text="3 folders, 4 files")
    count.merge_style("dock: bottom; basis: 1")
    folders = ListViewer(parent=dock, items=["bin", "docs", "src"])
    folders.merge_style({"dock": "left", "basis": 14})
    ListViewer(parent=dock, items=["LICENSE", "Makefile", "README.md", "setup.cfg"])  # fills the rest
    return dialog
```

## التلميحات، تُقرأ من كل ابن

| التلميح | القيمة الافتراضية | ما هو |
|---|---|---|
| `dock` | `fill` | `top` أو `bottom` أو `left` أو `right` أو `fill` أو `none`. |
| `basis` | `0` | سُمك الابن على حافته: صفوف لـ `top` و`bottom`، وأعمدة لـ `left` و`right`. |

- كل ابن `fill` يحصل على المستطيل المتبقي **نفسه**، فإن كانوا عدة أبناء كانوا طبقات، يُرسم اللاحق فوق السابق؛ ويوضعون بعد كل الحواف، أينما وردوا بين الأبناء.
- يترك `none` هندسة الابن كما هي: لشيء يطفو فوق الباقي.
- الابن المخفي لا يحصل على شريط، ويأخذ الآخرون مكانه.

ليس للتخطيط خصائص خاصة به.

## انظر أيضا

- [`DockLayout` في مرجع المكتبة](../../../reference/navml/widgets/layout/dock_layout/dock_layout.md#docklayout)
- [StackLayout](stack-layout.md)، [HorizontalLayout](horizontal-layout.md)، [VerticalLayout](vertical-layout.md)، [GridLayout](grid-layout.md)
- [مربعات الحوار وعناصر التحكم](../09-dialogs-and-controls.md#التخطيطات)
