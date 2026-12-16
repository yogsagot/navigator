<!-- source: 2c764be8188a -->
# TabStrip

Рад укладак, па адной на дакумент, кожная са сваёй пазнакай закрыцця: тое, што акно рэдактара паказвае над сваім
тэкстам. У адрозненне ад [TabView](tab-view.md), палоска не валодае старонкамі. Яна трымае подпісы і паведамляе
падзеямі, чаго папрасіла мыш; акно, у якім яна стаіць, пераключае, закрывае і пераўпарадкоўвае свае дакументы.

![Акно з радам з трох укладак, другая пазначаная як незахаваная](../../en/widgets/shots/tab-strip.svg)

## У разметцы

`items` — гэта картэж `TabItem`, які задаецца з Python; разметка размяшчае палоску і апрацоўвае яе падзеі.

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

## У Python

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

## Уласцівасці

| Уласцівасць | Па змаўчанні | Што гэта |
|---|---|---|
| `items` | `()` | Укладкі, злева направа, як `TabItem`. Каб змяніць, замяніце картэж. |
| `current` | `-1` | Індэкс бягучай укладкі; `-1` — ніякай. |
| `first` | `0` | Першая бачная ўкладка, для раду, даўжэйшага за сваю шырыню. |

`TabItem` — гэта `caption`, `marked` (незахаваны: `☼` перад імем) і `tooltip`.

Часткі: `::tab` (`:selected` на бягучай), `::close`, `::mark`, `::arrow`.

| Метад | Што ён робіць |
|---|---|
| `reveal(index)` | Пракручвае так, каб укладка *index* была бачная |
| `scroll(delta)` | Зрушвае рад на *delta* укладак |
| `tab_at(x)` | Укладка пад слупком *x* |

## Падзеі

| Падзея | Калі | Апрацоўшчык |
|---|---|---|
| `TabSelected(index)` | Націснута ўкладка | `on_tab_selected` |
| `TabClosing(index)` | Пстрычка па яе `×` | `on_tab_closing` |
| `TabMoved(old, new)` | Утрыманую ўкладку перацягнулі за палову суседняй | `on_tab_moved` |

Правая пстрычка адкрывае меню з пунктамі *Закрыць*, *Закрыць усе* і *Закрыць іншыя*, якія просяць каманды
`CloseTab`, `CloseAllTabs` і `CloseOtherTabs` (`navml.widgets.tab_strip.commands`) ад палоскі вонкі: апрацоўвае іх
акно. Кола мышы і стрэлкі пракручваюць рад, даўжэйшы за шырыню.

## Глядзіце таксама

- [`TabStrip` у даведніку па бібліятэцы](../../../reference/navml/widgets/tab_strip/tab_strip.md#tabstrip)
- [TabView](tab-view.md), [WindowStrip](window-strip.md), [Window](window.md)
- [Падзеі, каманды і клавішы](../05-events-commands-keys.md)
