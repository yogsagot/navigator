<!-- source: 2c764be8188a -->
# TabStrip

En rad faner, én per dokument, hver med sitt eget lukkemerke: det et redigeringsvindu viser over teksten sin. I
motsetning til en [TabView](tab-view.md) eier den ingen sider. Den holder tekster og sier fra med hendelser om hva
musen ba om; vinduet den står i, bytter, lukker og omorganiserer dokumentene sine.

![Et vindu med en rad av tre faner, den andre merket som ulagret](../../en/widgets/shots/tab-strip.svg)

## I markering

`items` er en tuppel av `TabItem`-er, satt fra Python; markeringen plasserer stripen og behandler hendelsene dens.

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

## I Python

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

## Egenskaper

| Egenskap | Standard | Hva den er |
|---|---|---|
| `items` | `()` | Fanene, fra venstre mot høyre, som `TabItem`-er. Erstatt tuppelen for å endre den. |
| `current` | `-1` | Indeksen til gjeldende fane; `-1` for ingen. |
| `first` | `0` | Den første fanen som vises, for en rad som er for lang for bredden sin. |

En `TabItem` er `caption`, `marked` (ulagret: en `☼` foran navnet) og `tooltip`.

Deler: `::tab` (`:selected` på den gjeldende), `::close`, `::mark`, `::arrow`.

| Metode | Hva den gjør |
|---|---|
| `reveal(index)` | Ruller så fane *index* blir synlig |
| `scroll(delta)` | Flytter raden *delta* faner |
| `tab_at(x)` | Fanen under kolonne *x* |

## Hendelser

| Hendelse | Når | Behandler |
|---|---|---|
| `TabSelected(index)` | En fane trykkes | `on_tab_selected` |
| `TabClosing(index)` | `×`-en dens klikkes | `on_tab_closing` |
| `TabMoved(old, new)` | En fane som holdes, dras forbi halve naboen | `on_tab_moved` |

Et høyreklikk åpner en meny med *Lukk*, *Lukk alle* og *Lukk de andre*, som ber om kommandoene `CloseTab`,
`CloseAllTabs` og `CloseOtherTabs` (`navml.widgets.tab_strip.commands`) fra stripen og utover: vinduet behandler dem.
Hjulet og pilene ruller en rad som er for lang for bredden.

## Se også

- [`TabStrip` i bibliotekreferansen](../../../reference/navml/widgets/tab_strip/tab_strip.md#tabstrip)
- [TabView](tab-view.md), [WindowStrip](window-strip.md), [Window](window.md)
- [Hendelser, kommandoer og taster](../05-events-commands-keys.md)
