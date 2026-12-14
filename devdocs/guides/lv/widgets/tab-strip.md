<!-- source: 2c764be8188a -->
# TabStrip

Ciļņu rinda, viena katram dokumentam, katrai sava aizvēršanas zīme: tas, ko redaktora logs rāda virs sava teksta.
Atšķirībā no [TabView](tab-view.md) tai nepieder lapas. Tā tur parakstus un ar notikumiem paziņo, ko prasīja pele;
logs, kurā tā atrodas, pārslēdz, aizver un pārkārto savus dokumentus.

![Logs ar trīs ciļņu rindu, otrā atzīmēta kā nesaglabāta](../../en/widgets/shots/tab-strip.svg)

## Iezīmēšanā

`items` ir `TabItem` kortežs, iestatīts no Python; iezīmēšana izvieto joslu un apstrādā tās notikumus.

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

## Īpašības

| Īpašība | Noklusējums | Kas tā ir |
|---|---|---|
| `items` | `()` | Cilnes no kreisās uz labo kā `TabItem`. Lai to mainītu, aizstājiet kortežu. |
| `current` | `-1` | Pašreizējās cilnes indekss; `-1`, ja tādas nav. |
| `first` | `0` | Pirmā redzamā cilne rindai, kas ir par garu savam platumam. |

`TabItem` ir `caption`, `marked` (nesaglabāts: `☼` pirms nosaukuma) un `tooltip`.

Daļas: `::tab` (`:selected` pašreizējai), `::close`, `::mark`, `::arrow`.

| Metode | Ko tā dara |
|---|---|
| `reveal(index)` | Ritina, lai cilne *index* būtu redzama |
| `scroll(delta)` | Pārbīda rindu par *delta* cilnēm |
| `tab_at(x)` | Cilne zem kolonnas *x* |

## Notikumi

| Notikums | Kad | Apstrādātājs |
|---|---|---|
| `TabSelected(index)` | Cilne tiek nospiesta | `on_tab_selected` |
| `TabClosing(index)` | Tiek noklikšķināts tās `×` | `on_tab_closing` |
| `TabMoved(old, new)` | Turēta cilne tiek pavilkta pāri pusei kaimiņa | `on_tab_moved` |

Labais klikšķis atver izvēlni ar *Aizvērt*, *Aizvērt visas* un *Aizvērt citas*, kas no joslas uz āru prasa komandas
`CloseTab`, `CloseAllTabs` un `CloseOtherTabs` (`navml.widgets.tab_strip.commands`): tās apstrādā logs. Ritenītis
un bultiņas ritina rindu, kas ir par garu platumam.

## Skatīt arī

- [`TabStrip` bibliotēkas rokasgrāmatā](../../../reference/navml/widgets/tab_strip/tab_strip.md#tabstrip)
- [TabView](tab-view.md), [WindowStrip](window-strip.md), [Window](window.md)
- [Notikumi, komandas un taustiņi](../05-events-commands-keys.md)
