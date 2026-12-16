<!-- source: f217fd9d443a -->
# WindowStrip

[Desktop](desktop.md)'тун терезелери бир сапта, номери боюнча, эң үстүндөгүсү белгиленген; бирин чыкылдатуу аны алдыга
чыгарат, ал эми чычкандын дөңгөлөгү алардын арасында кадам менен өтөт. Navigator аны меню тилкесинин оң четине коёт.
Терезелер экиден аз болгондо ал эч нерсе тартпайт, анткени жалгыз терезе эч качан көрүнбөй калбайт.

![Үч терезенин үстүндөгү меню тилкеси, анын оң четинде терезелер тилкеси](../../en/widgets/shots/window-strip.svg)

## Белгилөөдө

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

Тилке меню тилкесинен кийин келет, ошондо ал анын үстүнөн тартылат.

## Python'до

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

## Касиеттер

| Касиет | Демейки | Эмне |
|---|---|---|
| `desktop` | `None` | Терезелери тизмеленүүчү иш такта. |
| `labels` | `False` | Чип номеринен кийин терезенин `short_name()`'ин алып жүрөбү. |
| `align` | `"left"` | Чиптер туурасынын кайсы четин карманат: `"left"` же `"right"`. |

Туурасына батпаган узун аттар бирдей кыскартылат, номерлердин өзү калганга чейин; дагы эле батпаганы аягында `+3` деп
саналат. Чиптин кеңеши — анын терезесинин толук аты жана аны алдыга чыгаруучу баскыч.

Стилдер таблицасы үчүн анын бөлүктөрү: `WindowStrip::chip` жана `WindowStrip::number`, ар биринде эң үстүндөгү терезе
үчүн `:selected` бар.

## Окуялар жана баскычтар

Ал эч бир баскычты албайт. Чипти чыкылдатуу ошол терезени активдештирет; тилкенин үстүндөгү чычкандын дөңгөлөгү кийинки
же мурунку номерди алдыга чыгарат, акыркысынан биринчисине айланып.

## Ошондой эле караңыз

- [`WindowStrip` китепкананын маалымдамасында](../../../reference/navml/widgets/window_strip/window_strip.md#windowstrip)
- [Desktop](desktop.md), [Window](window.md), [WindowList](window-list.md)
- [Терезелер жана менюлар](../10-windows-and-menus.md)
