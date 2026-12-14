<!-- source: 2c764be8188a -->
# TabStrip

Ред от раздели, по един за документ, всеки със собствен знак за затваряне: това, което прозорецът на редактора
показва над текста си. За разлика от [TabView](tab-view.md), той не притежава страници. Той съдържа надписи и
съобщава със събития какво е поискала мишката; прозорецът, в който стои, превключва, затваря и пренарежда своите
документи.

![Прозорец с ред от три раздела, вторият отбелязан като незаписан](../../en/widgets/shots/tab-strip.svg)

## В маркирането

`items` е кортеж от `TabItem`, зададен от Python; маркирането поставя лентата и обработва събитията ѝ.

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

## В Python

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

| Свойство | По подразбиране | Какво е |
|---|---|---|
| `items` | `()` | Разделите, отляво надясно, като `TabItem`. Заменете кортежа, за да го промените. |
| `current` | `-1` | Индексът на текущия раздел; `-1` за никой. |
| `first` | `0` | Първият видим раздел, за ред, твърде дълъг за ширината си. |

`TabItem` се състои от `caption`, `marked` (незаписан: `☼` пред името) и `tooltip`.

Части: `::tab` (`:selected` на текущия), `::close`, `::mark`, `::arrow`.

| Метод | Какво прави |
|---|---|
| `reveal(index)` | Превърта така, че разделът *index* да се вижда |
| `scroll(delta)` | Премества реда с *delta* раздела |
| `tab_at(x)` | Разделът под колона *x* |

## Събития

| Събитие | Кога | Обработчик |
|---|---|---|
| `TabSelected(index)` | Натиснат е раздел | `on_tab_selected` |
| `TabClosing(index)` | Щракнато е неговото `×` | `on_tab_closing` |
| `TabMoved(old, new)` | Задържан раздел е влачен отвъд половината на съседен | `on_tab_moved` |

Щракване с десния бутон отваря меню с *Затваряне*, *Затваряне на всички* и *Затваряне на другите*, които искат
командите `CloseTab`, `CloseAllTabs` и `CloseOtherTabs` (`navml.widgets.tab_strip.commands`) от лентата навън:
прозорецът ги обработва. Колелцето на мишката и стрелките превъртат ред, твърде дълъг за ширината.

## Вижте също

- [`TabStrip` в справочника на библиотеката](../../../reference/navml/widgets/tab_strip/tab_strip.md#tabstrip)
- [TabView](tab-view.md), [WindowStrip](window-strip.md), [Window](window.md)
- [Събития, команди и клавиши](../05-events-commands-keys.md)
