<!-- source: 2c764be8188a -->
# TabStrip

Un rând de file, câte una pentru fiecare document, fiecare cu propriul semn de închidere: ce afișează o fereastră de
editor deasupra textului său. Spre deosebire de un [TabView](tab-view.md), nu deține pagini. Conține titluri și
comunică prin evenimente ce a cerut mouse-ul; fereastra în care stă își comută, închide și reordonează documentele.

![O fereastră cu un rând de trei file, a doua marcată ca nesalvată](../../en/widgets/shots/tab-strip.svg)

## În marcaj

`items` este un tuplu de `TabItem`, setat din Python; marcajul așază banda și îi tratează evenimentele.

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

## În Python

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

## Proprietăți

| Proprietate | Implicit | Ce este |
|---|---|---|
| `items` | `()` | Filele, de la stânga la dreapta, ca `TabItem`. Înlocuiți tuplul pentru a le schimba. |
| `current` | `-1` | Indexul filei curente; `-1` pentru niciuna. |
| `first` | `0` | Prima filă vizibilă, pentru un rând prea lung pentru lățimea sa. |

Un `TabItem` înseamnă `caption`, `marked` (nesalvat: un `☼` înaintea numelui) și `tooltip`.

Părți: `::tab` (`:selected` pe cea curentă), `::close`, `::mark`, `::arrow`.

| Metodă | Ce face |
|---|---|
| `reveal(index)` | Derulează astfel încât fila *index* să fie vizibilă |
| `scroll(delta)` | Mută rândul cu *delta* file |
| `tab_at(x)` | Fila de sub coloana *x* |

## Evenimente

| Eveniment | Când | Handler |
|---|---|---|
| `TabSelected(index)` | Se apasă o filă | `on_tab_selected` |
| `TabClosing(index)` | Se face clic pe `×` al ei | `on_tab_closing` |
| `TabMoved(old, new)` | O filă ținută apăsată este trasă dincolo de jumătatea unei vecine | `on_tab_moved` |

Un clic dreapta deschide un meniu cu *Închide*, *Închide toate* și *Închide celelalte*, care cer comenzile
`CloseTab`, `CloseAllTabs` și `CloseOtherTabs` (`navml.widgets.tab_strip.commands`) de la bandă spre exterior:
fereastra le tratează. Rotița și săgețile derulează un rând prea lung pentru lățime.

## Vedeți și

- [`TabStrip` în referința bibliotecii](../../../reference/navml/widgets/tab_strip/tab_strip.md#tabstrip)
- [TabView](tab-view.md), [WindowStrip](window-strip.md), [Window](window.md)
- [Evenimente, comenzi și taste](../05-events-commands-keys.md)
