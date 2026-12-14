<!-- source: ced21dbcbf18 -->
# ScrollBar

ایک پٹی جس کے ہر سرے پر ایک تیر اور ایک تھمب (اسکرول بار کا سرکنے والا حصہ) ہوتا ہے جو دکھاتا ہے کہ کوئی ویو اپنے سے لمبی چیز میں کہاں ہے: Turbo Vision کا `TScrollBar`۔ یہ ماؤس کی سہولت ہے اور کبھی کی بورڈ نہیں لیتی؛ کلیدیں اس کے ساتھ والے ویو کے پاس ہوتی ہیں۔ [ListViewer](list-viewer.md) میں ایک پہلے سے ہوتی ہے؛ یہ صفحہ آپ کے اپنے ویو کے لیے ہے۔

![ایک ڈائیلاگ باکس میں ایک عمودی اور ایک افقی اسکرول بار](../../en/widgets/shots/scroll-bar.svg)

## مارک اپ میں

**اسکرول بار خود حرکت کرنے کے بجائے ایونٹ بھیجتی ہے۔** کلک، گھسیٹنا یا وہیل ایک `ScrollEvent` اٹھاتا ہے جو مانگی گئی ویلیو ساتھ لاتا ہے؛ مالک فیصلہ کرتا ہے، اور `value` سیٹ کر کے بار (اور اس کے ویو) کو حرکت دیتا ہے:

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.scroll_bar import ScrollBar

#: A page of a long text, and the bar beside it.
PageDialog(Dialog):
    modal_width: 40
    modal_height: 12
    title: "Page"

    ScrollBar:
        id: bar
        y: 1
        width: 1
        height: 7
        anchors:
            right: 1
        maximum: 100
        page: 10
        on_scroll: bar.value = event.value
```

بائنڈ کی گئی `value` (`value: parent.top`) عام شکل ہے: تب ہینڈلر اس چیز کو حرکت دیتا ہے جس سے یہ بائنڈ ہے۔

## Python میں

<!-- shot: 44x14 -->
```python
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.scroll_bar import ScrollBar, ScrollEvent


def example() -> Dialog:
    dialog = Dialog(title="Page", modal_width=40, modal_height=12)
    down = ScrollBar(parent=dialog, x=37, y=1, width=1, height=7, maximum=100, value=40, page=10)
    ScrollBar(parent=dialog, x=2, y=5, width=30, height=1, orientation="horizontal", maximum=100, value=75, page=10)

    async def scrolled(event: ScrollEvent) -> bool:
        down.value = event.value      # the owner decides; the bar does not move itself
        return True

    down.on_scroll = scrolled
    return dialog
```

`await bar.scroll_to(value)` کوڈ سے یہی مانگتا ہے: یہ ایونٹ بھیجتا ہے، اور کچھ حرکت نہیں دیتا۔

## پراپرٹیز

| پراپرٹی | ڈیفالٹ | یہ کیا ہے |
|---|---|---|
| `orientation` | `"vertical"` | `vertical` یا `horizontal`۔ |
| `value` | `0` | ویو کہاں سے شروع ہوتا ہے، 0 سے `maximum` تک۔ |
| `maximum` | `0` | سب سے بڑی `value`۔ صفر: اسکرول کرنے کو کچھ نہیں، پورا ٹریک اور کوئی تھمب نہیں۔ |
| `page` | `1` | ٹریک پر کلک کتنا آگے لے جاتا ہے، اور تھمب کتنا لمبا ڈرا ہوتا ہے۔ |
| `step` | `1` | تیر پر کلک کتنا آگے لے جاتا ہے۔ |

| اسٹائل پراپرٹی | ڈیفالٹ | یہ کیا ہے |
|---|---|---|
| `chars` | ٹرمینل کے | تیر، ٹریک اور تھمب کن حروف سے ڈرا ہوتے ہیں۔ |

اس کے حصے `arrow` اور `thumb` ہیں، تاکہ اسٹائل شیٹ انہیں ٹریک سے الگ رنگ دے سکے۔

## ایونٹس اور ماؤس

| ایونٹ | ساتھ کیا لاتا ہے | کب |
|---|---|---|
| `ScrollEvent` (`on_scroll`) | `value`: صارف نے کہاں جانے کو کہا | کلک، تھمب کو گھسیٹنا، وہیل |

- تیر پر دبانے سے `step` جتنا قدم، ٹریک پر `page` جتنا، اور دونوں دبائے گئے حصے پر دبائے رکھنے تک دہراتے رہتے ہیں۔
- تھمب پر دبانے سے اسے گھسیٹا جاتا ہے: بار چھوڑنے تک ماؤس اپنے پاس رکھتی ہے۔
- وہیل ایک نشان پر تین قدم چلتا ہے۔

## یہ بھی دیکھیں

- [لائبریری حوالہ میں `ScrollBar`](../../../reference/navml/widgets/dialog/scroll_bar/scroll_bar.md#scrollbar)
- [ListViewer](list-viewer.md)، [TreeView](tree-view.md)
- [ایونٹس، کمانڈز اور کلیدیں](../05-events-commands-keys.md)
