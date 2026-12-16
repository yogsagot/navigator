<!-- source: 2c764be8188a -->
# TabStrip

Ред јазичиња, по едно за документ, секое со своја ознака за затворање: она што прозорецот на уредувачот го прикажува над својот текст. За разлика од [TabView](tab-view.md), не поседува страници. Содржи натписи и преку настани кажува што побарал глушецот; прозорецот во кој стои ги менува, затвора и преуредува своите документи.

![Прозорец со ред од три јазичиња, второто означено како незачувано](../../en/widgets/shots/tab-strip.svg)

## Во јазикот за означување

`items` е торка (tuple) од `TabItem`, поставена од Python; јазикот за означување ја поставува лентата и ракува со нејзините настани.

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

## Во Python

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

| Својство | Основно | Што е |
|---|---|---|
| `items` | `()` | Јазичињата, од лево кон десно, како `TabItem`. Заменете ја торката за да ја промените. |
| `current` | `-1` | Индексот на тековното јазиче; `-1` ако нема. |
| `first` | `0` | Првото видливо јазиче, за ред што е предолг за својата ширина. |

`TabItem` е `caption`, `marked` (незачувано: `☼` пред името) и `tooltip`.

Делови: `::tab` (`:selected` на тековното), `::close`, `::mark`, `::arrow`.

| Метод | Што прави |
|---|---|
| `reveal(index)` | Лизга така што јазичето *index* да е видливо |
| `scroll(delta)` | Го поместува редот за *delta* јазичиња |
| `tab_at(x)` | Јазичето под колоната *x* |

## Настани

| Настан | Кога | Ракувач |
|---|---|---|
| `TabSelected(index)` | Јазичето е притиснато | `on_tab_selected` |
| `TabClosing(index)` | Се кликнува неговиот `×` | `on_tab_closing` |
| `TabMoved(old, new)` | Задржано јазиче е довлечено преку половина од соседот | `on_tab_moved` |

Десен клик отвора мени со *Затвори*, *Затвори ги сите* и *Затвори ги останатите*, кои ги бараат командите `CloseTab`, `CloseAllTabs` и `CloseOtherTabs` (`navml.widgets.tab_strip.commands`) од лентата нанадвор: со нив ракува прозорецот. Тркалцето и стрелките лизгаат ред што е предолг за ширината.

## Видете исто така

- [`TabStrip` во референцата за библиотеката](../../../reference/navml/widgets/tab_strip/tab_strip.md#tabstrip)
- [TabView](tab-view.md), [WindowStrip](window-strip.md), [Window](window.md)
- [Настани, команди и тастери](../05-events-commands-keys.md)
