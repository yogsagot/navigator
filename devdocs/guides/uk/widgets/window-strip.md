<!-- source: f217fd9d443a -->
# WindowStrip

Вікна [Desktop](desktop.md) в одному рядку, за номерами, з позначеним верхнім; клацання по одному з них виводить його наперед, а коліщатко перебирає їх. Navigator розміщує її в правому кінці свого рядка меню. Поки вікон менше двох, вона нічого не малює, бо одне вікно ніколи не буває поза полем зору.

![Рядок меню зі смугою вікон у правому кінці, над трьома вікнами](../../en/widgets/shots/window-strip.svg)

## У розмітці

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

Смуга йде після рядка меню, тож малюється поверх нього.

## У Python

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

## Властивості

| Властивість | Типово | Що це |
|---|---|---|
| `desktop` | `None` | Робочий стіл, вікна якого показано. |
| `labels` | `False` | Чи несе чип після номера `short_name()` вікна. |
| `align` | `"left"` | До якого кінця своєї ширини тримаються чипи: `"left"` чи `"right"`. |

Назви, задовгі для ширини, рівномірно обрізаються, аж до самих номерів; те, що все одно не вміщується, підраховується в кінці як `+3`. Підказка чипа — повна назва його вікна і клавіша, що виводить його наперед.

Її частини для таблиці стилів: `WindowStrip::chip` і `WindowStrip::number`, кожна з `:selected` для верхнього вікна.

## Події та клавіші

Вона не бере клавіш. Клацання по чипу активує це вікно; коліщатко над смугою виводить наперед наступний або попередній номер, по колу від останнього до першого.

## Див. також

- [`WindowStrip` у довіднику бібліотеки](../../../reference/navml/widgets/window_strip/window_strip.md#windowstrip)
- [Desktop](desktop.md), [Window](window.md), [WindowList](window-list.md)
- [Вікна та меню](../10-windows-and-menus.md)
