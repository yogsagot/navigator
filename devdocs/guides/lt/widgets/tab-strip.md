<!-- source: 2c764be8188a -->
# TabStrip

Kortelių eilutė, po vieną kiekvienam dokumentui, kiekviena su savo uždarymo žyme: tai, ką redaktoriaus langas rodo
virš teksto. Kitaip nei [TabView](tab-view.md), ji neturi puslapių. Ji laiko antraštes ir įvykiais praneša, ko
paprašė pelė; langas, kuriame ji yra, perjungia, uždaro ir pertvarko savo dokumentus.

![Langas su trijų kortelių eilute, antroji pažymėta kaip neįrašyta](../../en/widgets/shots/tab-strip.svg)

## Žymėjime

`items` yra `TabItem` kortežas, nustatomas iš Python; žymėjimas padeda juostą ir apdoroja jos įvykius.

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

## Python kalba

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

## Savybės

| Savybė | Numatytoji reikšmė | Kas tai yra |
|---|---|---|
| `items` | `()` | Kortelės iš kairės į dešinę, kaip `TabItem`. Norėdami jas pakeisti, pakeiskite kortežą. |
| `current` | `-1` | Dabartinės kortelės indeksas; `-1` – jokios. |
| `first` | `0` | Pirmoji matoma kortelė, kai eilutė per ilga savo pločiui. |

`TabItem` yra `caption`, `marked` (neįrašyta: `☼` prieš pavadinimą) ir `tooltip`.

Dalys: `::tab` (`:selected` ant dabartinės), `::close`, `::mark`, `::arrow`.

| Metodas | Ką jis daro |
|---|---|
| `reveal(index)` | Paslenka taip, kad kortelė *index* būtų matoma |
| `scroll(delta)` | Paslenka eilutę per *delta* kortelių |
| `tab_at(x)` | Kortelė po stulpeliu *x* |

## Įvykiai

| Įvykis | Kada | Apdorojimo funkcija |
|---|---|---|
| `TabSelected(index)` | Paspaudžiama kortelė | `on_tab_selected` |
| `TabClosing(index)` | Spustelėjamas jos `×` | `on_tab_closing` |
| `TabMoved(old, new)` | Laikoma kortelė nuvelkama už kaimynės vidurio | `on_tab_moved` |

Spustelėjus dešiniuoju mygtuku atveriamas meniu su *Užverti*, *Užverti visas* ir *Užverti kitas*, kurie nuo juostos
išorėn prašo komandų `CloseTab`, `CloseAllTabs` ir `CloseOtherTabs` (`navml.widgets.tab_strip.commands`): jas
apdoroja langas. Ratukas ir rodyklės slenka eilutę, per ilgą pločiui.

## Taip pat žr.

- [`TabStrip` bibliotekos žinyne](../../../reference/navml/widgets/tab_strip/tab_strip.md#tabstrip)
- [TabView](tab-view.md), [WindowStrip](window-strip.md), [Window](window.md)
- [Įvykiai, komandos ir klavišai](../05-events-commands-keys.md)
