<!-- source: 5b7e60cc24ee -->
# ListViewer

کرسر والی ایک اسکرول ہونے والی فہرست، اپنے ہی فریم کے اندر: Turbo Vision کا `TListViewer`۔ یہ اپنی قطاریں خود ڈرا کرتی ہے، اس لیے قطار کوئی بھی ویلیو ہو سکتی ہے، کبھی ویجٹ نہیں؛ جب فہرست اپنی قطاروں سے لمبی ہو جائے تو دائیں فریم پر اسکرول بار ظاہر ہوتی ہے۔ [TreeView](tree-view.md)، [FileList](file-list.md) اور [HistoryList](history-list.md) اسی قسم کی فہرستیں ہیں۔

![ایک ڈائیلاگ باکس میں رنگ اسکیموں کی فہرست، کرسر "nord" پر](../../en/widgets/shots/list-viewer.svg)

## مارک اپ میں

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

ڈائیلاگ باکس میں فہرست اپنے فریم کے بغیر ہوتی ہے (`framed: False`)، جیسے DOS Navigator کی ہوتی تھی: ڈائیلاگ باکس کا فریم کافی ہے، اور اسکرول بار آخری کالم لے لیتی ہے۔ `items` اور `cursor` کو ابتدائی ویلیو دی جاتی ہے، کبھی بائنڈ نہیں کیے جاتے: فہرست کرسر کو خود حرکت دیتی ہے، اور بدلی ہوئی شمار ہونے کے لیے فہرست کو اپنی جگہ پر بدلا نہیں جاتا بلکہ اس کی جگہ نئی فہرست دی جاتی ہے (`schemes.items = [*schemes.items, "ember"]`)۔

## Python میں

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

`selected` کرسر کے نیچے والا آئٹم ہے (`schemes.selected == "nord"`)، یا خالی فہرست میں `None`۔

قطار کیا کہتی ہے، فریم کے کیپشن کیا ہیں اور Enter کا کیا مطلب ہے، یہ اوور رائیڈ کرنے کے میتھڈز ہیں:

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

## پراپرٹیز

| پراپرٹی | ڈیفالٹ | یہ کیا ہے |
|---|---|---|
| `items` | `[]` | جو دکھایا جاتا ہے۔ ابتدائی ویلیو دی جاتی ہے، کبھی بائنڈ نہیں کی جاتی؛ بدلنے کے لیے اس کی جگہ نئی فہرست دیں۔ |
| `cursor` | `0` | وہ قطار جس پر کرسر ہے۔ ابتدائی ویلیو دی جاتی ہے، کبھی بائنڈ نہیں کی جاتی۔ |
| `scroll` | `0` | دکھائی جانے والی پہلی قطار؛ یہ خود بخود کرسر کے پیچھے چلتی ہے۔ |
| `header` | `0` | اوپری فریم کے نیچے رکھی گئی لائنیں، کالموں کی سرخیوں کے لیے۔ |
| `framed` | `True` | کیا فہرست اپنا فریم خود ڈرا کرتی ہے؛ بند ہو تو اسکرول بار آخری کالم لے لیتی ہے۔ |
| `tooltips` | `[]` | ہر آئٹم کا ایک ٹول ٹپ، آئٹمز کی ترتیب میں۔ |
| `page_keys` | `True` | کیا PgUp اور PgDn فہرست کو صفحہ بہ صفحہ چلاتی ہیں؛ بند ہو تو وہ باہر کی طرف آگے چلی جاتی ہیں (کسی ٹیب ویو کو)۔ |
| `error` | `None` | قطاروں کی جگہ دکھایا جانے والا پیغام۔ |

کرسر والی قطار صرف تب دکھائی دیتی ہے جب فہرست کے پاس کی بورڈ ہو۔

## کلیدیں

| کلید | یہ کیا کرتی ہے |
|---|---|
| Up، Down | پچھلی یا اگلی قطار |
| PgUp، PgDn | ایک صفحہ اوپر یا نیچے |
| Home، End | پہلی یا آخری قطار |
| Enter | `choose()`: کچھ نہیں، جب تک کوئی سب کلاس نہ بتائے |

کلک کرسر کو حرکت دیتا ہے اور دبا ہوا بٹن اسے گھسیٹتا ہے، کناروں سے آگے اسکرول کرتے ہوئے؛ ڈبل کلک `choose()` ہے؛ ماؤس کا پہیہ تین قطاریں اسکرول کرتا ہے۔

## یہ بھی دیکھیں

- [لائبریری حوالہ میں `ListViewer`](../../../reference/navml/widgets/dialog/list_viewer/list_viewer.md#listviewer)
- [TreeView](tree-view.md)، [FileList](file-list.md)، [HistoryList](history-list.md)، [ScrollBar](scroll-bar.md)
- [ڈائیلاگ باکس اور کنٹرول](../09-dialogs-and-controls.md)
