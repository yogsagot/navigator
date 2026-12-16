<!-- source: 2c764be8188a -->
# TabStrip

یک ردیف زبانه، یکی برای هر سند، هر کدام با نشانهٔ بستن خودش: آنچه یک پنجرهٔ ویرایشگر بالای متنش نشان می‌دهد. برخلاف یک [TabView](tab-view.md)، هیچ صفحه‌ای از آنِ آن نیست. عنوان‌ها را نگه می‌دارد و آنچه را موس خواسته به صورت رویداد می‌گوید؛ پنجره‌ای که نوار در آن نشسته سندهایش را جابه‌جا می‌کند، می‌بندد و دوباره مرتب می‌کند.

![پنجره‌ای با یک ردیف سه زبانه، دومی با نشانهٔ ذخیره‌نشده](../../en/widgets/shots/tab-strip.svg)

## در نشانه‌گذاری

`items` یک تاپل از `TabItem`هاست که از Python داده می‌شود؛ نشانه‌گذاری نوار را جای می‌دهد و رویدادهایش را می‌گرداند.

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

## در Python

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

## ویژگی‌ها

| ویژگی | پیش‌فرض | چیست |
|---|---|---|
| `items` | `()` | زبانه‌ها، از چپ به راست، به صورت `TabItem`. برای تغییر دادن آن تاپل را جایگزین کنید. |
| `current` | `-1` | نمایهٔ (index) زبانهٔ کنونی؛ `-1` برای هیچ‌کدام. |
| `first` | `0` | نخستین زبانهٔ در دید، برای ردیفی که برای پهنایش زیادی دراز است. |

یک `TabItem` دارای `caption`، `marked` (ذخیره‌نشده: یک `☼` پیش از نام) و `tooltip` است.

بخش‌ها: `::tab` (`:selected` روی زبانهٔ کنونی)، `::close`، `::mark`، `::arrow`.

| متد | کار آن |
|---|---|
| `reveal(index)` | چنان پیمایش می‌کند که زبانهٔ *index* در دید باشد |
| `scroll(delta)` | ردیف را *delta* زبانه جابه‌جا می‌کند |
| `tab_at(x)` | زبانهٔ زیر ستون *x* |

## رویدادها

| رویداد | چه زمانی | گرداننده |
|---|---|---|
| `TabSelected(index)` | یک زبانه فشرده می‌شود | `on_tab_selected` |
| `TabClosing(index)` | روی `×` آن کلیک می‌شود | `on_tab_closing` |
| `TabMoved(old, new)` | زبانه‌ای نگه‌داشته از نیمهٔ یک همسایه گذرانده می‌شود | `on_tab_moved` |

کلیک راست منویی با *بستن*، *بستن همه* و *بستن همه جز این* باز می‌کند، که فرمان‌های `CloseTab`، `CloseAllTabs` و `CloseOtherTabs` (`navml.widgets.tab_strip.commands`) را از نوار به سوی بیرون درخواست می‌کنند: پنجره آن‌ها را می‌گرداند. چرخ موس و پیکان‌ها ردیفی را که برای پهنا زیادی دراز است پیمایش می‌کنند.

## همچنین ببینید

- [`TabStrip` در مرجع کتابخانه](../../../reference/navml/widgets/tab_strip/tab_strip.md#tabstrip)
- [TabView](tab-view.md)، [WindowStrip](window-strip.md)، [Window](window.md)
- [رویدادها، فرمان‌ها و کلیدها](../05-events-commands-keys.md)
