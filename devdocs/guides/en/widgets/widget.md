# Widget

navkit's base class, which everything on the screen is: a rectangle in its parent, with children, a style from the
stylesheet, and a `render` that paints it. A widget of your own is a subclass that declares its state as `reactive`
fields and paints them; anything that changes one repaints it.

![Three level meters drawn by a widget of their own: CPU, Memory and Disk](shots/widget.svg)

## In markup

A document whose root has no base, `Name:`, derives from `Widget`. Markup builds a widget out of others; one that
paints itself does so in its hand-written half's `render`.

```nml
from navml.widgets.dialog.static_text import StaticText

#: A status line: a message on the left, the time on the right.
StatusLine:
    class default_height: 1

    #: What it says.
    property message: ""
    #: The time, as it is shown.
    property clock: "12:00"

    style:
        fg: black
        bg: cyan

    StaticText:
        x: 1
        width: max(0, parent.width - 8)
        height: 1
        text: root.message

    StaticText:
        x: max(0, parent.width - 6)
        width: 5
        height: 1
        text: root.clock
```

## In Python

<!-- shot: 32x3 -->
```python
from navkit.reactive import reactive
from navkit.screen import Surface
from navkit.widget import Widget


class Level(Widget):
    """A caption and how full something is, as a bar."""

    caption: str = reactive("")
    value: int = reactive(0)          # out of 100

    #: The filled part of the bar, for a sheet to colour apart.
    parts = ("bar",)
    #: One row, unless whoever places it says more.
    default_height = 1

    def render(self, surface: Surface) -> None:
        room = max(0, self.width - 14)
        filled = room * min(100, max(0, self.value)) // 100
        surface.fill(0, 0, self.width, self.height, " ", self.style)
        surface.draw_text(0, 0, self.caption, self.style, 8)
        surface.fill(8, 0, filled, 1, "█", self.part_style("bar"))
        surface.fill(8 + filled, 0, room - filled, 1, "·", self.style)
        surface.draw_text(self.width - 5, 0, f"{self.value:3d}%", self.style)


def example() -> Widget:
    board = Widget()
    for row, (caption, value) in enumerate((("CPU", 37), ("Memory", 64), ("Disk", 91))):
        level = Level(parent=board)
        level.caption, level.value = caption, value
        level.pin_rect(0, row, 32, 1)
    return board
```

A plain `Widget` subclass takes only the base's keywords (geometry, `parent`, `inline_style`): its own reactive
fields are assigned after it is made. A markup component, and a [Control](control.md), take theirs as keywords too.
A plain `Widget` lays its children out into its own size unless a side is bound: `pin_rect` binds all four.

A sheet styles the new class by its name, and its parts after `::`:

```nss
Level            { fg: white; bg: blue }
Level::bar       { fg: yellow }
```

Text is painted with `draw_text` or `draw_runs`, never a cell at a time, so Hebrew and Arabic come out in order.

## What a subclass uses

| Name | What it is |
|---|---|
| `x`, `y`, `width`, `height` | Its place in the parent. Bind them (`bind(lambda w: ...)`, `pin_rect`, `pin_edges`, `fill_parent`) to keep them. |
| `visible` | Whether it and its children are painted and reached. |
| `can_focus` | Whether it takes the keyboard; `focus()` gives it. |
| `tooltip` | What the mouse resting on it shows; `tooltip_at(x, y)` for a widget that paints several things. |
| `inline_style`, `merge_style()` | Its own declarations, over the sheet's. `style` is computed from both. |
| `parts`, `part_style(name, **states)` | The pieces it paints in looks of their own, and how each looks in a state. |
| `default_height` | Its height when none is given. |
| `render(surface)` | Paints it, in its own coordinates. |
| `mounted()`, `unmounting()` | When it joins a live tree and leaves it: effects and timers start and stop here. |
| `on_key`, `on_mouse_click`, `on_<event>` | Handlers, all `async`; `True` means handled. |
| `keys` | A key table, `{"ctrl+s": Save}`. |
| `add(child)`, `remove(child)` | Its children. |
| `emit(event)` | Raises an event to it and its ancestors. |

## See also

- [`Widget` in the reference](../../../reference/navkit/widget.md#widget)
- [Control](control.md), the base of everything a dialog can focus
- [Widgets from Python](../11-widgets-from-python.md) and [Stylesheets](../06-stylesheets.md)
