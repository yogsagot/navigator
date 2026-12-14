<!-- source: 2c764be8188a -->
# TabStrip

Hilera ng mga tab, isa para sa bawat dokumento, bawat isa ay may sariling marka ng pagsasara: ang ipinapakita ng
window ng editor sa itaas ng teksto nito. Hindi tulad ng [TabView](tab-view.md), wala itong sariling mga pahina. May
hawak itong mga caption at sinasabi nito bilang mga event ang hiniling ng mouse; ang window na kinalalagyan nito ang
nagpapalit, nagsasara at nag-aayos muli ng pagkakasunod ng mga dokumento nito.

![Window na may hilera ng tatlong tab, minarkahang hindi naka-save ang ikalawa](../../en/widgets/shots/tab-strip.svg)

## Sa markup

Ang `items` ay isang tuple ng mga `TabItem`, sine-set mula sa Python; inilalagay ng markup ang strip at hinahawakan
ang mga event nito.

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

## Sa Python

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

## Mga property

| Property | Default | Ano ito |
|---|---|---|
| `items` | `()` | Ang mga tab, mula kaliwa pakanan, bilang mga `TabItem`. Palitan ang tuple para baguhin ito. |
| `current` | `-1` | Ang index ng kasalukuyang tab; `-1` kung wala. |
| `first` | `0` | Ang unang tab na nakikita, para sa hilerang masyadong mahaba para sa lapad nito. |

Ang `TabItem` ay `caption`, `marked` (hindi naka-save: may `☼` bago ang pangalan) at `tooltip`.

Mga part: `::tab` (`:selected` sa kasalukuyan), `::close`, `::mark`, `::arrow`.

| Method | Ginagawa nito |
|---|---|
| `reveal(index)` | Nag-i-scroll para makita ang tab na *index* |
| `scroll(delta)` | Inililipat ang hilera nang *delta* na tab |
| `tab_at(x)` | Ang tab sa ilalim ng column na *x* |

## Mga event

| Event | Kailan | Handler |
|---|---|---|
| `TabSelected(index)` | May pinindot na tab | `on_tab_selected` |
| `TabClosing(index)` | Na-click ang `×` nito | `on_tab_closing` |
| `TabMoved(old, new)` | Na-drag ang hawak na tab lampas sa kalahati ng katabi nito | `on_tab_moved` |

Nagbubukas ang right-click ng menu na may *Isara*, *Isara ang lahat* at *Isara ang iba*, na humihingi ng
mga utos na `CloseTab`, `CloseAllTabs` at `CloseOtherTabs` (`navml.widgets.tab_strip.commands`) mula sa strip palabas:
ang window ang humahawak sa mga ito. Nag-i-scroll ang wheel ng mouse at ang mga arrow sa hilerang masyadong mahaba
para sa lapad.

## Tingnan din

- [`TabStrip` sa sanggunian ng library](../../../reference/navml/widgets/tab_strip/tab_strip.md#tabstrip)
- [TabView](tab-view.md), [WindowStrip](window-strip.md), [Window](window.md)
- [Mga event, utos at key](../05-events-commands-keys.md)
