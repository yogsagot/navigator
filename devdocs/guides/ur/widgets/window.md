<!-- source: 7ab097e11283 -->
# Window

[Desktop](desktop.md) پر ایک فریم والی ونڈو جسے صارف گھسیٹ سکتا ہے، اس کا سائز بدل سکتا ہے، بڑا کر سکتا ہے اور بند کر سکتا ہے: Turbo Vision کا `TWindow`۔ ونڈوز ایک دوسرے پر چڑھی ہوتی ہیں؛ سب سے اوپر والی فعال ہوتی ہے اور کی بورڈ اسی کے پاس ہوتا ہے۔

![ایک ونڈو جس کا عنوان "Bookmarks" ہے اور جس میں ایک فہرست ہے](../../en/widgets/shots/window.svg)

## مارک اپ میں

```nml
from navml.commands import CloseWindow
from navml.widgets.dialog.list_viewer import ListViewer
from navml.widgets.window import Window

#: A list of bookmarks, in a window of its own.
BookmarkWindow(Window):
    title: "Bookmarks"
    help_topic: "bookmarks.md"
    x = 10
    y = 3
    width = 40
    height = 12
    min_width: 24
    first_focus: list

    keys:
        escape: CloseWindow

    ListViewer:
        id: list
        framed: False
        anchors:
            fill: 1
```

مستطیل حالت (state) ہے: گھسیٹنا، سائز بدلنا اور بڑا کرنا `x`، `y`، `width` اور `height` کو ویلیو دیتے ہیں، اس لیے انہیں `=` سے ابتدائی ویلیوز دیں، کبھی بائنڈنگ نہیں۔

## Python میں

<!-- shot: 50x12 -->
```python
from navml.widgets.dialog.list_viewer import ListViewer
from navml.widgets.window import Window


def example() -> Window:
    window = Window(title="Bookmarks", x=5, y=1, width=40, height=10, min_width=24)
    places = ListViewer(parent=window, framed=False)
    places.pin_edges(left=1, right=1, top=1, bottom=1)   # markup's `anchors: fill: 1`
    places.items = ["/home/user", "/etc", "/var/log", "/srv/backup", "/tmp"]
    window.first_focus = places
    return window
```

ونڈو کسی ڈیسک ٹاپ پر کھول کر دکھائی جاتی ہے، جو اسے نمبر دیتا ہے، سب سے اوپر رکھتا ہے اور کی بورڈ اسے دیتا ہے:

```python
from navml.widgets import Desktop, Window

desktop = Desktop()
notes = desktop.open(Window(title="Notes", x=2, y=1, width=30, height=10))
notes.move_to(4, 2)       # kept on the desktop
notes.resize_to(36, 12)   # kept above min_width and min_height
notes.toggle_zoom()       # fill the desktop, or go back
notes.close()             # off the desktop; the next one is activated
```

## پراپرٹیز

| پراپرٹی | ڈیفالٹ | یہ کیا ہے |
|---|---|---|
| `title` | `""` | اوپر کے کنارے پر درمیان میں دکھایا جاتا ہے۔ |
| `number` | `0` | Win+1 .. Win+9 اور ونڈو پٹی میں اس کی جگہ؛ ڈیسک ٹاپ اسے دیتا ہے۔ |
| `closable` | `True` | آیا `[■]` آئیکن ڈرا کیا جاتا ہے اور اسے بند کرتا ہے۔ |
| `zoomable` | `True` | آیا `[↑]` آئیکن ڈرا کیا جاتا ہے اور عنوان پر ڈبل کلک اسے بڑا کرتا ہے۔ |
| `resizable` | `True` | آیا نیچے دائیں کونا سائز بدلنے کا ہینڈل ہے۔ |
| `tileable` | `True` | آیا *ونڈو > ٹائل* اور *جھرنا* اسے ترتیب دیتے ہیں۔ |
| `min_width`, `min_height` | `16`, `6` | سائز بدلنے سے یہ کم سے کم کتنی بن سکتی ہے۔ |
| `zoomed` | `False` | پورے ڈیسک ٹاپ کو بھر رہی ہے؛ `toggle_zoom()` سے بدلتی ہے، کبھی بائنڈ نہیں کی جاتی۔ |
| `first_focus` | `None` | وہ کنٹرول جس پر کی بورڈ ہر بار جاتا ہے جب یہ فعال ہو۔ |
| `local_menu` | `None` | وہ مینو جو دائیں کلک یا Shift+F10 اس کے اوپر کھولتا ہے؛ دیکھیں [ContextMenu](context-menu.md)۔ |
| `help_topic` | `""` | جب تک یہ فعال ہو، F1 کیا دکھاتا ہے۔ |

جس ونڈو کے پاس کھونے کو کچھ ہو وہ `must_ask()` سے `True` لوٹاتی ہے اور `ask_to_close()` میں پوچھتی ہے؛ بند کرنے کا آئیکن، Ctrl+F4، *سب بند* اور باہر نکلنا انہی سے گزرتے ہیں۔

## کلیدیں

ڈیسک ٹاپ کی کلیدیں فعال ونڈو پر کام کرتی ہیں:

| کلید | یہ کیا کرتی ہے |
|---|---|
| Ctrl+F5 | سائز اور جگہ: تیر ہلاتے ہیں، Shift+تیر سائز بدلتے ہیں، Enter رکھتی ہے، Esc واپس لیتی ہے |
| Alt+Z | بڑا کرتی ہے، یا واپس لاتی ہے |
| F9, Shift+F9 | اگلی یا پچھلی ونڈو |
| Ctrl+F4 | بند کرتی ہے |
| Alt+0 | ونڈوز کی فہرست ([WindowManagerDialog](window-manager-dialog.md)) |
| Alt+Shift+F1 .. F9 | اس نمبر والی ونڈو |

عنوان پر گھسیٹنا اسے ہلاتا ہے، ہینڈل پر گھسیٹنا اس کا سائز بدلتا ہے، `[■]` پر کلک اسے بند کرتا ہے۔

## یہ بھی دیکھیں

- [لائبریری حوالہ میں `Window`](../../../reference/navml/widgets/window/window.md#window)
- [Desktop](desktop.md)، [WindowStrip](window-strip.md)، [WindowManagerDialog](window-manager-dialog.md)
- [ونڈوز اور مینو](../10-windows-and-menus.md)
