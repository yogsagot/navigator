# WindowStrip

The windows of a [Desktop](desktop.md) on one line, by number, the top one marked; a click on one brings it forward
and the wheel steps through them. Navigator puts it at the right end of its menu bar. It paints nothing while there
are fewer than two windows, since one is never out of sight.

![A menu bar with the window strip at its right end, over three windows](shots/window-strip.svg)

## In markup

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

The strip comes after the bar so it paints over it.

## In Python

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

## Properties

| Property | Default | What it is |
|---|---|---|
| `desktop` | `None` | The desktop whose windows are listed. |
| `labels` | `False` | Whether a chip carries the window's `short_name()` after its number. |
| `align` | `"left"` | Which end of its width the chips keep to: `"left"` or `"right"`. |

Names too long for the width are cut evenly, down to the numbers alone; what still does not fit is counted at the
end as `+3`. A chip's tooltip is its window's whole name and the key that brings it forward.

Its parts for a stylesheet: `WindowStrip::chip` and `WindowStrip::number`, each with `:selected` for the top window.

## Events and keys

It takes no keys. A click on a chip activates that window; the wheel over the strip brings forward the next or
previous number, round from the last to the first.

## See also

- [`WindowStrip` in the reference](../../../reference/navml/widgets/window_strip/window_strip.md#windowstrip)
- [Desktop](desktop.md), [Window](window.md), [WindowList](window-list.md)
- [Windows and menus](../10-windows-and-menus.md)
