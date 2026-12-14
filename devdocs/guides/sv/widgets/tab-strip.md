<!-- source: 2c764be8188a -->
# TabStrip

En rad flikar, en per dokument, var och en med sitt eget stängningsmärke: det som ett redigerarfönster visar ovanför
sin text. Till skillnad från en [TabView](tab-view.md) äger den inga sidor. Den håller rubriker och talar om vad musen
bad om genom händelser; fönstret den sitter i växlar mellan, stänger och ordnar om sina dokument.

![Ett fönster med en rad av tre flikar, den andra markerad som osparad](../../en/widgets/shots/tab-strip.svg)

## I märkspråket

`items` är en tupel av `TabItem`, satt från Python; märkningen placerar listen och hanterar dess händelser.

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

| Egenskap | Standard | Vad det är |
|---|---|---|
| `items` | `()` | Flikarna, från vänster till höger, som `TabItem`. Ersätt tupeln för att ändra den. |
| `current` | `-1` | Den aktuella flikens index; `-1` för ingen. |
| `first` | `0` | Den första synliga fliken, för en rad som är för lång för sin bredd. |

En `TabItem` är `caption`, `marked` (osparad: ett `☼` före namnet) och `tooltip`.

Delar: `::tab` (`:selected` på den aktuella), `::close`, `::mark`, `::arrow`.

| Metod | Vad den gör |
|---|---|
| `reveal(index)` | Rulla så att flik *index* syns |
| `scroll(delta)` | Flytta raden *delta* flikar |
| `tab_at(x)` | Fliken under kolumn *x* |

## Händelser

| Händelse | När | Hanterare |
|---|---|---|
| `TabSelected(index)` | En flik trycks | `on_tab_selected` |
| `TabClosing(index)` | Dess `×` klickas | `on_tab_closing` |
| `TabMoved(old, new)` | En nedhållen flik dras förbi halva grannen | `on_tab_moved` |

Ett högerklick öppnar en meny med *Stäng*, *Stäng alla* och *Stäng alla utom denna*, som begär kommandona `CloseTab`,
`CloseAllTabs` och `CloseOtherTabs` (`navml.widgets.tab_strip.commands`) från listen och utåt: fönstret hanterar
dem. Hjulet och pilarna rullar en rad som är för lång för bredden.

## Se även

- [`TabStrip` i biblioteksreferensen](../../../reference/navml/widgets/tab_strip/tab_strip.md#tabstrip)
- [TabView](tab-view.md), [WindowStrip](window-strip.md), [Window](window.md)
- [Händelser, kommandon och tangenter](../05-events-commands-keys.md)
