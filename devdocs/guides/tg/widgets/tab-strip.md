<!-- source: 2c764be8188a -->
# TabStrip

Қатори варақаҳо, ҳар кадом барои як ҳуҷҷат ва бо аломати пӯшидани худ: он чи тирезаи муҳаррир дар болои матнаш нишон
медиҳад. Баръакси [TabView](tab-view.md), он соҳиби ягон саҳифа нест. Он навиштаҷотро нигоҳ медорад ва он чиро, ки муш
хост, ҳамчун ҳодисаҳо хабар медиҳад; тирезае, ки навор дар он ҷой дорад, ҳуҷҷатҳояшро иваз мекунад, мепӯшад ва
тартибашонро дигар мекунад.

![Тиреза бо қатори се варақа, дуюмӣ ҳамчун захиранашуда ишорашуда](../../en/widgets/shots/tab-strip.svg)

## Дар нишонагузорӣ

`items` кортежи `TabItem`-ҳост, ки аз Python таъин мешавад; нишонагузорӣ наворро ҷойгир мекунад ва ҳодисаҳои онро
коркард мекунад.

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

## Дар Python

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

## Хосиятҳо

| Хосият | Пешфарз | Чист |
|---|---|---|
| `items` | `()` | Варақаҳо, аз чап ба рост, ҳамчун `TabItem`-ҳо. Барои тағйир додан кортежро иваз кунед. |
| `current` | `-1` | Индекси варақаи ҷорӣ; `-1` агар ҳеҷ кадом набошад. |
| `first` | `0` | Варақаи аввалини намоён, барои қаторе, ки барои паҳнояш хеле дароз аст. |

`TabItem` иборат аз `caption`, `marked` (захиранашуда: `☼` пеш аз ном) ва `tooltip` аст.

Қисмҳо: `::tab` (`:selected` дар варақаи ҷорӣ), `::close`, `::mark`, `::arrow`.

| Метод | Чӣ мекунад |
|---|---|
| `reveal(index)` | Варақ мезанад, то варақаи *index* намоён шавад |
| `scroll(delta)` | Қаторро *delta* варақа ҳаракат медиҳад |
| `tab_at(x)` | Варақаи зери сутуни *x* |

## Ҳодисаҳо

| Ҳодиса | Кай | Коркардкунанда |
|---|---|---|
| `TabSelected(index)` | Варақа пахш мешавад | `on_tab_selected` |
| `TabClosing(index)` | Дар `×`-и он зер мекунанд | `on_tab_closing` |
| `TabMoved(old, new)` | Варақаи нигоҳдошташуда аз нисфи ҳамсоя гузашта кашида мешавад | `on_tab_moved` |

Зер кардан бо тугмаи рости муш менюи *Пӯшидан*, *Ҳамаро пӯшидан* ва *Дигаронро пӯшидан*-ро мекушояд, ки фармонҳои
`CloseTab`, `CloseAllTabs` ва `CloseOtherTabs` (`navml.widgets.tab_strip.commands`)-ро аз навор ба берун мепурсанд:
онҳоро тиреза коркард мекунад. Чархак ва тирчаҳо қатореро, ки барои паҳно хеле дароз аст, варақ мезананд.

## Инчунин нигаред

- [`TabStrip` дар маълумотномаи китобхона](../../../reference/navml/widgets/tab_strip/tab_strip.md#tabstrip)
- [TabView](tab-view.md), [WindowStrip](window-strip.md), [Window](window.md)
- [Ҳодисаҳо, фармонҳо ва тугмаҳо](../05-events-commands-keys.md)
