<!-- source: f217fd9d443a -->
# WindowStrip

Ang mga window ng isang [Desktop](desktop.md) sa iisang linya, ayon sa numero, minarkahan ang nasa itaas; ang
pag-click sa isa ay inilalabas ito sa harap at hinahakbangan sila ng wheel ng mouse. Inilalagay ito ng Navigator sa
kanang dulo ng menu bar nito. Wala itong iginuguhit habang mas kaunti sa dalawa ang mga window, dahil hindi kailanman
nawawala sa paningin ang iisa.

![Isang menu bar na nasa kanang dulo ang window strip, sa itaas ng tatlong window](../../en/widgets/shots/window-strip.svg)

## Sa markup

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

Dumarating ang strip pagkatapos ng bar kaya iginuguhit ito sa ibabaw niyon.

## Sa Python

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

## Mga property

| Property | Default | Ano ito |
|---|---|---|
| `desktop` | `None` | Ang desktop na inililista ang mga window. |
| `labels` | `False` | Kung dala ng chip ang `short_name()` ng window pagkatapos ng numero nito. |
| `align` | `"left"` | Kung saang dulo ng lapad nito nananatili ang mga chip: `"left"` o `"right"`. |

Ang mga pangalang masyadong mahaba para sa lapad ay pinuputol nang pantay, hanggang sa mga numero na lamang; ang hindi
pa rin magkasya ay binibilang sa dulo bilang `+3`. Ang tooltip ng chip ay ang buong pangalan ng window nito at ang key
na naglalabas dito sa harap.

Ang mga part nito para sa stylesheet: `WindowStrip::chip` at `WindowStrip::number`, bawat isa ay may `:selected` para
sa window sa itaas.

## Mga event at key

Hindi ito tumatanggap ng mga key. Ina-activate ng pag-click sa isang chip ang window na iyon; inilalabas sa harap ng
wheel ng mouse sa ibabaw ng strip ang susunod o naunang numero, umiikot mula sa huli pabalik sa una.

## Tingnan din

- [`WindowStrip` sa sanggunian ng library](../../../reference/navml/widgets/window_strip/window_strip.md#windowstrip)
- [Desktop](desktop.md), [Window](window.md), [WindowList](window-list.md)
- [Mga window at menu](../10-windows-and-menus.md)
