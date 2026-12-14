<!-- source: 2c764be8188a -->
# TabStrip

صف من الألسنة، لكل مستند لسان، ولكل لسان علامة إغلاق خاصة به: ما تعرضه نافذة المحرر فوق نصها. وخلافا لـ [TabView](tab-view.md) لا يملك صفحات. يحمل العناوين ويقول ما طلبته الفأرة على هيئة أحداث؛ والنافذة التي يقع فيها هي التي تبدّل مستنداتها وتغلقها وتعيد ترتيبها.

![نافذة فيها صف من ثلاثة ألسنة، الثاني معلَّم بأنه غير محفوظ](../../en/widgets/shots/tab-strip.svg)

## في الترميز

`items` صف (tuple) من عناصر `TabItem`، يُضبط من Python؛ والترميز يضع الشريط ويعالج أحداثه.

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

## في Python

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

## الخصائص

| الخاصية | القيمة الافتراضية | ما هي |
|---|---|---|
| `items` | `()` | الألسنة، من اليسار إلى اليمين، عناصرَ `TabItem`. استبدل الصف (tuple) لتغييره. |
| `current` | `-1` | فهرس اللسان الحالي؛ و`-1` لا شيء. |
| `first` | `0` | أول لسان ظاهر، لصف أطول من عرضه. |

`TabItem` هو `caption`، و`marked` (غير محفوظ: `☼` قبل الاسم)، و`tooltip`.

الأجزاء: `::tab` (و`:selected` على الحالي)، `::close`، `::mark`، `::arrow`.

| التابع | ما يفعله |
|---|---|
| `reveal(index)` | يمرّر حتى يظهر اللسان *index* |
| `scroll(delta)` | يحرّك الصف *delta* لسانا |
| `tab_at(x)` | اللسان تحت العمود *x* |

## الأحداث

| الحدث | متى | المعالج |
|---|---|---|
| `TabSelected(index)` | يُضغط لسان | `on_tab_selected` |
| `TabClosing(index)` | يُنقر `×` الخاص به | `on_tab_closing` |
| `TabMoved(old, new)` | يُسحب لسان ممسوك إلى ما بعد نصف جاره | `on_tab_moved` |

النقر بالزر الأيمن يفتح قائمة فيها *إغلاق* و*إغلاق الكل* و*إغلاق ما عدا هذا*، تطلب الأوامر `CloseTab` و`CloseAllTabs` و`CloseOtherTabs` (`navml.widgets.tab_strip.commands`) من الشريط إلى الخارج: والنافذة تعالجها. والعجلة والأسهم تمرّر صفا أطول من العرض.

## انظر أيضا

- [`TabStrip` في مرجع المكتبة](../../../reference/navml/widgets/tab_strip/tab_strip.md#tabstrip)
- [TabView](tab-view.md)، [WindowStrip](window-strip.md)، [Window](window.md)
- [الأحداث والأوامر والمفاتيح](../05-events-commands-keys.md)
