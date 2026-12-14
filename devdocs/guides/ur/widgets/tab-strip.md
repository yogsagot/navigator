<!-- source: 2c764be8188a -->
# TabStrip

ٹیبز کی ایک قطار، ہر دستاویز کا ایک ٹیب، ہر ایک کا اپنا بند کرنے کا نشان: وہ جو ایڈیٹر ونڈو اپنے متن کے اوپر دکھاتی ہے۔ [TabView](tab-view.md) کے برعکس اس کے اپنے کوئی صفحات نہیں ہوتے۔ یہ کیپشن رکھتی ہے اور جو ماؤس نے مانگا اسے ایونٹس کی صورت میں بتاتی ہے؛ جس ونڈو میں یہ رکھی ہو وہ اپنی دستاویزات بدلتی، بند کرتی اور ان کی ترتیب بدلتی ہے۔

![ایک ونڈو جس میں تین ٹیبز کی قطار ہے، دوسرا غیر محفوظ کے طور پر نشان زد](../../en/widgets/shots/tab-strip.svg)

## مارک اپ میں

`items` ایک `TabItem` ٹپل ہے، جو Python سے سیٹ کیا جاتا ہے؛ مارک اپ پٹی کو رکھتا ہے اور اس کے ایونٹس ہینڈل کرتا ہے۔

```nml
from navml.widgets.tab_strip import TabStrip
from navml.widgets.window import Window

#: Several documents, a tab each.
DocumentsWindow(Window):
    title: "Documents"

    TabStrip:
        id: tabs
        x: 1
        y: 1
        height: 1
        anchors:
            right: 1
```

```python
# documents_window.py
from navml.widgets.tab_strip import TabClosing, TabItem, TabMoved, TabSelected
from navml.widgets.window import Window


class DocumentsWindow(Window):
    def show(self, names: list[str]) -> None:
        self.tabs.items = tuple(TabItem(name) for name in names)
        self.tabs.current = 0

    async def on_tabs_tab_selected(self, event: TabSelected) -> bool:
        self.tabs.current = event.index         # the strip only asks; the window decides
        return True

    async def on_tabs_tab_closing(self, event: TabClosing) -> bool:
        items = list(self.tabs.items)
        del items[event.index]
        self.tabs.items = tuple(items)          # a new tuple: a changed one would not count
        self.tabs.current = min(self.tabs.current, len(items) - 1)
        return True

    async def on_tabs_tab_moved(self, event: TabMoved) -> bool:
        items = list(self.tabs.items)
        items.insert(event.new, items.pop(event.old))
        self.tabs.items = tuple(items)
        self.tabs.current = event.new
        return True
```

## Python میں

<!-- shot: 52x7 -->
```python
from navml.widgets.tab_strip import TabItem, TabStrip
from navml.widgets.window import Window


def example() -> Window:
    window = Window(x=1, y=0, width=50, height=6, title="Documents")
    strip = TabStrip(parent=window, x=1, y=1, width=48, height=1)
    strip.items = (
        TabItem("main.py"),
        TabItem("README.md", marked=True, tooltip="Not saved"),
        TabItem("setup.cfg"),
    )
    strip.current = 1
    return window
```

## پراپرٹیز

| پراپرٹی | ڈیفالٹ | یہ کیا ہے |
|---|---|---|
| `items` | `()` | ٹیبز، بائیں سے دائیں، `TabItem` کی صورت میں۔ اسے بدلنے کے لیے ٹپل کو پورا بدلیں۔ |
| `current` | `-1` | موجودہ ٹیب کا انڈیکس؛ کوئی نہ ہو تو `-1`۔ |
| `first` | `0` | نظر آنے والا پہلا ٹیب، اس قطار کے لیے جو اپنی چوڑائی سے لمبی ہو۔ |

ایک `TabItem` میں `caption`، `marked` (غیر محفوظ: نام سے پہلے ایک `☼`) اور `tooltip` ہوتے ہیں۔

حصے: `::tab` (موجودہ پر `:selected`)، `::close`، `::mark`، `::arrow`۔

| میتھڈ | یہ کیا کرتی ہے |
|---|---|
| `reveal(index)` | اسکرول کرتی ہے تاکہ ٹیب *index* نظر آئے |
| `scroll(delta)` | قطار کو *delta* ٹیب آگے سرکاتی ہے |
| `tab_at(x)` | کالم *x* کے نیچے والا ٹیب |

## ایونٹس

| ایونٹ | کب | ہینڈلر |
|---|---|---|
| `TabSelected(index)` | کوئی ٹیب دبایا جائے | `on_tab_selected` |
| `TabClosing(index)` | اس کے `×` پر کلک کیا جائے | `on_tab_closing` |
| `TabMoved(old, new)` | پکڑا ہوا ٹیب کسی پڑوسی کے آدھے سے آگے گھسیٹا جائے | `on_tab_moved` |

دائیں کلک *بند*، *سب بند* اور *دیگر بند* کا مینو کھولتا ہے، جو پٹی سے باہر کی طرف `CloseTab`، `CloseAllTabs` اور `CloseOtherTabs` کمانڈز (`navml.widgets.tab_strip.commands`) مانگتے ہیں: ونڈو انہیں ہینڈل کرتی ہے۔ وہیل اور تیر اس قطار کو اسکرول کرتے ہیں جو چوڑائی سے لمبی ہو۔

## یہ بھی دیکھیں

- [لائبریری حوالہ میں `TabStrip`](../../../reference/navml/widgets/tab_strip/tab_strip.md#tabstrip)
- [TabView](tab-view.md)، [WindowStrip](window-strip.md)، [Window](window.md)
- [ایونٹس، کمانڈز اور کلیدیں](../05-events-commands-keys.md)
