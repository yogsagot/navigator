<!-- source: 2c764be8188a -->
# TabStrip

Нэг эгнээ таб, баримт бичиг бүрд нэг, тус бүр өөрийн хаах тэмдэгтэй: засварлагчийн цонх текстийнхээ дээр харуулдаг зүйл. [TabView](tab-view.md)-ээс ялгаатай нь хуудас эзэмшдэггүй. Бичвэрүүдийг агуулж, хулганы хүссэнийг үйл явдлаар хэлдэг; байрласан цонх нь баримт бичгүүдээ сэлгэж, хааж, дарааллыг нь өөрчилнө.

![Гурван табтай цонх, хоёр дахь нь хадгалаагүй гэж тэмдэглэгдсэн](../../en/widgets/shots/tab-strip.svg)

## Тэмдэглэгээнд

`items` бол Python-оос тохируулдаг `TabItem`-уудын tuple; тэмдэглэгээ зурвасыг байрлуулж, үйл явдлуудыг нь боловсруулна.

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

## Python-д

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

## Шинж чанарууд

| Шинж чанар | Анхдагч утга | Юу вэ |
|---|---|---|
| `items` | `()` | Зүүнээс баруун тийш табууд, `TabItem`-ууд байдлаар. Өөрчлөхийн тулд tuple-ийг солино уу. |
| `current` | `-1` | Одоогийн табын индекс; байхгүй бол `-1`. |
| `first` | `0` | Өргөндөө багтахгүй урт эгнээнд харагдаж буй эхний таб. |

`TabItem` бол `caption`, `marked` (хадгалаагүй: нэрийн өмнө `☼`) ба `tooltip`.

Хэсгүүд: `::tab` (одоогийнх дээр `:selected`), `::close`, `::mark`, `::arrow`.

| Метод | Юу хийдэг |
|---|---|
| `reveal(index)` | *index* таб харагдахаар гүйлгэнэ |
| `scroll(delta)` | Эгнээг *delta* табаар шилжүүлнэ |
| `tab_at(x)` | *x* баганын доорх таб |

## Үйл явдлууд

| Үйл явдал | Хэзээ | Боловсруулагч |
|---|---|---|
| `TabSelected(index)` | Таб дарагдсан | `on_tab_selected` |
| `TabClosing(index)` | Түүний `×` дээр дарсан | `on_tab_closing` |
| `TabMoved(old, new)` | Барьсан табыг хөршийнх нь хагасаас цааш чирсэн | `on_tab_moved` |

Баруун товчоор дарахад *Хаах*, *Бүгдийг хаах* ба *Бусдыг хаах* цэс нээгдэх ба тэдгээр нь `CloseTab`, `CloseAllTabs` ба `CloseOtherTabs` (`navml.widgets.tab_strip.commands`) тушаалуудыг зурвасаас гадагш чиглэлд хүснэ: тэдгээрийг цонх боловсруулна. Дугуй ба сумнууд өргөндөө багтахгүй урт эгнээг гүйлгэнэ.

## Мөн үзнэ үү

- [Сангийн лавлах дахь `TabStrip`](../../../reference/navml/widgets/tab_strip/tab_strip.md#tabstrip)
- [TabView](tab-view.md), [WindowStrip](window-strip.md), [Window](window.md)
- [Үйл явдал, тушаал ба товч](../05-events-commands-keys.md)
