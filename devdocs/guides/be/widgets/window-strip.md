<!-- source: f217fd9d443a -->
# WindowStrip

Вокны [Desktop](desktop.md) у адзін радок, па нумарах, з пазначаным верхнім; пстрычка па адным выводзіць яго наперад, а кола мышы пераходзіць па іх. Navigator ставіць яе ў правы канец свайго радка меню. Яна нічога не малюе, пакуль вокнаў менш за два, бо адно акно ніколі не схавана.

![Радок меню з палоскай вокнаў у правым канцы, над трыма вокнамі](../../en/widgets/shots/window-strip.svg)

## У разметцы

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

Палоска ідзе пасля радка меню, каб малявацца па-над ім.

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

## Уласцівасці

| Уласцівасць | Па змаўчанні | Што гэта |
|---|---|---|
| `desktop` | `None` | Працоўны стол, вокны якога пералічваюцца. |
| `labels` | `False` | Ці нясе чып `short_name()` акна пасля яго нумара. |
| `align` | `"left"` | Да якога канца сваёй шырыні туляцца чыпы: `"left"` або `"right"`. |

Назвы, задоўгія для шырыні, раўнамерна абразаюцца аж да адных нумароў; тое, што ўсё роўна не змяшчаецца, лічыцца ў канцы як `+3`. Падказка чыпа — поўная назва яго акна і клавіша, якая выводзіць яго наперад.

Яе часткі для табліцы стыляў: `WindowStrip::chip` і `WindowStrip::number`, кожная з `:selected` для верхняга акна.

## Падзеі і клавішы

Яна не прымае клавіш. Пстрычка па чыпе актывуе гэтае акно; кола мышы над палоскай выводзіць наперад наступны або папярэдні нумар, па крузе ад апошняга да першага.

## Глядзіце таксама

- [`WindowStrip` у даведніку па бібліятэцы](../../../reference/navml/widgets/window_strip/window_strip.md#windowstrip)
- [Desktop](desktop.md), [Window](window.md), [WindowList](window-list.md)
- [Вокны і меню](../10-windows-and-menus.md)
