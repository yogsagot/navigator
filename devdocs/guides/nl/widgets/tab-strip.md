<!-- source: 2c764be8188a -->
# TabStrip

Een rij tabbladen, één per document, elk met een eigen sluitteken: wat een editorvenster boven zijn tekst toont.
Anders dan een [TabView](tab-view.md) bezit hij geen pagina's. Hij bevat opschriften en meldt met events wat de muis
vroeg; het venster waarin hij staat wisselt, sluit en herschikt zijn documenten.

![Een venster met een rij van drie tabbladen, het tweede gemarkeerd als niet opgeslagen](../../en/widgets/shots/tab-strip.svg)

## In opmaak

`items` is een tuple van `TabItem`s, gezet vanuit Python; de opmaak plaatst de strook en handelt haar events af.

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

## Eigenschappen

| Eigenschap | Standaard | Wat het is |
|---|---|---|
| `items` | `()` | De tabbladen, van links naar rechts, als `TabItem`s. Vervang de tuple om ze te wijzigen. |
| `current` | `-1` | De index van het huidige tabblad; `-1` voor geen. |
| `first` | `0` | Het eerste tabblad in beeld, voor een rij die te lang is voor zijn breedte. |

Een `TabItem` is `caption`, `marked` (niet opgeslagen: een `☼` voor de naam) en `tooltip`.

Delen: `::tab` (`:selected` op het huidige), `::close`, `::mark`, `::arrow`.

| Methode | Wat het doet |
|---|---|
| `reveal(index)` | Scrollt zodat tabblad *index* in beeld is |
| `scroll(delta)` | Verschuift de rij *delta* tabbladen |
| `tab_at(x)` | Het tabblad onder kolom *x* |

## Events

| Event | Wanneer | Handler |
|---|---|---|
| `TabSelected(index)` | Een tabblad wordt ingedrukt | `on_tab_selected` |
| `TabClosing(index)` | Op zijn `×` wordt geklikt | `on_tab_closing` |
| `TabMoved(old, new)` | Een vastgehouden tabblad wordt voorbij de helft van een buur gesleept | `on_tab_moved` |

Een rechtsklik opent een menu met *Sluiten*, *Alles sluiten* en *Overige sluiten*, die vanaf de strook naar buiten om
de opdrachten `CloseTab`, `CloseAllTabs` en `CloseOtherTabs` (`navml.widgets.tab_strip.commands`) vragen: het venster
handelt ze af. Het wieltje en de pijlen scrollen een rij die te lang is voor de breedte.

## Zie ook

- [`TabStrip` in de bibliotheekreferentie](../../../reference/navml/widgets/tab_strip/tab_strip.md#tabstrip)
- [TabView](tab-view.md), [WindowStrip](window-strip.md), [Window](window.md)
- [Events, opdrachten en toetsen](../05-events-commands-keys.md)
