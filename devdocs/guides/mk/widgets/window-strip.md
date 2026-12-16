<!-- source: f217fd9d443a -->
# WindowStrip

Прозорците на [Desktop](desktop.md) во еден ред, по број, со означен најгорниот; клик на еден го носи напред, а
тркалцето на глушецот чекори низ нив. Navigator ја става на десниот крај на својата лента со менија. Не исцртува ништо
додека има помалку од два прозорци, бидејќи еден никогаш не е надвор од видното поле.

![Лента со менија со лентата со прозорци на нејзиниот десен крај, над три прозорци](../../en/widgets/shots/window-strip.svg)

## Во јазикот за означување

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

Лентата со прозорци доаѓа по лентата со менија, за да се исцрта преку неа.

## Во Python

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

## Својства

| Својство | Основно | Што е |
|---|---|---|
| `desktop` | `None` | Работната површина чии прозорци се наведуваат. |
| `labels` | `False` | Дали чипот го носи `short_name()` на прозорецот по неговиот број. |
| `align` | `"left"` | До кој крај на својата ширина се држат чиповите: `"left"` или `"right"`. |

Имињата предолги за ширината се скратуваат рамномерно, сè до самите броеви; она што и тогаш не собира се брои на крајот
како `+3`. Советот на чипот е целото име на неговиот прозорец и тастерот што го носи напред.

Нејзините делови за листот со стилови: `WindowStrip::chip` и `WindowStrip::number`, секој со `:selected` за
најгорниот прозорец.

## Настани и тастери

Не зема тастери. Клик на чип го активира тој прозорец; тркалцето над лентата го носи напред следниот или претходниот
број, во круг од последниот до првиот.

## Видете исто така

- [`WindowStrip` во референцата за библиотеката](../../../reference/navml/widgets/window_strip/window_strip.md#windowstrip)
- [Desktop](desktop.md), [Window](window.md), [WindowList](window-list.md)
- [Прозорци и менија](../10-windows-and-menus.md)
