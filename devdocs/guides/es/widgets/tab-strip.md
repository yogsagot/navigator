<!-- source: 2c764be8188a -->
# TabStrip

Una fila de pestañas, una por documento, cada una con su propia marca de cierre: lo que una ventana del editor muestra
sobre su texto. A diferencia de un [TabView](tab-view.md), no posee páginas. Contiene títulos y comunica como eventos
lo que pidió el ratón; la ventana en la que está cambia, cierra y reordena sus documentos.

![Una ventana con una fila de tres pestañas, la segunda marcada como no guardada](../../en/widgets/shots/tab-strip.svg)

## En el marcado

`items` es una tupla de `TabItem`, asignada desde Python; el marcado coloca la tira y maneja sus eventos.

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

| Propiedad | Predeterminado | Qué es |
|---|---|---|
| `items` | `()` | Las pestañas, de izquierda a derecha, como `TabItem`. Reemplace la tupla para cambiarlas. |
| `current` | `-1` | El índice de la pestaña actual; `-1` para ninguna. |
| `first` | `0` | La primera pestaña visible, para una fila demasiado larga para su ancho. |

Un `TabItem` es `caption`, `marked` (no guardado: un `☼` antes del nombre) y `tooltip`.

Partes: `::tab` (`:selected` en la actual), `::close`, `::mark`, `::arrow`.

| Método | Qué hace |
|---|---|
| `reveal(index)` | Desplaza la fila para que la pestaña *index* quede visible |
| `scroll(delta)` | Mueve la fila *delta* pestañas |
| `tab_at(x)` | La pestaña bajo la columna *x* |

## Eventos

| Evento | Cuándo | Manejador |
|---|---|---|
| `TabSelected(index)` | Se pulsa una pestaña | `on_tab_selected` |
| `TabClosing(index)` | Se hace clic en su `×` | `on_tab_closing` |
| `TabMoved(old, new)` | Una pestaña sujeta se arrastra más allá de la mitad de una vecina | `on_tab_moved` |

Un clic derecho abre un menú con *Cerrar*, *Cerrar todas* y *Cerrar las demás*, que piden los comandos `CloseTab`,
`CloseAllTabs` y `CloseOtherTabs` (`navml.widgets.tab_strip.commands`) desde la tira hacia fuera: la ventana los
maneja. La rueda y las flechas desplazan una fila demasiado larga para el ancho.

## Véase también

- [`TabStrip` en la referencia de la biblioteca](../../../reference/navml/widgets/tab_strip/tab_strip.md#tabstrip)
- [TabView](tab-view.md), [WindowStrip](window-strip.md), [Window](window.md)
- [Eventos, comandos y teclas](../05-events-commands-keys.md)
