<!-- source: 2c764be8188a -->
# TabStrip

Kaartide rida, üks dokumendi kohta, igaühel oma sulgemismärk: see, mida redaktori aken näitab oma teksti kohal.
Erinevalt vidinast [TabView](tab-view.md) ei oma see lehti. See hoiab pealdisi ja teatab sündmustena, mida hiir
küsis; aken, milles see asub, vahetab, sulgeb ja järjestab ümber oma dokumente.

![Aken kolme kaardi reaga, teine märgitud salvestamata](../../en/widgets/shots/tab-strip.svg)

## Märgistuses

`items` on `TabItem`-ide ennik, mis seatakse Pythonist; märgistus paigutab riba ja käsitleb selle sündmusi.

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

## Pythonis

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

## Omadused

| Omadus | Vaikimisi | Mis see on |
|---|---|---|
| `items` | `()` | Kaardid vasakult paremale `TabItem`-idena. Muutmiseks asendage ennik. |
| `current` | `-1` | Praeguse kaardi indeks; `-1` tähendab, et ühtki pole. |
| `first` | `0` | Esimene nähtav kaart, rea jaoks, mis on oma laiuse jaoks liiga pikk. |

`TabItem` koosneb väljadest `caption`, `marked` (salvestamata: nime ees `☼`) ja `tooltip`.

Osad: `::tab` (praegusel `:selected`), `::close`, `::mark`, `::arrow`.

| Meetod | Mida see teeb |
|---|---|
| `reveal(index)` | Kerib nii, et kaart *index* oleks nähtaval |
| `scroll(delta)` | Nihutab rida *delta* kaardi võrra |
| `tab_at(x)` | Kaart veeru *x* all |

## Sündmused

| Sündmus | Millal | Käsitleja |
|---|---|---|
| `TabSelected(index)` | Kaardile vajutatakse | `on_tab_selected` |
| `TabClosing(index)` | Selle `×`-le klõpsatakse | `on_tab_closing` |
| `TabMoved(old, new)` | Hoitud kaart lohistatakse üle poole naabri | `on_tab_moved` |

Paremklõps avab menüü kirjetega *Sulge*, *Sulge kõik* ja *Sulge teised*, mis küsivad käske `CloseTab`, `CloseAllTabs`
ja `CloseOtherTabs` (`navml.widgets.tab_strip.commands`) ribast väljapoole: aken käsitleb neid. Hiireratas ja nooled
kerivad rida, mis on laiuse jaoks liiga pikk.

## Vaata ka

- [`TabStrip` teegi teatmikus](../../../reference/navml/widgets/tab_strip/tab_strip.md#tabstrip)
- [TabView](tab-view.md), [WindowStrip](window-strip.md), [Window](window.md)
- [Sündmused, käsud ja klahvid](../05-events-commands-keys.md)
