<!-- source: 2c764be8188a -->
# TabStrip

Rad kariet, jedna na dokument, každá s vlastnou značkou zatvorenia: to, čo okno editora ukazuje nad textom. Na rozdiel
od [TabView](tab-view.md) nevlastní žiadne stránky. Drží popisy a to, o čo myš požiadala, oznamuje udalosťami; okno,
v ktorom sedí, svoje dokumenty prepína, zatvára a mení ich poradie.

![Okno s radom troch kariet, druhá označená ako neuložená](../../en/widgets/shots/tab-strip.svg)

## V značkovaní

`items` je n-tica záznamov `TabItem`, nastavená z Pythonu; značkovanie lištu umiestni a obsluhuje jej udalosti.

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

## V Pythone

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

## Vlastnosti

| Vlastnosť | Predvolená hodnota | Čo to je |
|---|---|---|
| `items` | `()` | Karty zľava doprava ako `TabItem`. Na zmenu n-ticu nahraďte. |
| `current` | `-1` | Index aktuálnej karty; `-1`, ak žiadna. |
| `first` | `0` | Prvá viditeľná karta, pre rad príliš dlhý na svoju šírku. |

`TabItem` tvoria `caption`, `marked` (neuložené: `☼` pred názvom) a `tooltip`.

Časti: `::tab` (`:selected` na aktuálnej), `::close`, `::mark`, `::arrow`.

| Metóda | Čo robí |
|---|---|
| `reveal(index)` | Posunie tak, aby bola karta *index* viditeľná |
| `scroll(delta)` | Posunie rad o *delta* kariet |
| `tab_at(x)` | Karta pod stĺpcom *x* |

## Udalosti

| Udalosť | Kedy | Obsluha |
|---|---|---|
| `TabSelected(index)` | Karta je stlačená | `on_tab_selected` |
| `TabClosing(index)` | Klikne sa na jej `×` | `on_tab_closing` |
| `TabMoved(old, new)` | Držaná karta sa potiahne za polovicu susednej | `on_tab_moved` |

Kliknutie pravým tlačidlom otvorí ponuku *Zavrieť*, *Zavrieť všetky* a *Zavrieť ostatné*, ktoré od lišty smerom von
žiadajú príkazy `CloseTab`, `CloseAllTabs` a `CloseOtherTabs` (`navml.widgets.tab_strip.commands`): obslúži ich okno.
Koliesko a šípky posúvajú rad príliš dlhý na šírku.

## Pozri tiež

- [`TabStrip` v referenčnej príručke knižnice](../../../reference/navml/widgets/tab_strip/tab_strip.md#tabstrip)
- [TabView](tab-view.md), [WindowStrip](window-strip.md), [Window](window.md)
- [Udalosti, príkazy a klávesy](../05-events-commands-keys.md)
