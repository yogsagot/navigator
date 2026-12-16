<!-- source: f217fd9d443a -->
# WindowStrip

[Desktop](desktop.md)-ի պատուհանները մեկ տողի վրա՝ ըստ համարի, վերևինը նշված․ դրանցից մեկի վրա մկնիկով սեղմելը այն բերում է առաջ, իսկ անիվը քայլում է դրանց միջով։ Navigator-ը այն դնում է իր մենյուի գոտու աջ ծայրում։ Այն ոչինչ չի նկարում, քանի դեռ պատուհանները երկուսից քիչ են, քանի որ մեկը երբեք տեսադաշտից դուրս չէ։

![Մենյուի գոտի՝ աջ ծայրում պատուհանագոտիով, երեք պատուհանի վրա](../../en/widgets/shots/window-strip.svg)

## Նշագրման մեջ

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

Պատուհանագոտին գալիս է մենյուի գոտուց հետո, որպեսզի նկարվի նրա վրայից։

## Python-ում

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

## Հատկություններ

| Հատկություն | Լռելյայն | Ինչ է այն |
|---|---|---|
| `desktop` | `None` | Աշխատասեղանը, որի պատուհանները ցուցակագրվում են։ |
| `labels` | `False` | Արդյոք չիպը իր համարից հետո կրում է պատուհանի `short_name()`-ը։ |
| `align` | `"left"` | Իր լայնության որ ծայրին են կպչում չիպերը՝ `"left"` կամ `"right"`։ |

Լայնության համար չափազանց երկար անունները հավասարաչափ կրճատվում են, մինչև միայն համարները․ այն, ինչ դեռ չի տեղավորվում, վերջում հաշվվում է որպես `+3`։ Չիպի հուշումը նրա պատուհանի ամբողջական անունն է և այն ստեղնը, որը բերում է այն առաջ։

Նրա մասերը ոճերի աղյուսակի համար՝ `WindowStrip::chip` և `WindowStrip::number`, յուրաքանչյուրը՝ `:selected`-ով վերևի պատուհանի համար։

## Իրադարձություններ և ստեղներ

Այն ստեղներ չի ընդունում։ Չիպի վրա մկնիկով սեղմելը ակտիվացնում է այդ պատուհանը․ անիվը պատուհանագոտու վրա առաջ է բերում հաջորդ կամ նախորդ համարը՝ վերջինից շրջանաձև անցնելով առաջինին։

## Տե՛ս նաև

- [`WindowStrip` գրադարանի տեղեկատուում](../../../reference/navml/widgets/window_strip/window_strip.md#windowstrip)
- [Desktop](desktop.md), [Window](window.md), [WindowList](window-list.md)
- [Պատուհաններ և մենյուներ](../10-windows-and-menus.md)
