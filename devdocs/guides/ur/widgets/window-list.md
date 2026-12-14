<!-- source: 4d80a046ef86 -->
# WindowList

ایک فہرست جس کی قطاریں ونڈوز ہیں: DOS Navigator کا `TWindowList`، [ونڈو مینیجر](window-manager-dialog.md) کے اندر والی فہرست۔ ہر قطار ونڈو کا نمبر اور اس کا `list_name()` ہے؛ کرسر اس ونڈو پر ہوتا ہے جس پر کارروائی کرنی ہو، اس لیے ساتھ ساتھ کوئی متوازی فہرست نہیں رکھی جاتی۔

![ایک ڈائیلاگ باکس میں تین ونڈوز کی فہرست، ہر ایک اپنے نمبر کے ساتھ](../../en/widgets/shots/window-list.svg)

## مارک اپ میں

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.window_list import WindowList

#: Pick one of the open windows.
PickWindowDialog(Dialog):
    modal_width: 40
    modal_height: 12
    title: "Go to window"

    WindowList:
        id: windows
        x: 2
        y: 2
        height: 5
        anchors:
            right: 2
        on_chosen: root.close(event.node)
```

فہرست Python سے بھری جاتی ہے: `dialog.windows.show(desktop.windows())`۔

## Python میں

<!-- shot: 46x14 -->
```python
from navml.widgets import Desktop, Window
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.window_list import WindowList


def example() -> Dialog:
    desktop = Desktop(width=80, height=23)
    for title in ("Notes", "Log", "Bookmarks"):
        desktop.open(Window(title=title, width=30, height=8))
    dialog = Dialog(title="Go to window", modal_width=40, modal_height=12)
    windows = WindowList(parent=dialog, x=2, y=2, width=36, height=5)
    windows.show(list(reversed(desktop.windows())))   # top first
    return dialog
```

`show(windows)` انہیں فہرست میں دکھاتا ہے، اور ہر نئی ونڈو سے اس کا `list_name()` ایک بار پوچھتا ہے؛ جس ونڈو کا نام خالی ہو وہ چھوڑ دی جاتی ہے۔ `selected` کرسر کے نیچے والی ونڈو ہے۔

## پراپرٹیز

`WindowList` ایک [ListViewer](list-viewer.md) ہے؛ اس کے `items` ونڈوز ہیں۔

| پراپرٹی | ڈیفالٹ | یہ کیا ہے |
|---|---|---|
| `items` | `[]` | فہرست میں دکھائی گئی ونڈوز؛ `show()` کے ذریعے سیٹ کی جاتی ہیں۔ |
| `cursor` | `0` | وہ قطار جس پر کرسر ہے۔ |
| `selected` | | کرسر کے نیچے والی ونڈو، یا None۔ |

## ایونٹس اور کلیدیں

| کلید | یہ کیا کرتی ہے |
|---|---|
| Up, Down, PgUp, PgDn, Home, End | کرسر ہلاتی ہیں |
| Enter، ڈبل کلک | `ChosenEvent` بھیجتے ہیں، جس کا `node` وہ ونڈو ہے |
| 1 .. 9 | اس نمبر والی ونڈو براہ راست چنتی ہیں |

## یہ بھی دیکھیں

- [لائبریری حوالہ میں `WindowList`](../../../reference/navml/widgets/window_list/window_list.md#windowlist)
- [WindowManagerDialog](window-manager-dialog.md)، [ListViewer](list-viewer.md)، [Window](window.md)
- [ونڈوز اور مینو](../10-windows-and-menus.md)
