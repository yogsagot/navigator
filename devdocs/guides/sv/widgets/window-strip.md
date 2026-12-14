<!-- source: f217fd9d443a -->
# WindowStrip

Fönstren på ett [Desktop](desktop.md) på en rad, efter nummer, med det översta markerat; ett klick på ett lyfter fram
det och mushjulet stegar mellan dem. Navigator placerar den längst till höger i sin menyrad. Den ritar ingenting så
länge det finns färre än två fönster, eftersom ett ensamt aldrig är utom synhåll.

![En menyrad med fönsterlisten längst till höger, över tre fönster](../../en/widgets/shots/window-strip.svg)

## I märkspråket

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

Listen kommer efter raden så att den ritas ovanpå den.

## I Python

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

## Egenskaper

| Egenskap | Standard | Vad det är |
|---|---|---|
| `desktop` | `None` | Skrivbordet vars fönster listas. |
| `labels` | `False` | Om en bricka (chip) bär fönstrets `short_name()` efter sitt nummer. |
| `align` | `"left"` | Vilken ände av dess bredd brickorna håller sig till: `"left"` eller `"right"`. |

Namn som är för långa för bredden kortas jämnt, ned till bara numren; det som ändå inte får plats räknas i slutet som
`+3`. En brickas verktygstips är dess fönsters hela namn och tangenten som lyfter fram det.

Dess delar för en formatmall: `WindowStrip::chip` och `WindowStrip::number`, var och en med `:selected` för det
översta fönstret.

## Händelser och tangenter

Den tar inga tangenter. Ett klick på en bricka aktiverar det fönstret; mushjulet över listen lyfter fram nästa
eller föregående nummer, runt från det sista till det första.

## Se även

- [`WindowStrip` i biblioteksreferensen](../../../reference/navml/widgets/window_strip/window_strip.md#windowstrip)
- [Desktop](desktop.md), [Window](window.md), [WindowList](window-list.md)
- [Fönster och menyer](../10-windows-and-menus.md)
