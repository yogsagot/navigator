<!-- source: 52603f794f43 -->
# WindowManagerDialog

*ونڈو > فہرست* (Alt+0): DOS Navigator کا *ونڈو مینیجر*۔ یہ ایک [Desktop](desktop.md) کی ونڈوز، سب سے اوپر والی پہلے، ایک [WindowList](window-list.md) میں دکھاتا ہے؛ OK کرسر کے نیچے والی ونڈو کے ساتھ جواب دیتا ہے، *بند* اس ونڈو کو بند کرتا ہے اور جب تک کوئی ونڈو باقی ہو کھلا رہتا ہے۔

![ونڈو مینیجر تین ونڈوز دکھا رہا ہے](../../en/widgets/shots/window-manager-dialog.svg)

ڈیسک ٹاپ اسے `WindowManager` کمانڈ (Alt+0، Win+0) کے لیے خود کھولتا ہے اور چنی گئی ونڈو کو آگے لاتا ہے، اس لیے ایپلیکیشن کو عموماً کلید کے سوا کچھ درکار نہیں۔

## مارک اپ میں

کوئی دستاویز اس سے ماخوذ ہوتی ہے تاکہ بدل سکے کہ یہ کیا کہتا ہے یا اس کا *مدد* بٹن کون سا مدد کا صفحہ مانگتا ہے؛ ہاتھ سے لکھے گئے نصف میں فہرست `windows` ہے اور بٹن `pick`، `shut`، `abandon` اور `helper`:

```nml
from navml.widgets.window_manager import WindowManagerDialog

#: The Windows Manager, pointing F1 at the application's own page.
AppWindowManager(WindowManagerDialog):
    title: "Windows"
    help_topic: "windows.md"
```

## Python میں

<!-- shot: 74x17 -->
```python
from navml.widgets import Desktop, Window
from navml.widgets.window_manager import WindowManagerDialog


def example() -> WindowManagerDialog:
    desktop = Desktop(width=80, height=23)
    for title in ("Notes", "Log", "Bookmarks"):
        desktop.open(Window(title=title, width=30, height=8))
    return WindowManagerDialog(desktop)
```

اسے کسی بھی ڈائیلاگ باکس کی طرح چلائیں، اس ٹاسک سے جو ہینڈلر شروع کرتا ہے، ہینڈلر کے اندر کبھی await نہ کریں:

```python
from navml.widgets.window_manager import WindowManagerDialog


async def pick_window(app, desktop) -> None:
    chosen = await WindowManagerDialog(desktop).execute(app)
    if chosen is not None:
        desktop.activate(chosen)
```

## پراپرٹیز

| نام | یہ کیا ہے |
|---|---|
| `desktop` | وہ ڈیسک ٹاپ جس کی ونڈوز دکھائی جاتی ہیں؛ کنسٹرکٹر کا آرگیومنٹ۔ |
| `windows` | [WindowList](window-list.md)۔ |
| `refresh()` | ڈیسک ٹاپ کی نظر آنے والی ونڈوز دوبارہ دکھانا، سب سے اوپر والی پہلے۔ |
| `accept()` | کرسر کے نیچے والی ونڈو: ڈائیلاگ باکس کا جواب۔ |
| `close_selected()` | کرسر کے نیچے والی ونڈو بند کرنا، ضرورت ہو تو پہلے پوچھ کر۔ |

یہ 70 ضرب 14 کا [Dialog](dialog.md) ہے، اس کا ہر مستطیل اصل والا۔ جب تک کرسر کے نیچے والی ونڈو `closable` نہ ہو *بند* مدھم رہتا ہے، اور آخری ونڈو بند ہونے پر ڈائیلاگ باکس بند ہو جاتا ہے۔

## کلیدیں

| کلید | یہ کیا کرتی ہے |
|---|---|
| Enter، Alt+K | کرسر کے نیچے والی ونڈو کے ساتھ جواب دینا |
| Alt+L | اس ونڈو کو بند کرنا |
| 1 .. 9 | اس نمبر والی ونڈو کے ساتھ جواب دینا |
| Esc | منسوخ کرنا |
| Alt+H | مدد: ایپلیکیشن کی `Help` کمانڈ |

## یہ بھی دیکھیں

- [لائبریری حوالہ میں `WindowManagerDialog`](../../../reference/navml/widgets/window_manager/window_manager.md#windowmanagerdialog)
- [WindowList](window-list.md)، [Window](window.md)، [Desktop](desktop.md)، [Dialog](dialog.md)
- [ونڈوز اور مینو](../10-windows-and-menus.md)
