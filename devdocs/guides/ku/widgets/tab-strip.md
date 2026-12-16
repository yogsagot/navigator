<!-- source: 2c764be8188a -->
# TabStrip

Rêzeke taban, ji bo her belgeyekê yek, her yek bi nîşana xwe ya girtinê: tiştê ku paceyeke edîtorê li jora nivîsa xwe nîşan dide. Berevajî [TabView](tab-view.md)-ê, ti rûpelên wê tune. Ew sernavan digire û tiştê ku mişk xwest wek bûyeran dibêje; paceya ku ew tê de rûdine belgeyên xwe diguherîne, digire û ji nû ve rêz dike.

![Paceyek bi rêzeke sê taban, ya duyem wek netomarkirî nîşankirî](../../en/widgets/shots/tab-strip.svg)

## Di nîşankirinê de

`items` tuple-eke `TabItem`-an e, ji Python-ê tê danîn; nîşankirin rêzê bi cih dike û bûyerên wê digire dest.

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

## Di Python-ê de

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

## Taybetmendî

| Taybetmendî | Pêşdanasîn | Çi ye |
|---|---|---|
| `items` | `()` | Tab, ji çepê ber bi rastê, wek `TabItem`. Ji bo guhertinê tuple-ê bi yeke nû biguherîne. |
| `current` | `-1` | Îndeksa taba niha; `-1` ji bo tunebûnê. |
| `first` | `0` | Taba yekem a ku xuya ye, ji bo rêzeke ku ji firehiya xwe dirêjtir e. |

`TabItem` ji `caption`, `marked` (netomarkirî: `☼` berî navê) û `tooltip` pêk tê.

Beş: `::tab` (`:selected` li ser ya niha), `::close`, `::mark`, `::arrow`.

| Metod | Çi dike |
|---|---|
| `reveal(index)` | Digerîne da ku taba *index* xuya bibe |
| `scroll(delta)` | Rêzê *delta* taban dibe |
| `tab_at(x)` | Taba di binê stûna *x* de |

## Bûyer

| Bûyer | Kengî | Handler |
|---|---|---|
| `TabSelected(index)` | Tabek tê pêlkirin | `on_tab_selected` |
| `TabClosing(index)` | Li ser `×`-a wê tê tikandin | `on_tab_closing` |
| `TabMoved(old, new)` | Tabeke girtî ji nîvê cîranekê wêdetir tê kişandin | `on_tab_moved` |

Tikandina rastê menuyekê bi *Bigire*, *Hemûyan bigire* û *Yên din bigire* vedike, ku fermanên `CloseTab`, `CloseAllTabs` û `CloseOtherTabs` (`navml.widgets.tab_strip.commands`) ji rêzê ber bi derve dixwazin: pace wan digire dest. Teker û tîr rêzeke ku ji firehiyê dirêjtir e digerînin.

## Binêre jî

- [`TabStrip` di referansa pirtûkxaneyê de](../../../reference/navml/widgets/tab_strip/tab_strip.md#tabstrip)
- [TabView](tab-view.md), [WindowStrip](window-strip.md), [Window](window.md)
- [Bûyer, ferman û bişkojk](../05-events-commands-keys.md)
