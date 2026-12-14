<!-- source: 2c764be8188a -->
# TabStrip

Ред језичака, по један за сваки документ, сваки са сопственом ознаком за затварање: оно што прозор уређивача приказује
изнад свог текста. За разлику од [TabView](tab-view.md), не поседује странице. Држи натписе и догађајима јавља шта је
миш тражио; прозор у коме стоји смењује, затвара и преуређује своје документе.

![Прозор са редом од три језичка, други означен као несачуван](../../en/widgets/shots/tab-strip.svg)

## У означавању

`items` је торка записа `TabItem`, постављена из Python-а; означавање поставља траку и обрађује њене догађаје.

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

## У Python-у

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

## Својства

| Својство | Подразумевано | Шта је |
|---|---|---|
| `items` | `()` | Језичци, слева надесно, као записи `TabItem`. Да бисте их променили, замените торку. |
| `current` | `-1` | Индекс текућег језичка; `-1` ако га нема. |
| `first` | `0` | Први видљиви језичак, за ред предугачак за своју ширину. |

`TabItem` чине `caption`, `marked` (несачуван: `☼` испред имена) и `tooltip`.

Делови: `::tab` (`:selected` на текућем), `::close`, `::mark`, `::arrow`.

| Метода | Шта ради |
|---|---|
| `reveal(index)` | Помера ред тако да језичак *index* буде видљив |
| `scroll(delta)` | Помера ред за *delta* језичака |
| `tab_at(x)` | Језичак под колоном *x* |

## Догађаји

| Догађај | Када | Руковалац |
|---|---|---|
| `TabSelected(index)` | Језичак је притиснут | `on_tab_selected` |
| `TabClosing(index)` | Кликнуто је на његов `×` | `on_tab_closing` |
| `TabMoved(old, new)` | Задржани језичак је превучен преко половине суседа | `on_tab_moved` |

Десни клик отвара мени са ставкама *Затвори*, *Затвори све* и *Затвори остале*, које траже наредбе `CloseTab`,
`CloseAllTabs` и `CloseOtherTabs` (`navml.widgets.tab_strip.commands`) од траке навише: прозор их обрађује. Точкић
миша и стрелице померају ред предугачак за ширину.

## Видети такође

- [`TabStrip` у референтном приручнику библиотеке](../../../reference/navml/widgets/tab_strip/tab_strip.md#tabstrip)
- [TabView](tab-view.md), [WindowStrip](window-strip.md), [Window](window.md)
- [Догађаји, наредбе и тастери](../05-events-commands-keys.md)
