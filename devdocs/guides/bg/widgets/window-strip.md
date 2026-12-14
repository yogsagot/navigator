<!-- source: f217fd9d443a -->
# WindowStrip

Прозорците на [Desktop](desktop.md) на един ред, по номер, като горният е отбелязан; щракване върху някой го издига
напред, а колелцето на мишката минава през тях. Navigator я поставя в десния край на лентата си с менюта. Не рисува
нищо, докато прозорците са по-малко от два, тъй като един никога не е скрит от погледа.

![Лента с менюта с лентата с прозорци в десния ѝ край, над три прозореца](../../en/widgets/shots/window-strip.svg)

## В маркирането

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

Лентата с прозорци идва след лентата с менюта, така че да рисува върху нея.

## В Python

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

| Свойство | По подразбиране | Какво е |
|---|---|---|
| `desktop` | `None` | Работният плот, чиито прозорци се изброяват. |
| `labels` | `False` | Дали чипът носи `short_name()` на прозореца след номера му. |
| `align` | `"left"` | Към кой край на ширината си се придържат чиповете: `"left"` или `"right"`. |

Имената, твърде дълги за ширината, се съкращават равномерно, до самите номера; това, което пак не се събира, се брои в
края като `+3`. Подсказката на чипа е пълното име на прозореца му и клавишът, който го издига напред.

Частите ѝ за стиловия лист: `WindowStrip::chip` и `WindowStrip::number`, всяка с `:selected` за горния прозорец.

## Събития и клавиши

Не приема клавиши. Щракване върху чип активира съответния прозорец; колелцето на мишката над лентата издига напред
следващия или предишния номер, от последния обратно към първия.

## Вижте също

- [`WindowStrip` в справочника на библиотеката](../../../reference/navml/widgets/window_strip/window_strip.md#windowstrip)
- [Desktop](desktop.md), [Window](window.md), [WindowList](window-list.md)
- [Прозорци и менюта](../10-windows-and-menus.md)
