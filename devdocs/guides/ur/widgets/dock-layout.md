<!-- source: c47ab470ac06 -->
# DockLayout

چائلڈز کناروں سے جڑے ہوئے، اور درمیان میں جو بچے وہ بھرا ہوا۔ ہر چائلڈ اپنے `dock` اسٹائل ہنٹ سے بتاتا ہے کہ کہاں، اور اپنے `basis` سے کتنا موٹا۔ یہ خود کچھ ڈرا نہیں کرتا؛ یہاں یہ ایک ڈائیلاگ باکس میں دو فہرستیں اور متن کی دو لائنیں رکھتا ہے۔

![ایک ڈائیلاگ باکس جس میں ایک لائن اوپر جڑی ہے، ایک نیچے، ایک فہرست بائیں طرف اور ایک فہرست باقی جگہ بھرتی ہے](../../en/widgets/shots/dock-layout.svg)

## مارک اپ میں

ہنٹس چائلڈ کے `style:` بلاک میں جاتے ہیں۔ کناروں والے چائلڈز اپنی پٹیاں باقی بچی جگہ سے اسی ترتیب میں کاٹتے ہیں جس میں وہ آتے ہیں، اس لیے پہلا `top` سب سے اوپر ہوتا ہے اور اس کے بعد آنے والا `left` اس کے نیچے سے شروع ہوتا ہے۔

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

## Python میں

یہی ہنٹس `merge_style` کے ساتھ دیے جاتے ہیں، ایک میپنگ یا ڈیکلیریشن اسٹرنگ کی صورت میں:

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

## ہنٹس، ہر چائلڈ سے پڑھے گئے

| ہنٹ | ڈیفالٹ | یہ کیا ہے |
|---|---|---|
| `dock` | `fill` | `top`، `bottom`، `left`، `right`، `fill` یا `none`۔ |
| `basis` | `0` | اپنے کنارے کے ساتھ چائلڈ کی موٹائی: `top` اور `bottom` کے لیے قطاریں، `left` اور `right` کے لیے کالم۔ |

- ہر `fill` چائلڈ کو باقی بچا **وہی** مستطیل ملتا ہے، اس لیے ان میں سے کئی پرتیں ہوتے ہیں، بعد والا پہلے والے کے اوپر ڈرا ہوتا ہے؛ انہیں ہر کنارے کے بعد رکھا جاتا ہے، چاہے وہ چائلڈز میں کہیں بھی آئیں۔
- `none` چائلڈ کی جیومیٹری کو جوں کا توں چھوڑ دیتا ہے: باقی سب کے اوپر تیرنے والی کسی چیز کے لیے۔
- چھپے ہوئے چائلڈ کو کوئی پٹی نہیں ملتی، اور دوسرے اس کی جگہ لے لیتے ہیں۔

لے آؤٹ کی اپنی کوئی پراپرٹیز نہیں ہیں۔

## یہ بھی دیکھیں

- [لائبریری حوالہ میں `DockLayout`](../../../reference/navml/widgets/layout/dock_layout/dock_layout.md#docklayout)
- [StackLayout](stack-layout.md)، [HorizontalLayout](horizontal-layout.md)، [VerticalLayout](vertical-layout.md)، [GridLayout](grid-layout.md)
- [ڈائیلاگ باکس اور کنٹرول](../09-dialogs-and-controls.md#لے-آؤٹ)
