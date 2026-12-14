<!-- source: 2c764be8188a -->
# TabStrip

Una fila di schede, una per documento, ciascuna con il proprio segno di chiusura: ciò che una finestra dell'editor
mostra sopra il suo testo. A differenza di un [TabView](tab-view.md) non possiede pagine. Contiene didascalie e
comunica con degli eventi ciò che il mouse ha chiesto; la finestra in cui si trova cambia, chiude e riordina i suoi
documenti.

![Una finestra con una fila di tre schede, la seconda segnata come non salvata](../../en/widgets/shots/tab-strip.svg)

## Nel markup

`items` è una tupla di `TabItem`, impostata da Python; il markup posiziona la striscia e ne gestisce gli eventi.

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

## Proprietà

| Proprietà | Predefinito | Che cos'è |
|---|---|---|
| `items` | `()` | Le schede, da sinistra a destra, come `TabItem`. Sostituisci la tupla per cambiarla. |
| `current` | `-1` | L'indice della scheda corrente; `-1` per nessuna. |
| `first` | `0` | La prima scheda visibile, per una fila troppo lunga per la sua larghezza. |

Un `TabItem` è `caption`, `marked` (non salvato: un `☼` prima del nome) e `tooltip`.

Parti: `::tab` (`:selected` su quella corrente), `::close`, `::mark`, `::arrow`.

| Metodo | Cosa fa |
|---|---|
| `reveal(index)` | Scorre in modo che la scheda *index* sia visibile |
| `scroll(delta)` | Sposta la fila di *delta* schede |
| `tab_at(x)` | La scheda sotto la colonna *x* |

## Eventi

| Evento | Quando | Gestore |
|---|---|---|
| `TabSelected(index)` | Viene premuta una scheda | `on_tab_selected` |
| `TabClosing(index)` | Si fa clic sulla sua `×` | `on_tab_closing` |
| `TabMoved(old, new)` | Una scheda tenuta premuta viene trascinata oltre metà di una vicina | `on_tab_moved` |

Un clic destro apre un menu con *Chiudi*, *Chiudi tutte* e *Chiudi le altre*, che richiedono i comandi `CloseTab`,
`CloseAllTabs` e `CloseOtherTabs` (`navml.widgets.tab_strip.commands`) dalla striscia verso l'esterno: li gestisce la
finestra. La rotellina e le frecce scorrono una fila troppo lunga per la larghezza.

## Vedi anche

- [`TabStrip` nel riferimento della libreria](../../../reference/navml/widgets/tab_strip/tab_strip.md#tabstrip)
- [TabView](tab-view.md), [WindowStrip](window-strip.md), [Window](window.md)
- [Eventi, comandi e tasti](../05-events-commands-keys.md)
