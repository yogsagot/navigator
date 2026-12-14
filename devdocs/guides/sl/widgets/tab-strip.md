<!-- source: 2c764be8188a -->
# TabStrip

Vrsta zavihkov, en na dokument, vsak s svojim znakom za zapiranje: to, kar okno urejevalnika prikaže nad besedilom.
Za razliko od [TabView](tab-view.md) nima lastnih strani. Drži napise in z dogodki pove, kaj je zahtevala miška;
okno, v katerem stoji, preklaplja med svojimi dokumenti, jih zapira in jim spreminja vrstni red.

![Okno z vrsto treh zavihkov, drugi je označen kot neshranjen](../../en/widgets/shots/tab-strip.svg)

## V oznakah

`items` je terka postavk `TabItem`, nastavljena iz Pythona; oznake vrstico postavijo in obravnavajo njene dogodke.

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

## Lastnosti

| Lastnost | Privzeto | Kaj je |
|---|---|---|
| `items` | `()` | Zavihki, od leve proti desni, kot `TabItem`. Za spremembo zamenjajte terko. |
| `current` | `-1` | Indeks trenutnega zavihka; `-1`, če ga ni. |
| `first` | `0` | Prvi vidni zavihek, za vrsto, ki je predolga za svojo širino. |

`TabItem` sestavljajo `caption`, `marked` (neshranjeno: `☼` pred imenom) in `tooltip`.

Deli: `::tab` (`:selected` na trenutnem), `::close`, `::mark`, `::arrow`.

| Metoda | Kaj naredi |
|---|---|
| `reveal(index)` | Pomakne vrsto, da je zavihek *index* viden |
| `scroll(delta)` | Premakne vrsto za *delta* zavihkov |
| `tab_at(x)` | Zavihek pod stolpcem *x* |

## Dogodki

| Dogodek | Kdaj | Obravnavalnik |
|---|---|---|
| `TabSelected(index)` | Zavihek je pritisnjen | `on_tab_selected` |
| `TabClosing(index)` | Kliknjen je njegov `×` | `on_tab_closing` |
| `TabMoved(old, new)` | Držan zavihek je povlečen čez polovico soseda | `on_tab_moved` |

Desni klik odpre meni s postavkami *Zapri*, *Zapri vse* in *Zapri ostale*, ki od vrstice navzven zahtevajo ukaze
`CloseTab`, `CloseAllTabs` in `CloseOtherTabs` (`navml.widgets.tab_strip.commands`): obravnava jih okno. Kolesce
miške in puščici pomikata vrsto, ki je predolga za širino.

## Glejte tudi

- [`TabStrip` v referenčnem priročniku knjižnice](../../../reference/navml/widgets/tab_strip/tab_strip.md#tabstrip)
- [TabView](tab-view.md), [WindowStrip](window-strip.md), [Window](window.md)
- [Dogodki, ukazi in tipke](../05-events-commands-keys.md)
