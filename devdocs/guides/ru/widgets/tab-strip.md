<!-- source: 2c764be8188a -->
# TabStrip

Ряд вкладок, по одной на документ, у каждой свой значок закрытия: то, что окно редактора показывает над своим
текстом. В отличие от [TabView](tab-view.md), он не владеет страницами. Он хранит заголовки и сообщает событиями, о
чём попросила мышь; окно, в котором он стоит, переключает, закрывает и переупорядочивает свои документы.

![Окно с рядом из трёх вкладок, вторая отмечена как несохранённая](../../en/widgets/shots/tab-strip.svg)

## В разметке

`items` -- кортеж из `TabItem`, задаваемый из Python; разметка размещает полосу и обрабатывает её события.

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

## На Python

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

## Свойства

| Свойство | По умолчанию | Что это |
|---|---|---|
| `items` | `()` | Вкладки, слева направо, как `TabItem`. Чтобы изменить, замените кортеж. |
| `current` | `-1` | Индекс текущей вкладки; `-1` -- никакой. |
| `first` | `0` | Первая видимая вкладка, для ряда, слишком длинного для своей ширины. |

`TabItem` -- это `caption`, `marked` (не сохранено: `☼` перед именем) и `tooltip`.

Части: `::tab` (`:selected` на текущей), `::close`, `::mark`, `::arrow`.

| Метод | Что делает |
|---|---|
| `reveal(index)` | Прокручивает так, чтобы вкладка *index* была видна |
| `scroll(delta)` | Сдвигает ряд на *delta* вкладок |
| `tab_at(x)` | Вкладка под столбцом *x* |

## События

| Событие | Когда | Обработчик |
|---|---|---|
| `TabSelected(index)` | Нажата вкладка | `on_tab_selected` |
| `TabClosing(index)` | Щёлкнут её `×` | `on_tab_closing` |
| `TabMoved(old, new)` | Удерживаемую вкладку перетащили дальше половины соседней | `on_tab_moved` |

Щелчок правой кнопкой открывает меню из пунктов *Закрыть*, *Закрыть все* и *Закрыть остальные*, которые запрашивают
команды `CloseTab`, `CloseAllTabs` и `CloseOtherTabs` (`navml.widgets.tab_strip.commands`) от полосы наружу:
обрабатывает их окно. Колесо и стрелки прокручивают ряд, слишком длинный для своей ширины.

## См. также

- [`TabStrip` в справочнике по библиотеке](../../../reference/navml/widgets/tab_strip/tab_strip.md#tabstrip)
- [TabView](tab-view.md), [WindowStrip](window-strip.md), [Window](window.md)
- [События, команды и клавиши](../05-events-commands-keys.md)
