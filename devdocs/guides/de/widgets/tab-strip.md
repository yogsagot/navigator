<!-- source: 2c764be8188a -->
# TabStrip

Eine Reihe von Reitern, einer pro Dokument, jeder mit seinem eigenen Schließzeichen: was ein Editorfenster über
seinem Text zeigt. Anders als ein [TabView](tab-view.md) besitzt sie keine Seiten. Sie hält Beschriftungen und meldet
als Ereignisse, was die Maus verlangt hat; das Fenster, in dem sie sitzt, wechselt, schließt und ordnet seine
Dokumente um.

![Ein Fenster mit einer Reihe aus drei Reitern, der zweite als ungespeichert markiert](../../en/widgets/shots/tab-strip.svg)

## In Markup

`items` ist ein Tupel aus `TabItem`s, aus Python gesetzt; das Markup platziert die Leiste und behandelt ihre
Ereignisse.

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

## Eigenschaften

| Eigenschaft | Standard | Bedeutung |
|---|---|---|
| `items` | `()` | Die Reiter, von links nach rechts, als `TabItem`s. Ersetzen Sie das Tupel, um es zu ändern. |
| `current` | `-1` | Der Index des aktuellen Reiters; `-1` für keinen. |
| `first` | `0` | Der erste sichtbare Reiter, für eine Reihe, die zu lang für ihre Breite ist. |

Ein `TabItem` besteht aus `caption`, `marked` (ungespeichert: ein `☼` vor dem Namen) und `tooltip`.

Teile: `::tab` (`:selected` am aktuellen), `::close`, `::mark`, `::arrow`.

| Methode | Wirkung |
|---|---|
| `reveal(index)` | Scrollt so, dass der Reiter *index* sichtbar ist |
| `scroll(delta)` | Verschiebt die Reihe um *delta* Reiter |
| `tab_at(x)` | Der Reiter unter Spalte *x* |

## Ereignisse

| Ereignis | Wann | Handler |
|---|---|---|
| `TabSelected(index)` | Ein Reiter wird gedrückt | `on_tab_selected` |
| `TabClosing(index)` | Sein `×` wird angeklickt | `on_tab_closing` |
| `TabMoved(old, new)` | Ein gehaltener Reiter wird über die Hälfte eines Nachbarn hinaus gezogen | `on_tab_moved` |

Ein Rechtsklick öffnet ein Menü mit *Schließen*, *Alle schließen* und *Alle bis auf diesen schließen*, die von der
Leiste aus nach außen die Befehle `CloseTab`, `CloseAllTabs` und `CloseOtherTabs` (`navml.widgets.tab_strip.commands`)
anfordern: Das Fenster behandelt sie. Das Mausrad und die Pfeile scrollen eine Reihe, die zu lang für die Breite ist.

## Siehe auch

- [`TabStrip` in der Bibliotheksreferenz](../../../reference/navml/widgets/tab_strip/tab_strip.md#tabstrip)
- [TabView](tab-view.md), [WindowStrip](window-strip.md), [Window](window.md)
- [Ereignisse, Befehle und Tasten](../05-events-commands-keys.md)
