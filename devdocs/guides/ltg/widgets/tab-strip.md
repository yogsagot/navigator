<!-- source: 2c764be8188a -->
# TabStrip

Šķierkļu rinda, vīna šķierkle kotram dokumentam, kotrai sova aiztaiseišonys zeime: tys, kū redaktora lūgs ruoda viers
sova teksta. Ataškireigi nu [TabView](tab-view.md) jai nav sovu lopu. Jei tur parokstus i nūtykumūs pasoka, kū prasēja
pele; lūgs, kurā jei atsarūn, puorslēdz, aiztaisa i puorkuortoj sovus dokumentus.

![Lūgs ar treju šķierkļu rindu, ūtrei atzeimāts, ka ir naglobuota](../../en/widgets/shots/tab-strip.svg)

## Īzeimēšonā

`items` ir `TabItem` kortežs, kū īstota nu Python; īzeimēšona izvītoj jūslu i apstruoduoj juos nūtykumus.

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

## Python kodā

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

## Eipašeibys

| Eipašeiba | Nūklusiejums | Kas tys ir |
|---|---|---|
| `items` | `()` | Šķierklis nu kreisuos iz lobū kai `TabItem`. Kab maineitu, aizstuojit kortežu. |
| `current` | `-1` | Teikušuos šķierklis indekss; `-1`, ka nivīnys. |
| `first` | `0` | Pyrmuo radzamuo šķierkle, ka rinda ir garuoka par sovu plotumu. |

`TabItem` ir `caption`, `marked` (naglobuots: `☼` pyrma vuorda) i `tooltip`.

Daļys: `::tab` (`:selected` teikušajai), `::close`, `::mark`, `::arrow`.

| Metode | Kū dora |
|---|---|
| `reveal(index)` | Ritynuot, kab šķierkle *index* byutu radzama |
| `scroll(delta)` | Puorvītuot rindu par *delta* šķierklem |
| `tab_at(x)` | Šķierkle zam kolonys *x* |

## Nūtykumi

| Nūtykums | Kod | Apstruoduotuojs |
|---|---|---|
| `TabSelected(index)` | Šķierkle nūspīsta | `on_tab_selected` |
| `TabClosing(index)` | Nūklikšķynuots juos `×` | `on_tab_closing` |
| `TabMoved(old, new)` | Turāta šķierkle pavylkta tuoļuok par pusi kaimiņa | `on_tab_moved` |

Lobuo klikšķs attaisa izvieļni ar *Aiztaiseit*, *Aiztaiseit vysus* i *Aiztaiseit cytus*, kurys nu jūslys iz uorpusi prosa komandys
`CloseTab`, `CloseAllTabs` i `CloseOtherTabs` (`navml.widgets.tab_strip.commands`): jūs apstruoduoj lūgs. Pelis
ritenis i bultys ritynoj rindu, kas ir garuoka par plotumu.

## Verīs ari

- [`TabStrip` bibliotekys rūkysgruomotā](../../../reference/navml/widgets/tab_strip/tab_strip.md#tabstrip)
- [TabView](tab-view.md), [WindowStrip](window-strip.md), [Window](window.md)
- [Nūtykumi, komandys i tausteni](../05-events-commands-keys.md)
