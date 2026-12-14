<!-- source: 2c764be8188a -->
# TabStrip

Řada karet, jedna na dokument, každá s vlastní značkou zavření: to, co okno editoru ukazuje nad svým textem. Na rozdíl
od [TabView](tab-view.md) nevlastní žádné stránky. Drží popisky a to, oč myš žádala, sděluje událostmi; okno, ve
kterém je, své dokumenty přepíná, zavírá a přeuspořádává.

![Okno s řadou tří karet, druhá označená jako neuložená](../../en/widgets/shots/tab-strip.svg)

## Ve značkování

`items` je n-tice `TabItem`, nastavovaná z Pythonu; značkování pruh umístí a obsluhuje jeho události.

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

## V Pythonu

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

| Vlastnost | Výchozí | Co to je |
|---|---|---|
| `items` | `()` | Karty zleva doprava jako `TabItem`. Chcete-li je změnit, nahraďte n-tici. |
| `current` | `-1` | Index aktuální karty; `-1` pro žádnou. |
| `first` | `0` | První viditelná karta, pro řadu příliš dlouhou na svou šířku. |

`TabItem` je `caption`, `marked` (neuloženo: `☼` před jménem) a `tooltip`.

Části: `::tab` (`:selected` na aktuální), `::close`, `::mark`, `::arrow`.

| Metoda | Co dělá |
|---|---|
| `reveal(index)` | Posune tak, aby byla karta *index* vidět |
| `scroll(delta)` | Posune řadu o *delta* karet |
| `tab_at(x)` | Karta pod sloupcem *x* |

## Události

| Událost | Kdy | Obsluha |
|---|---|---|
| `TabSelected(index)` | Karta je stisknuta | `on_tab_selected` |
| `TabClosing(index)` | Klikne se na její `×` | `on_tab_closing` |
| `TabMoved(old, new)` | Držená karta je přetažena za polovinu sousední | `on_tab_moved` |

Kliknutí pravým tlačítkem otevře nabídku *Zavřít*, *Zavřít vše* a *Zavřít ostatní*, které žádají o příkazy `CloseTab`,
`CloseAllTabs` a `CloseOtherTabs` (`navml.widgets.tab_strip.commands`) od pruhu směrem ven: obslouží je okno. Kolečko
a šipky posouvají řadu příliš dlouhou na šířku.

## Viz také

- [`TabStrip` v referenční příručce knihovny](../../../reference/navml/widgets/tab_strip/tab_strip.md#tabstrip)
- [TabView](tab-view.md), [WindowStrip](window-strip.md), [Window](window.md)
- [Události, příkazy a klávesy](../05-events-commands-keys.md)
