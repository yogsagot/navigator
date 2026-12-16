<!-- source: 2c764be8188a -->
# TabStrip

Një rresht skedash, një për çdo dokument, secila me shenjën e vet të mbylljes: ajo që shfaq një dritare redaktuesi mbi
tekstin e saj. Ndryshe nga një [TabView](tab-view.md), nuk zotëron faqe. Mban tituj dhe tregon me ngjarje çfarë kërkoi
miu; dritarja ku qëndron i ndërron, i mbyll dhe i rirendit dokumentet e saj.

![Një dritare me një rresht prej tre skedash, e dyta e shënuar si e paruajtur](../../en/widgets/shots/tab-strip.svg)

## Në shënjim

`items` është një tuple me `TabItem`, i caktuar nga Python; shënjimi e vendos shiritin dhe trajton ngjarjet e tij.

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

## Në Python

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

## Vetitë

| Vetia | Parazgjedhja | Çfarë është |
|---|---|---|
| `items` | `()` | Skedat, nga e majta në të djathtë, si `TabItem`. Zëvendësoni tuple-in për ta ndryshuar. |
| `current` | `-1` | Indeksi i skedës aktuale; `-1` për asnjë. |
| `first` | `0` | Skeda e parë e dukshme, për një rresht shumë të gjatë për gjerësinë e tij. |

Një `TabItem` është `caption`, `marked` (e paruajtur: një `☼` para emrit) dhe `tooltip`.

Pjesët: `::tab` (`:selected` te skeda aktuale), `::close`, `::mark`, `::arrow`.

| Metoda | Çfarë bën |
|---|---|
| `reveal(index)` | Lëviz që skeda *index* të jetë e dukshme |
| `scroll(delta)` | E zhvendos rreshtin me *delta* skeda |
| `tab_at(x)` | Skeda nën kolonën *x* |

## Ngjarjet

| Ngjarja | Kur | Trajtuesi |
|---|---|---|
| `TabSelected(index)` | Shtypet një skedë | `on_tab_selected` |
| `TabClosing(index)` | Klikohet `×` e saj | `on_tab_closing` |
| `TabMoved(old, new)` | Një skedë e mbajtur tërhiqet përtej gjysmës së një fqinje | `on_tab_moved` |

Një klikim i djathtë hap një meny me *Mbyll*, *Mbyll të gjitha* dhe *Mbyll të tjerat*, që kërkojnë komandat
`CloseTab`, `CloseAllTabs` dhe `CloseOtherTabs` (`navml.widgets.tab_strip.commands`) nga shiriti drejt jashtë:
dritarja i trajton. Rrota e miut dhe shigjetat lëvizin një rresht shumë të gjatë për gjerësinë.

## Shihni edhe

- [`TabStrip` në referencën e bibliotekës](../../../reference/navml/widgets/tab_strip/tab_strip.md#tabstrip)
- [TabView](tab-view.md), [WindowStrip](window-strip.md), [Window](window.md)
- [Ngjarjet, komandat dhe tastet](../05-events-commands-keys.md)
