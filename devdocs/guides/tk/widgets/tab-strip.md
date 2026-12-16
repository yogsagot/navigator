<!-- source: 2c764be8188a -->
# TabStrip

Bölümler hatary, her resminama üçin bir bölüm, her biriniň öz ýapmak belgisi bilen: redaktor penjiresiniň tekstiň üstünde görkezýän zady. [TabView](tab-view.md)-dan tapawutlylykda, onuň sahypalary ýok. Ol ýazgylary saklaýar we syçanyň näme soranyny wakalar arkaly aýdýar; onuň durýan penjiresi öz resminamalaryny çalyşýar, ýapýar we tertibini üýtgedýär.

![Üç bölümli hatary bolan penjire, ikinjisi ýazylmadyk diýip bellenen](../../en/widgets/shots/tab-strip.svg)

## Belgilemede

`items` Python-dan berilýän `TabItem`-leriň kortežidir; belgileme zolagy ýerleşdirýär we onuň wakalaryny işleýär.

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

## Python-da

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

## Häsiýetler

| Häsiýet | Adaty baha | Näme |
|---|---|---|
| `items` | `()` | Bölümler, çepden saga, `TabItem`-ler görnüşinde. Ony üýtgetmek üçin korteži çalşyň. |
| `current` | `-1` | Häzirki bölümiň indeksi; hiç biri üçin `-1`. |
| `first` | `0` | Görnüşdäki birinji bölüm, öz ininden uzyn hatar üçin. |

`TabItem` — `caption`, `marked` (ýazylmadyk: adyň öňünde `☼`) we `tooltip`.

Bölekler: `::tab` (häzirkisinde `:selected`), `::close`, `::mark`, `::arrow`.

| Metod | Näme edýär |
|---|---|
| `reveal(index)` | *index* bölümi görnüşe girer ýaly aýlaýar |
| `scroll(delta)` | Hatary *delta* bölüm süýşürýär |
| `tab_at(x)` | *x* sütüniniň astyndaky bölüm |

## Wakalar

| Waka | Haçan | Işleýji |
|---|---|---|
| `TabSelected(index)` | Bölüme basylanda | `on_tab_selected` |
| `TabClosing(index)` | Onuň `×` belgisine basylanda | `on_tab_closing` |
| `TabMoved(old, new)` | Saklanýan bölüm goňşusynyň ýarysyndan geçirilip süýrelende | `on_tab_moved` |

Sag basyş *Ýapmak*, *Hemmesini ýapmak* we *Beýlekilerini ýapmak* menýusyny açýar, olar zolakdan daşaryk `CloseTab`, `CloseAllTabs` we `CloseOtherTabs` (`navml.widgets.tab_strip.commands`) buýruklaryny soraýar: olary penjire işleýär. Tigirjik we oklar öz ininden uzyn hatary aýlaýar.

## Şeýle hem serediň

- [`TabStrip` kitaphana salgylanmasynda](../../../reference/navml/widgets/tab_strip/tab_strip.md#tabstrip)
- [TabView](tab-view.md), [WindowStrip](window-strip.md), [Window](window.md)
- [Wakalar, buýruklar we düwmeler](../05-events-commands-keys.md)
