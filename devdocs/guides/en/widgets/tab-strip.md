# TabStrip

A row of tabs, one a document, each with its own close mark: what an editor window shows above its text. Unlike a
[TabView](tab-view.md) it owns no pages. It holds captions and says what the mouse asked for as events; the window
it sits in switches, closes and reorders its documents.

![A window with a row of three tabs, the second marked unsaved](shots/tab-strip.svg)

## In markup

`items` is a tuple of `TabItem`s, set from Python; the markup places the strip and handles its events.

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

## In Python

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

## Properties

| Property | Default | What it is |
|---|---|---|
| `items` | `()` | The tabs, left to right, as `TabItem`s. Replace the tuple to change it. |
| `current` | `-1` | The current tab's index; `-1` for none. |
| `first` | `0` | The first tab in view, for a row too long for its width. |

A `TabItem` is `caption`, `marked` (unsaved: a `☼` before the name) and `tooltip`.

Parts: `::tab` (`:selected` on the current one), `::close`, `::mark`, `::arrow`.

| Method | What it does |
|---|---|
| `reveal(index)` | Scroll so tab *index* is in view |
| `scroll(delta)` | Move the row *delta* tabs along |
| `tab_at(x)` | The tab under column *x* |

## Events

| Event | When | Handler |
|---|---|---|
| `TabSelected(index)` | A tab is pressed | `on_tab_selected` |
| `TabClosing(index)` | Its `×` is clicked | `on_tab_closing` |
| `TabMoved(old, new)` | A held tab is dragged past half a neighbour | `on_tab_moved` |

A right click opens a menu of *Close*, *Close all* and *Close all but this*, which ask for the commands `CloseTab`,
`CloseAllTabs` and `CloseOtherTabs` (`navml.widgets.tab_strip.commands`) from the strip outwards: the window handles
them. The wheel and the arrows scroll a row too long for the width.

## See also

- [`TabStrip` in the reference](../../../reference/navml/widgets/tab_strip/tab_strip.md#tabstrip)
- [TabView](tab-view.md), [WindowStrip](window-strip.md), [Window](window.md)
- [Events, commands and keys](../05-events-commands-keys.md)
