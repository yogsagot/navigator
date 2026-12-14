<!-- source: f217fd9d443a -->
# WindowStrip

Прозори радне површи [Desktop](desktop.md) у једном реду, по бројевима, са означеним горњим; клик на неки доводи га
напред, а точкић миша пролази кроз њих. Navigator је ставља на десни крај своје траке менија. Ништа не исцртава док
има мање од два прозора, јер један никада није ван видокруга.

![Трака менија са траком прозора на десном крају, изнад три прозора](../../en/widgets/shots/window-strip.svg)

## У означавању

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

Трака прозора долази после траке менија, па се исцртава преко ње.

## У Python-у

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

| Својство | Подразумевано | Шта је |
|---|---|---|
| `desktop` | `None` | Радна површ чији се прозори набрајају. |
| `labels` | `False` | Да ли чип после свог броја носи `short_name()` прозора. |
| `align` | `"left"` | Ког краја своје ширине се чипови држе: `"left"` или `"right"`. |

Имена предугачка за ширину скраћују се равномерно, све до самих бројева; оно што ни тада не стаје броји се на крају
као `+3`. Савет чипа је цело име његовог прозора и тастер који га доводи напред.

Њени делови за табелу стилова: `WindowStrip::chip` и `WindowStrip::number`, сваки са `:selected` за горњи прозор.

## Догађаји и тастери

Не прима тастере. Клик на чип активира тај прозор; точкић миша изнад траке доводи напред следећи или претходни број,
у круг од последњег до првог.

## Видети такође

- [`WindowStrip` у референтном приручнику библиотеке](../../../reference/navml/widgets/window_strip/window_strip.md#windowstrip)
- [Desktop](desktop.md), [Window](window.md), [WindowList](window-list.md)
- [Прозори и менији](../10-windows-and-menus.md)
