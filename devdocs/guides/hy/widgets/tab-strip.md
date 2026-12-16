<!-- source: 2c764be8188a -->
# TabStrip

Ներդիրների շարք՝ յուրաքանչյուրը մեկ փաստաթղթի համար, յուրաքանչյուրը՝ իր փակման նշանով. այն, ինչ խմբագրիչի պատուհանը ցույց է տալիս իր տեքստի վերևում։ Ի տարբերություն [TabView](tab-view.md)-ի, այն էջեր չունի։ Այն պահում է մակագրություններ և իրադարձություններով հայտնում, թե ինչ է խնդրել մկնիկը. պատուհանը, որում այն գտնվում է, փոխարկում, փակում և վերադասավորում է իր փաստաթղթերը։

![Պատուհան՝ երեք ներդիրի շարքով, երկրորդը նշված է որպես չպահպանված](../../en/widgets/shots/tab-strip.svg)

## Նշագրման մեջ

`items`-ը `TabItem`-երի tuple է, որը նշանակվում է Python-ից. նշագրումը տեղադրում է գոտին և մշակում նրա իրադարձությունները։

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

## Python-ում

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

## Հատկություններ

| Հատկություն | Լռելյայն | Ինչ է այն |
|---|---|---|
| `items` | `()` | Ներդիրները՝ ձախից աջ, որպես `TabItem`-եր։ Փոխելու համար փոխարինեք tuple-ը։ |
| `current` | `-1` | Ընթացիկ ներդիրի ինդեքսը. `-1`՝ ոչ մեկը։ |
| `first` | `0` | Տեսանելի առաջին ներդիրը՝ իր լայնության համար չափազանց երկար շարքի դեպքում։ |

`TabItem`-ը `caption`, `marked` (չպահպանված. անունից առաջ `☼`) և `tooltip` է։

Մասեր. `::tab` (`:selected`՝ ընթացիկի վրա), `::close`, `::mark`, `::arrow`։

| Մեթոդ | Ինչ է անում |
|---|---|
| `reveal(index)` | Ոլորում է այնպես, որ *index* ներդիրը տեսանելի լինի |
| `scroll(delta)` | Շարքը տեղաշարժում է *delta* ներդիրով |
| `tab_at(x)` | *x* սյունակի տակ գտնվող ներդիրը |

## Իրադարձություններ

| Իրադարձություն | Երբ | Մշակիչ |
|---|---|---|
| `TabSelected(index)` | Ներդիրը սեղմվում է | `on_tab_selected` |
| `TabClosing(index)` | Սեղմվում է նրա `×`-ը | `on_tab_closing` |
| `TabMoved(old, new)` | Պահված ներդիրը քաշվում է հարևանի կեսից այն կողմ | `on_tab_moved` |

Աջ սեղմումը բացում է *Փակել*, *Փակել բոլորը* և *Փակել մնացածը* տարրերով մենյու, որոնք գոտուց դեպի դուրս խնդրում են `CloseTab`, `CloseAllTabs` և `CloseOtherTabs` հրամանները (`navml.widgets.tab_strip.commands`). դրանք մշակում է պատուհանը։ Անիվը և սլաքները ոլորում են լայնության համար չափազանց երկար շարքը։

## Տե՛ս նաև

- [`TabStrip` գրադարանի տեղեկատուում](../../../reference/navml/widgets/tab_strip/tab_strip.md#tabstrip)
- [TabView](tab-view.md), [WindowStrip](window-strip.md), [Window](window.md)
- [Իրադարձություններ, հրամաններ և ստեղներ](../05-events-commands-keys.md)
