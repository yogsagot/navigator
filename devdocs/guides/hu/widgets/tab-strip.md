<!-- source: 2c764be8188a -->
# TabStrip

Lapok sora, dokumentumonként egy, mindegyik saját bezárásjellel: amit egy szerkesztőablak a szövege fölött mutat. A
[TabView](tab-view.md)-val ellentétben nem birtokol oldalakat. Feliratokat tart, és eseményekként mondja meg, mit
kért az egér; a dokumentumait az az ablak váltja, zárja be és rendezi át, amelyben ül.

![Ablak három lapból álló sorral, a második mentetlenként jelölve](../../en/widgets/shots/tab-strip.svg)

## A jelölőnyelvben

Az `items` `TabItem`-ek tuple-je, Pythonból beállítva; a jelölés elhelyezi a sávot, és kezeli az eseményeit.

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

## Pythonban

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

## Tulajdonságok

| Tulajdonság | Alapérték | Mi ez |
|---|---|---|
| `items` | `()` | A lapok, balról jobbra, `TabItem`-ekként. A módosításhoz cserélje le a tuple-t. |
| `current` | `-1` | Az aktuális lap indexe; `-1`, ha nincs. |
| `first` | `0` | Az első látható lap, ha a sor hosszabb a szélességénél. |

Egy `TabItem` a `caption`, a `marked` (mentetlen: egy `☼` a név előtt) és a `tooltip`.

Részek: `::tab` (`:selected` az aktuálison), `::close`, `::mark`, `::arrow`.

| Metódus | Mit csinál |
|---|---|
| `reveal(index)` | Úgy görget, hogy az *index* lap látható legyen |
| `scroll(delta)` | A sort *delta* lappal arrébb viszi |
| `tab_at(x)` | Az *x* oszlop alatti lap |

## Események

| Esemény | Mikor | Kezelő |
|---|---|---|
| `TabSelected(index)` | Egy lapot lenyomnak | `on_tab_selected` |
| `TabClosing(index)` | A `×` jelére kattintanak | `on_tab_closing` |
| `TabMoved(old, new)` | Egy lenyomva tartott lapot egy szomszéd felén túlra húznak | `on_tab_moved` |

Egy jobb kattintás menüt nyit a *Bezárás*, a *Mind bezárása* és *A többi bezárása* pontokkal, amelyek a
`CloseTab`, `CloseAllTabs` és `CloseOtherTabs` parancsot kérik (`navml.widgets.tab_strip.commands`) a sávtól
kifelé haladva: az ablak kezeli őket. A görgő és a nyilak görgetik a szélességénél hosszabb sort.

## Lásd még

- [`TabStrip` a könyvtári referenciában](../../../reference/navml/widgets/tab_strip/tab_strip.md#tabstrip)
- [TabView](tab-view.md), [WindowStrip](window-strip.md), [Window](window.md)
- [Események, parancsok és billentyűk](../05-events-commands-keys.md)
