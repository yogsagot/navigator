<!-- source: 2c764be8188a -->
# TabStrip

Unha fila de lapelas, unha por documento, cada unha coa súa propia marca de peche: o que mostra unha xanela do editor
enriba do seu texto. A diferenza dun [TabView](tab-view.md), non posúe páxinas. Contén rótulos e comunica como eventos
o que pediu o rato; a xanela na que está alterna, pecha e reordena os seus documentos.

![Unha xanela cunha fila de tres lapelas, a segunda marcada como non gardada](../../en/widgets/shots/tab-strip.svg)

## En marcado

`items` é unha tupla de `TabItem`, asignada desde Python; o marcado coloca a barra e manexa os seus eventos.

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

## Propiedades

| Propiedade | Por defecto | Que é |
|---|---|---|
| `items` | `()` | As lapelas, de esquerda a dereita, como `TabItem`. Substitúa a tupla para cambiala. |
| `current` | `-1` | O índice da lapela actual; `-1` para ningunha. |
| `first` | `0` | A primeira lapela á vista, para unha fila demasiado longa para a súa anchura. |

Un `TabItem` é `caption`, `marked` (non gardado: un `☼` diante do nome) e `tooltip`.

Partes: `::tab` (`:selected` na actual), `::close`, `::mark`, `::arrow`.

| Método | Que fai |
|---|---|
| `reveal(index)` | Despraza para que a lapela *index* quede á vista |
| `scroll(delta)` | Move a fila *delta* lapelas |
| `tab_at(x)` | A lapela baixo a columna *x* |

## Eventos

| Evento | Cando | Manexador |
|---|---|---|
| `TabSelected(index)` | Prémese unha lapela | `on_tab_selected` |
| `TabClosing(index)` | Faise clic no seu `×` | `on_tab_closing` |
| `TabMoved(old, new)` | Unha lapela suxeita arrástrase máis aló da metade dunha veciña | `on_tab_moved` |

Un clic co botón dereito abre un menú con *Pechar*, *Pechar todas* e *Pechar as outras*, que piden as ordes
`CloseTab`, `CloseAllTabs` e `CloseOtherTabs` (`navml.widgets.tab_strip.commands`) desde a barra cara a fóra: a xanela
manéxaas. A roda do rato e as frechas desprazan unha fila demasiado longa para a anchura.

## Vexa tamén

- [`TabStrip` na referencia da biblioteca](../../../reference/navml/widgets/tab_strip/tab_strip.md#tabstrip)
- [TabView](tab-view.md), [WindowStrip](window-strip.md), [Window](window.md)
- [Eventos, ordes e teclas](../05-events-commands-keys.md)
