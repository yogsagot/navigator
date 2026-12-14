<!-- source: 2c764be8188a -->
# TabStrip

এক সারি ট্যাব, প্রতিটি একটি ডকুমেন্ট, প্রতিটির নিজস্ব বন্ধ করার চিহ্ন: একটি সম্পাদক উইন্ডো তার লেখার ওপরে যা দেখায়। একটি [TabView](tab-view.md)-এর মতো নয়, এটি কোনো পাতার মালিক নয়। এটি ক্যাপশন ধরে রাখে এবং মাউস যা চাইল তা ইভেন্ট হিসেবে জানায়; যে উইন্ডোতে এটি বসে সেটিই তার ডকুমেন্টগুলো বদলায়, বন্ধ করে ও নতুন ক্রমে সাজায়।

![তিনটি ট্যাবের সারিসহ একটি উইন্ডো, দ্বিতীয়টি অসংরক্ষিত হিসেবে চিহ্নিত](../../en/widgets/shots/tab-strip.svg)

## মার্কআপে

`items` হলো `TabItem`-এর একটি টাপল, Python থেকে সেট করা; মার্কআপ স্ট্রিপটি বসায় এবং তার ইভেন্টগুলো সামলায়।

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

## Python-এ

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

## প্রপার্টি

| প্রপার্টি | ডিফল্ট | বিবরণ |
|---|---|---|
| `items` | `()` | ট্যাবগুলো, বাঁ থেকে ডানে, `TabItem` হিসেবে। বদলাতে টাপলটি বদলে দিন। |
| `current` | `-1` | বর্তমান ট্যাবের সূচক; কোনোটি না থাকলে `-1`। |
| `first` | `0` | দৃশ্যমান প্রথম ট্যাব, প্রস্থের তুলনায় খুব লম্বা সারির জন্য। |

একটি `TabItem` হলো `caption`, `marked` (অসংরক্ষিত: নামের আগে একটি `☼`) ও `tooltip`।

অংশ: `::tab` (বর্তমানটিতে `:selected`), `::close`, `::mark`, `::arrow`।

| মেথড | কাজ |
|---|---|
| `reveal(index)` | এমনভাবে স্ক্রল করে যাতে *index* ট্যাবটি দেখা যায় |
| `scroll(delta)` | সারিটি *delta* ট্যাব সরায় |
| `tab_at(x)` | *x* কলামের নিচের ট্যাব |

## ইভেন্ট

| ইভেন্ট | কখন | হ্যান্ডলার |
|---|---|---|
| `TabSelected(index)` | একটি ট্যাব চাপা হলে | `on_tab_selected` |
| `TabClosing(index)` | এর `×`-এ ক্লিক করা হলে | `on_tab_closing` |
| `TabMoved(old, new)` | ধরে রাখা একটি ট্যাব একটি প্রতিবেশীর অর্ধেক পেরিয়ে টেনে নেওয়া হলে | `on_tab_moved` |

একটি ডান-ক্লিক *বন্ধ*, *সব বন্ধ* ও *এটি ছাড়া সব বন্ধ*-এর একটি মেনু খোলে, যা স্ট্রিপ থেকে বাইরের দিকে `CloseTab`, `CloseAllTabs` ও `CloseOtherTabs` (`navml.widgets.tab_strip.commands`) কমান্ডগুলো চায়: উইন্ডোটি সেগুলো সামলায়। প্রস্থের তুলনায় খুব লম্বা একটি সারি হুইল ও তীরগুলো স্ক্রল করে।

## আরও দেখুন

- [লাইব্রেরি রেফারেন্সে `TabStrip`](../../../reference/navml/widgets/tab_strip/tab_strip.md#tabstrip)
- [TabView](tab-view.md), [WindowStrip](window-strip.md), [Window](window.md)
- [ইভেন্ট, কমান্ড ও কী](../05-events-commands-keys.md)
