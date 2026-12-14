<!-- source: 1c0cf3dcafd1 -->
# Desktop

وہ تہہ جس پر ونڈوز رہتی ہیں: Turbo Vision کا `TDeskTop`، اس کے پس منظر کے بغیر۔ یہ ونڈوز کی ترتیب رکھتا ہے (سب سے اوپر والی کے پاس کی بورڈ ہوتا ہے)، انہیں 1 سے 9 تک نمبر دیتا ہے، اور ونڈو کمانڈز چلاتا ہے: بڑا کرنا، اگلی، بند کرنا، ٹائل، جھرنا، فہرست۔ ڈیسک ٹاپ خود کچھ ڈرا نہیں کرتا، اس لیے اس کے پیچھے جو کچھ ہے وہ ونڈوز کے درمیان نظر آتا ہے؛ یہاں وہ DOS Navigator کا ڈیسک ٹاپ پیٹرن ہے۔

![ڈیسک ٹاپ پر ایک دوسرے پر چڑھی دو ونڈوز، دوسری اوپر اور فعال](../../en/widgets/shots/desktop.svg)

## مارک اپ میں

ڈیسک ٹاپ کے چائلڈز کے طور پر بیان کی گئی ونڈوز شروع سے اس پر ہوتی ہیں، ترتیب سے نمبر دی گئی؛ آخری سب سے اوپر ہوتی ہے۔ ان کے مستطیل ایسی حالت ہیں جسے صارف بدلتا ہے، اس لیے وہ `=` سے دیے جاتے ہیں، کبھی بائنڈ نہیں کیے جاتے۔

```nml
from navml.widgets.desktop import Desktop
from navml.widgets.dialog.list_viewer import ListViewer
from navml.widgets.window import Window

#: Two windows to start with.
Workspace(Desktop):
    Window:
        id: folders
        title: "Folders"
        x = 2
        y = 1
        width = 26
        height = 9

        ListViewer:
            items: ["bin", "docs", "src", "tests"]
            framed: False
            anchors:
                fill: 1

    Window:
        id: notes
        title: "Notes"
        x = 18
        y = 4
        width = 34
        height = 10

        ListViewer:
            items: ["Release on Friday", "Answer the mail", "Back up /srv"]
            framed: False
            anchors:
                fill: 1
```

ڈیسک ٹاپ کو وہاں رکھیں جہاں ونڈوز جا سکتی ہیں، عام طور پر مینو بار اور کلیدی پٹی کے درمیان کی پٹی کو بھرتے ہوئے؛ اس کا سائز وہ بائنڈ کرتا ہے جو اسے رکھتا ہے، اور جب یہ سکڑتا ہے تو ہر ونڈو واپس اس پر کھینچ لی جاتی ہے۔

## Python میں

`open()` ایک ونڈو سب سے اوپر شامل کرتا ہے، اسے نمبر دیتا ہے اور کی بورڈ اسے دیتا ہے:

<!-- shot: 56x16 -->
```python
from navml.widgets.desktop import Desktop
from navml.widgets.dialog.list_viewer import ListViewer
from navml.widgets.window import Window


def example() -> Desktop:
    desktop = Desktop(width=56, height=16)
    for title, x, y, items in (("Folders", 2, 1, ["bin", "docs", "src", "tests"]),
                               ("Notes", 18, 4, ["Release on Friday", "Answer the mail", "Back up /srv"])):
        window = Window(title=title, x=x, y=y, width=34 if title == "Notes" else 26, height=10)
        lines = ListViewer(parent=window, items=items, framed=False)
        lines.pin_edges(left=1, top=1, right=1, bottom=1)
        desktop.open(window)
    return desktop
```

پھر، ایپلیکیشن چلتے ہوئے:

```python
from navml.widgets.desktop import Desktop
from navml.widgets.window import Window

desktop = Desktop()
notes = desktop.open(Window(title="Notes", x=2, y=1, width=30, height=10))
log = desktop.open(Window(title="Log", x=10, y=4, width=30, height=10))
desktop.active_window          # log: the last opened is on top
desktop.activate(notes)        # bring it forward, with the control that had its keyboard
desktop.window_numbered(1)     # notes: Win+1, or Alt+Shift+F1
desktop.tile()                 # Window > Tile; also cascade() and close_all()
```

## پراپرٹیز اور میتھڈز

| نام | یہ کیا ہے |
|---|---|
| `active_window` | سب سے اوپر والی ونڈو، جس کے پاس کی بورڈ ہے؛ خالی ڈیسک ٹاپ پر `None`۔ ری ایکٹو۔ |
| `open_windows` | ونڈوز اسی ترتیب میں جس میں وہ آئیں، ایک ٹپل جو کسی کے کھلنے یا بند ہونے پر بدل دیا جاتا ہے۔ ری ایکٹو: انہیں فہرست میں دکھانے کے لیے اس سے بائنڈ کریں۔ |
| `open(window)` | ونڈو کو سب سے اوپر رکھنا، اسے نمبر دینا اور کی بورڈ اسے دینا۔ |
| `activate(window)` | ونڈو کو اوپر لانا اور اسے وہ کنٹرول واپس دینا جس کے پاس آخری بار اس کا کی بورڈ تھا۔ |
| `close_window(window)` | ونڈو ہٹانا؛ اگلی فعال ہو جاتی ہے اور نمبر مل جاتے ہیں۔ |
| `windows()` | ونڈوز، نیچے سے اوپر۔ |
| `window_numbered(n)` | نمبر *n* والی ونڈو، اگر ہو۔ |
| `next_window()`, `previous_window()` | اگلی یا پچھلی ونڈو کو فعال کرنا۔ |
| `tile()`, `cascade()`, `close_all()` | DOS Navigator کے *ونڈو > ٹائل*، *جھرنا* اور *سب بند*۔ |

## ایونٹس اور کلیدیں

| ایونٹ | کب |
|---|---|
| `OpenedEvent` | ایپلیکیشن چلنے کے دوران ایک ونڈو کھولی گئی۔ |
| `EmptiedEvent` | آخری ونڈو بند کی گئی۔ |

| کلید | یہ کیا کرتی ہے |
|---|---|
| Ctrl+F5 | فعال ونڈو کا سائز بدلنا یا اسے ہلانا |
| Alt+Z | فعال ونڈو کو بڑا کرنا |
| F9, Shift+F9 | اگلی یا پچھلی ونڈو |
| Ctrl+F4 | فعال ونڈو بند کرنا |
| Alt+0, Win+0 | ونڈوز کی فہرست |
| Win+1 .. Win+9, Alt+Shift+F1 .. F9 | اس نمبر والی ونڈو |

کلیدیں ڈیسک ٹاپ تک فعال ونڈو کے اپنے چائلڈز کے بعد پہنچتی ہیں، اس لیے ونڈو کوئی کلید اپنے لیے لے سکتی ہے۔

## یہ بھی دیکھیں

- [لائبریری حوالہ میں `Desktop`](../../../reference/navml/widgets/desktop/desktop.md#desktop)
- [Window](window.md)، [WindowList](window-list.md)، [WindowStrip](window-strip.md)، [WindowManagerDialog](window-manager-dialog.md)
- [ونڈوز اور مینو](../10-windows-and-menus.md)
