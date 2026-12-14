<!-- source: 2c764be8188a -->
# TabStrip

En række faner, én pr. dokument, hver med sit eget lukkemærke: det, et editorvindue viser over sin tekst. I
modsætning til en [TabView](tab-view.md) ejer den ingen sider. Den holder tekster og fortæller som hændelser, hvad
musen bad om; vinduet, den sidder i, skifter, lukker og omordner sine dokumenter.

![Et vindue med en række af tre faner, den anden markeret som ikke gemt](../../en/widgets/shots/tab-strip.svg)

## I markup

`items` er en tuple af `TabItem`s, sat fra Python; markuppen placerer strimlen og håndterer dens hændelser.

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

## Egenskaber

| Egenskab | Standard | Hvad den er |
|---|---|---|
| `items` | `()` | Fanerne, fra venstre mod højre, som `TabItem`s. Erstat tuplen for at ændre den. |
| `current` | `-1` | Den aktuelle fanes indeks; `-1` for ingen. |
| `first` | `0` | Den første synlige fane, når rækken er for lang til sin bredde. |

En `TabItem` er `caption`, `marked` (ikke gemt: et `☼` før navnet) og `tooltip`.

Dele: `::tab` (`:selected` på den aktuelle), `::close`, `::mark`, `::arrow`.

| Metode | Hvad den gør |
|---|---|
| `reveal(index)` | Rul, så fane *index* er synlig |
| `scroll(delta)` | Flyt rækken *delta* faner |
| `tab_at(x)` | Fanen under kolonne *x* |

## Hændelser

| Hændelse | Hvornår | Handler |
|---|---|---|
| `TabSelected(index)` | En fane trykkes | `on_tab_selected` |
| `TabClosing(index)` | Dens `×` klikkes | `on_tab_closing` |
| `TabMoved(old, new)` | En fastholdt fane trækkes forbi halvdelen af en nabo | `on_tab_moved` |

Et højreklik åbner en menu med *Luk*, *Luk alle* og *Luk alle undtagen denne*, som beder om kommandoerne `CloseTab`,
`CloseAllTabs` og `CloseOtherTabs` (`navml.widgets.tab_strip.commands`) fra strimlen og udad: vinduet håndterer dem.
Musehjulet og pilene ruller en række, der er for lang til bredden.

## Se også

- [`TabStrip` i biblioteksreferencen](../../../reference/navml/widgets/tab_strip/tab_strip.md#tabstrip)
- [TabView](tab-view.md), [WindowStrip](window-strip.md), [Window](window.md)
- [Hændelser, kommandoer og taster](../05-events-commands-keys.md)
