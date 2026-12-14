<!-- source: 2c764be8188a -->
# TabStrip

Una fila de pestanyes, una per document, cadascuna amb la seva marca de tancar: el que mostra una finestra de l'editor
damunt del text. A diferència d'un [TabView](tab-view.md), no té pàgines pròpies. Conté rètols i comunica amb
esdeveniments el que ha demanat el ratolí; la finestra on és canvia, tanca i reordena els seus documents.

![Una finestra amb una fila de tres pestanyes, la segona marcada com a no desada](../../en/widgets/shots/tab-strip.svg)

## En marcatge

`items` és una tupla de `TabItem`, assignada des de Python; el marcatge col·loca la franja i en gestiona els
esdeveniments.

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

## En Python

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

## Propietats

| Propietat | Per defecte | Què és |
|---|---|---|
| `items` | `()` | Les pestanyes, d'esquerra a dreta, com a `TabItem`. Substituïu la tupla per canviar-la. |
| `current` | `-1` | L'índex de la pestanya actual; `-1` si no n'hi ha cap. |
| `first` | `0` | La primera pestanya visible, per a una fila massa llarga per a la seva amplada. |

Un `TabItem` és `caption`, `marked` (no desat: un `☼` davant del nom) i `tooltip`.

Parts: `::tab` (`:selected` a l'actual), `::close`, `::mark`, `::arrow`.

| Mètode | Què fa |
|---|---|
| `reveal(index)` | Desplaça la fila perquè la pestanya *index* sigui visible |
| `scroll(delta)` | Mou la fila *delta* pestanyes |
| `tab_at(x)` | La pestanya sota la columna *x* |

## Esdeveniments

| Esdeveniment | Quan | Gestor |
|---|---|---|
| `TabSelected(index)` | Es prem una pestanya | `on_tab_selected` |
| `TabClosing(index)` | Es fa clic a la seva `×` | `on_tab_closing` |
| `TabMoved(old, new)` | Una pestanya agafada s'arrossega més enllà de la meitat d'una veïna | `on_tab_moved` |

Un clic amb el botó dret obre un menú amb *Tanca*, *Tanca-les totes* i *Tanca les altres*, que demanen les ordres
`CloseTab`, `CloseAllTabs` i `CloseOtherTabs` (`navml.widgets.tab_strip.commands`) des de la franja cap enfora: les
gestiona la finestra. La roda del ratolí i les fletxes desplacen una fila massa llarga per a l'amplada.

## Vegeu també

- [`TabStrip` a la referència de la biblioteca](../../../reference/navml/widgets/tab_strip/tab_strip.md#tabstrip)
- [TabView](tab-view.md), [WindowStrip](window-strip.md), [Window](window.md)
- [Esdeveniments, ordres i tecles](../05-events-commands-keys.md)
