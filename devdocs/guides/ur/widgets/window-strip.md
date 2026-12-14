<!-- source: f217fd9d443a -->
# WindowStrip

ایک [Desktop](desktop.md) کی ونڈوز ایک لائن پر، نمبر کے حساب سے، سب سے اوپر والی نشان زد؛ کسی پر کلک اسے آگے لاتا ہے اور وہیل ان میں سے ایک ایک کر کے گزرتا ہے۔ Navigator اسے اپنے مینو بار کے دائیں سرے پر رکھتا ہے۔ جب تک دو سے کم ونڈوز ہوں یہ کچھ ڈرا نہیں کرتی، کیونکہ ایک ونڈو کبھی نظروں سے اوجھل نہیں ہوتی۔

![تین ونڈوز کے اوپر ایک مینو بار، جس کے دائیں سرے پر ونڈو پٹی ہے](../../en/widgets/shots/window-strip.svg)

## مارک اپ میں

```nml
from navml.widgets.desktop import Desktop
from navml.widgets.menu.menu_bar import MenuBar
from navml.widgets.window_strip import WindowStrip

#: A menu bar over a desktop, the windows listed at the bar's right end.
Screen:
    Desktop:
        id: desktop
        y: 1
        anchors:
            left: 0
            right: 0
            bottom: 0

    MenuBar:
        id: menu
        y: 0
        height: 1
        anchors:
            left: 0
            right: 0

    WindowStrip:
        desktop: desktop
        labels: True
        align: "right"
        y: 0
        height: 1
        anchors:
            left: 10
            right: 1
```

پٹی بار کے بعد آتی ہے تاکہ اس کے اوپر ڈرا ہو۔

## Python میں

<!-- shot: 60x12 -->
```python
from navkit.widget import Widget
from navml.widgets import Desktop, Window
from navml.widgets.menu.menu_bar import MenuBar
from navml.widgets.window_strip import WindowStrip


def example() -> Widget:
    screen = Widget()
    desktop = Desktop(parent=screen)
    desktop.pin_rect(0, 1, 60, 11)
    for k, title in enumerate(("Notes", "Log", "Bookmarks")):
        desktop.open(Window(title=title, x=2 + 6 * k, y=1 + 2 * k, width=30, height=6))
    bar = MenuBar(parent=screen)
    bar.pin_rect(0, 0, 60, 1)
    bar.add_submenu("~F~ile")
    # Bound, not assigned: a plain parent lays an assigned rectangle out to its own size.
    strip = WindowStrip(parent=screen)
    strip.pin_rect(10, 0, 49, 1)
    strip.desktop = desktop
    strip.labels = True
    strip.align = "right"
    return screen
```

## پراپرٹیز

| پراپرٹی | ڈیفالٹ | یہ کیا ہے |
|---|---|---|
| `desktop` | `None` | وہ ڈیسک ٹاپ جس کی ونڈوز فہرست میں ہیں۔ |
| `labels` | `False` | آیا چِپ اپنے نمبر کے بعد ونڈو کا `short_name()` دکھاتی ہے۔ |
| `align` | `"left"` | چِپس اپنی چوڑائی کے کس سرے سے لگی رہتی ہیں: `"left"` یا `"right"`۔ |

چوڑائی کے لیے بہت لمبے نام برابر کاٹے جاتے ہیں، صرف نمبروں تک؛ جو پھر بھی نہ سمائے وہ آخر میں `+3` کی طرح گنا جاتا ہے۔ چِپ کا ٹول ٹپ اس کی ونڈو کا پورا نام اور وہ کلید ہے جو اسے آگے لاتی ہے۔

اسٹائل شیٹ کے لیے اس کے حصے: `WindowStrip::chip` اور `WindowStrip::number`، ہر ایک سب سے اوپر والی ونڈو کے لیے `:selected` کے ساتھ۔

## ایونٹس اور کلیدیں

یہ کوئی کلید نہیں لیتی۔ کسی چِپ پر کلک اس ونڈو کو فعال کرتا ہے؛ پٹی پر وہیل اگلے یا پچھلے نمبر کو آگے لاتا ہے، آخری سے گھوم کر پہلے پر۔

## یہ بھی دیکھیں

- [لائبریری حوالہ میں `WindowStrip`](../../../reference/navml/widgets/window_strip/window_strip.md#windowstrip)
- [Desktop](desktop.md)، [Window](window.md)، [WindowList](window-list.md)
- [ونڈوز اور مینو](../10-windows-and-menus.md)
