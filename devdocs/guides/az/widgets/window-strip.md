<!-- source: f217fd9d443a -->
# WindowStrip

[Desktop](desktop.md)-un pəncərələri bir sətirdə, nömrə ilə, ən üstdəki işarələnmiş halda; birinin üzərində klik onu
önə gətirir, təkər isə onlar arasında addımlayır. Navigator onu menyu zolağının sağ ucuna qoyur. İkidən az pəncərə
olduqda o, heç nə çəkmir, çünki tək pəncərə heç vaxt gözdən itmir.

![Sağ ucunda pəncərə zolağı olan menyu zolağı, üç pəncərənin üzərində](../../en/widgets/shots/window-strip.svg)

## Nişanlamada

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

Zolaq menyu zolağından sonra gəlir ki, onun üzərində çəkilsin.

## Python-da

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

## Xassələr

| Xassə | Standart | Nədir |
|---|---|---|
| `desktop` | `None` | Pəncərələri sadalanan masaüstü. |
| `labels` | `False` | Çipin nömrəsindən sonra pəncərənin `short_name()`-ini daşıyıb-daşımadığı. |
| `align` | `"left"` | Çiplərin enin hansı ucuna sıxıldığı: `"left"` və ya `"right"`. |

Enə sığmayan qədər uzun adlar bərabər qısaldılır, yalnız nömrələr qalana qədər; yenə də sığmayanlar sonda `+3` kimi
sayılır. Çipin ipucu onun pəncərəsinin tam adı və onu önə gətirən düymədir.

Üslub cədvəli üçün onun hissələri: `WindowStrip::chip` və `WindowStrip::number`, hər biri ən üst pəncərə üçün
`:selected` ilə.

## Hadisələr və düymələr

O, heç bir düymə götürmür. Çip üzərində klik həmin pəncərəni aktivləşdirir; zolağın üzərində təkər növbəti və ya
əvvəlki nömrəni önə gətirir, sonuncudan birinciyə dövrə vuraraq.

## Həmçinin baxın

- [`WindowStrip` kitabxana arayışında](../../../reference/navml/widgets/window_strip/window_strip.md#windowstrip)
- [Desktop](desktop.md), [Window](window.md), [WindowList](window-list.md)
- [Pəncərələr və menyular](../10-windows-and-menus.md)
