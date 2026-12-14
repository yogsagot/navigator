<!-- source: 2c764be8188a -->
# TabStrip

Red kartica, jedna po dokumentu, svaka sa svojom oznakom za zatvaranje: ono što prozor uređivača prikazuje iznad svojega teksta. Za razliku od [TabView](tab-view.md) ne posjeduje stranice. Drži natpise i događajima javlja što je miš zatražio; prozor u kojem stoji mijenja, zatvara i preslaže svoje dokumente.

![Prozor s redom od tri kartice, druga označena kao nespremljena](../../en/widgets/shots/tab-strip.svg)

## U označavanju

`items` je n-torka stavki `TabItem`, postavljena iz Pythona; označavanje smješta traku i obrađuje njezine događaje.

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

## U Pythonu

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

## Svojstva

| Svojstvo | Zadano | Što je |
|---|---|---|
| `items` | `()` | Kartice, slijeva nadesno, kao `TabItem`. Zamijenite n-torku da biste ih promijenili. |
| `current` | `-1` | Indeks trenutne kartice; `-1` ako je nema. |
| `first` | `0` | Prva vidljiva kartica, za red predug za svoju širinu. |

`TabItem` čine `caption`, `marked` (nespremljeno: `☼` ispred imena) i `tooltip`.

Dijelovi: `::tab` (`:selected` na trenutnoj), `::close`, `::mark`, `::arrow`.

| Metoda | Što radi |
|---|---|
| `reveal(index)` | Pomiče red tako da je kartica *index* vidljiva |
| `scroll(delta)` | Pomiče red za *delta* kartica |
| `tab_at(x)` | Kartica ispod stupca *x* |

## Događaji

| Događaj | Kada | Rukovatelj |
|---|---|---|
| `TabSelected(index)` | Kartica je pritisnuta | `on_tab_selected` |
| `TabClosing(index)` | Kliknut je njezin `×` | `on_tab_closing` |
| `TabMoved(old, new)` | Držana kartica povučena je preko pola susjedne | `on_tab_moved` |

Desni klik otvara izbornik sa stavkama *Zatvori*, *Zatvori sve* i *Zatvori ostale*, koje od trake prema van traže naredbe `CloseTab`, `CloseAllTabs` i `CloseOtherTabs` (`navml.widgets.tab_strip.commands`): obrađuje ih prozor. Kotačić miša i strelice pomiču red predug za širinu.

## Vidi također

- [`TabStrip` u referentnom priručniku knjižnice](../../../reference/navml/widgets/tab_strip/tab_strip.md#tabstrip)
- [TabView](tab-view.md), [WindowStrip](window-strip.md), [Window](window.md)
- [Događaji, naredbe i tipke](../05-events-commands-keys.md)
