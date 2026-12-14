<!-- source: 2c764be8188a -->
# TabStrip

Ряд вкладок, по одній на документ, кожна зі своєю позначкою закриття: те, що вікно редактора показує над своїм
текстом. На відміну від [TabView](tab-view.md), сторінок він не має. Він тримає надписи й повідомляє подіями, чого
попросила миша; вікно, у якому він стоїть, перемикає, закриває та переставляє свої документи.

![Вікно з рядом із трьох вкладок, друга позначена як незбережена](../../en/widgets/shots/tab-strip.svg)

## У розмітці

`items` -- це кортеж `TabItem`, який задається з Python; розмітка розміщує смугу й обробляє її події.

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

## У Python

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

## Властивості

| Властивість | Типово | Що це |
|---|---|---|
| `items` | `()` | Вкладки зліва направо, як `TabItem`. Щоб змінити, замініть кортеж. |
| `current` | `-1` | Індекс поточної вкладки; `-1` -- жодної. |
| `first` | `0` | Перша видима вкладка, для ряду, задовгого для своєї ширини. |

`TabItem` -- це `caption`, `marked` (незбережений: `☼` перед назвою) і `tooltip`.

Частини: `::tab` (`:selected` на поточній), `::close`, `::mark`, `::arrow`.

| Метод | Що робить |
|---|---|
| `reveal(index)` | Прокручує так, щоб вкладку *index* було видно |
| `scroll(delta)` | Зсуває ряд на *delta* вкладок |
| `tab_at(x)` | Вкладка під стовпцем *x* |

## Події

| Подія | Коли | Обробник |
|---|---|---|
| `TabSelected(index)` | Натиснуто вкладку | `on_tab_selected` |
| `TabClosing(index)` | Клацнуто її `×` | `on_tab_closing` |
| `TabMoved(old, new)` | Утримувану вкладку перетягнуто далі за половину сусідньої | `on_tab_moved` |

Клацання правою кнопкою миші відкриває меню з пунктами *Закрити*, *Закрити всі* і *Закрити інші*, які запитують
команди `CloseTab`, `CloseAllTabs` і `CloseOtherTabs` (`navml.widgets.tab_strip.commands`) від смуги назовні:
обробляє їх вікно. Коліщатко й стрілки прокручують ряд, задовгий для своєї ширини.

## Див. також

- [`TabStrip` у довіднику бібліотеки](../../../reference/navml/widgets/tab_strip/tab_strip.md#tabstrip)
- [TabView](tab-view.md), [WindowStrip](window-strip.md), [Window](window.md)
- [Події, команди та клавіші](../05-events-commands-keys.md)
