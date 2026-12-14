<!-- source: f217fd9d443a -->
# WindowStrip

Окна [Desktop](desktop.md) в одну строку, по номерам, верхнее отмечено; щелчок по окну выводит его вперёд, а колесо
перебирает их. Navigator помещает её в правый конец своей строки меню. Пока окон меньше двух, она ничего не рисует:
единственное окно никогда не скрыто из виду.

![Строка меню с полосой окон в правом конце над тремя окнами](../../en/widgets/shots/window-strip.svg)

## В разметке

```nml
from navml.widgets.desktop import Desktop
from navml.widgets.menu.menu_bar import MenuBar
from navml.widgets.window_strip import WindowStrip

#: A menu bar over a desktop, the windows listed at the bar's right end.
Screen:
    Desktop:
        id: desktop
        y: 1
        anchors:
            left: 0
            right: 0
            bottom: 0

    MenuBar:
        id: menu
        y: 0
        height: 1
        anchors:
            left: 0
            right: 0

    WindowStrip:
        desktop: desktop
        labels: True
        align: "right"
        y: 0
        height: 1
        anchors:
            left: 10
            right: 1
```

Полоса идёт после строки меню, чтобы рисоваться поверх неё.

## На Python

<!-- shot: 60x12 -->
```python
from navkit.widget import Widget
from navml.widgets import Desktop, Window
from navml.widgets.menu.menu_bar import MenuBar
from navml.widgets.window_strip import WindowStrip


def example() -> Widget:
    screen = Widget()
    desktop = Desktop(parent=screen)
    desktop.pin_rect(0, 1, 60, 11)
    for k, title in enumerate(("Notes", "Log", "Bookmarks")):
        desktop.open(Window(title=title, x=2 + 6 * k, y=1 + 2 * k, width=30, height=6))
    bar = MenuBar(parent=screen)
    bar.pin_rect(0, 0, 60, 1)
    bar.add_submenu("~F~ile")
    # Bound, not assigned: a plain parent lays an assigned rectangle out to its own size.
    strip = WindowStrip(parent=screen)
    strip.pin_rect(10, 0, 49, 1)
    strip.desktop = desktop
    strip.labels = True
    strip.align = "right"
    return screen
```

## Свойства

| Свойство | По умолчанию | Что это |
|---|---|---|
| `desktop` | `None` | Рабочий стол, окна которого перечисляются. |
| `labels` | `False` | Несёт ли ярлык после номера `short_name()` окна. |
| `align` | `"left"` | К какому концу своей ширины прижимаются ярлыки: `"left"` или `"right"`. |

Имена, слишком длинные для ширины, равномерно укорачиваются, вплоть до одних номеров; то, что всё равно не
помещается, подсчитывается в конце как `+3`. Подсказка ярлыка — полное имя его окна и клавиша, которая выводит его
вперёд.

Её части для таблицы стилей: `WindowStrip::chip` и `WindowStrip::number`, каждая с `:selected` для верхнего окна.

## События и клавиши

Клавиш она не принимает. Щелчок по ярлыку активирует это окно; колесо над полосой выводит вперёд следующий или
предыдущий номер, по кругу от последнего к первому.

## См. также

- [`WindowStrip` в справочнике по библиотеке](../../../reference/navml/widgets/window_strip/window_strip.md#windowstrip)
- [Desktop](desktop.md), [Window](window.md), [WindowList](window-list.md)
- [Окна и меню](../10-windows-and-menus.md)
