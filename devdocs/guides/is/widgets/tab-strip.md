<!-- source: 2c764be8188a -->
# TabStrip

Röð flipa, einn fyrir hvert skjal, hver með sitt eigið lokunarmerki: það sem ritilsgluggi sýnir fyrir ofan textann sinn. Ólíkt [TabView](tab-view.md) á hún engar síður. Hún geymir yfirskriftir og segir með atburðum hvað músin bað um; glugginn sem hún situr í skiptir á milli skjala sinna, lokar þeim og raðar þeim upp á nýtt.

![Gluggi með röð þriggja flipa, sá í miðjunni merktur óvistaður](../../en/widgets/shots/tab-strip.svg)

## Í ívafi

`items` er túpla af `TabItem`-hlutum, sett úr Python; ívafið staðsetur stikuna og meðhöndlar atburði hennar.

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

## Í Python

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

## Eiginleikar

| Eiginleiki | Sjálfgefið | Hvað hann er |
|---|---|---|
| `items` | `()` | Fliparnir, frá vinstri til hægri, sem `TabItem`-hlutir. Skiptu túplunni út til að breyta henni. |
| `current` | `-1` | Vísir núverandi flipa; `-1` ef enginn. |
| `first` | `0` | Fyrsti flipinn sem sést, fyrir röð sem er of löng fyrir breidd sína. |

`TabItem` er `caption`, `marked` (óvistaður: `☼` á undan nafninu) og `tooltip`.

Hlutar: `::tab` (`:selected` á núverandi flipa), `::close`, `::mark`, `::arrow`.

| Aðferð | Hvað hún gerir |
|---|---|
| `reveal(index)` | Skruna svo að flipi *index* sjáist |
| `scroll(delta)` | Færa röðina um *delta* flipa |
| `tab_at(x)` | Flipinn undir dálki *x* |

## Atburðir

| Atburður | Hvenær | Meðhöndlari |
|---|---|---|
| `TabSelected(index)` | Ýtt er á flipa | `on_tab_selected` |
| `TabClosing(index)` | Smellt er á `×` hans | `on_tab_closing` |
| `TabMoved(old, new)` | Flipi sem haldið er í er dreginn fram hjá hálfum nágranna | `on_tab_moved` |

Hægrismellur opnar valmynd með *Loka*, *Loka öllum* og *Loka hinum*, sem biðja um skipanirnar `CloseTab`, `CloseAllTabs` og `CloseOtherTabs` (`navml.widgets.tab_strip.commands`) frá stikunni og út á við: glugginn meðhöndlar þær. Músarhjólið og örvarnar skruna röð sem er of löng fyrir breiddina.

## Sjá einnig

- [`TabStrip` í uppflettiriti forritasafns](../../../reference/navml/widgets/tab_strip/tab_strip.md#tabstrip)
- [TabView](tab-view.md), [WindowStrip](window-strip.md), [Window](window.md)
- [Atburðir, skipanir og lyklar](../05-events-commands-keys.md)
