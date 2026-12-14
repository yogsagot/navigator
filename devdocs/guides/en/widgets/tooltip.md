# Tooltip

The box a widget's `tooltip` is shown in: navkit puts one up beside the pointer when the mouse has rested on a widget
that has one, and takes it away at the next input. Shift+F11 shows the tooltip of where the keyboard is, for a
terminal that reports no resting pointer and for whoever does not reach for the mouse. You give the text; the
application makes the box.

![A dialog with its second check box focused, its tooltip shown below it](shots/tooltip.svg)

## In markup

`tooltip` is a property of every widget, so it is one line wherever the widget is declared:

```nml
from navml.widgets.dialog.check_boxes import CheckBoxes
from navml.widgets.dialog.dialog import Dialog

#: Copy's options, each explained by a tooltip.
CopyOptions(Dialog):
    modal_width: 40
    modal_height: 9
    title: "Copy"
    buttons: "ok"

    CheckBoxes:
        x: 3
        y: 2
        width: 34
        height: 2
        items: ["~K~eep dates", "Copy ~a~ccess rights"]
        tooltips: ["The copy gets the original's times", "Owner, group and mode as the original's"]
        tooltip: "How the copies are made"
```

A cluster takes one tooltip an item (`tooltips`); an item without one shows the cluster's own `tooltip`. A widget
with no tooltip shows what the nearest ancestor that has one says.

## In Python

<!-- shot: 60x11 -->
```python
from navml.widgets.dialog.check_boxes import CheckBoxes
from navml.widgets.dialog.dialog import Dialog


def example() -> Dialog:
    dialog = Dialog(title="Copy", buttons="ok", modal_width=40, modal_height=9)
    options = CheckBoxes(parent=dialog, x=3, y=2, width=34, height=2,
                         items=["~K~eep dates", "Copy ~a~ccess rights"])
    options.tooltips = ["The copy gets the original's times", "Owner, group and mode as the original's"]
    options.tooltip = "How the copies are made"
    return dialog
```

The picture is Shift+F11 pressed on the second check box: `app.show_focus_tooltip()` does the same from code. A
widget that paints several things answers by place, overriding `tooltip_at(x, y)`, and says where the keyboard is
among them with `tooltip_anchor()`:

```python
from navkit.widget import Widget


class Ruler(Widget):
    def tooltip_at(self, x: int, y: int) -> str:
        return f"Column {x + 1}"

    def tooltip_anchor(self) -> tuple[int, int]:
        return (0, 0)
```

## Keys in a tooltip

A plain string is shown as it is, tildes and all, so a path never needs escaping. To set a key apart in the
tooltip's `key` colour, build the text with `with_keys`, which makes it `Markup`:

```python
from navkit.tooltip import lines, plain, with_keys

text = with_keys("Close the window", "Ctrl-F4")
assert plain(text) == "Close the window (Ctrl-F4)"
both = lines(text, "Nothing to close")      # a line each
assert plain(both) == "Close the window (Ctrl-F4)\nNothing to close"
```

## Properties

| On any widget | What it is |
|---|---|
| `tooltip` | What the mouse resting on it shows; `""` for none. |
| `tooltip_passes` | Whether, with none of its own, it lets its ancestors answer. `False` on a list's scroll bar. |
| `tooltip_at(x, y)` | The tooltip at a point in its own coordinates: `tooltip`, unless overridden. |
| `tooltip_anchor()` | Where the keyboard is in it, for Shift+F11: the caret, else the corner. |

| On the application | What it is |
|---|---|
| `tooltip_delay` | Milliseconds the pointer rests before the box shows. |
| `show_focus_tooltip()` | Shows the keyboard's tooltip now; `False` where there is none. |

The `Tooltip` widget itself has `text` (a line a `\n`) and `anchor`, the pointer's cell. It places itself a cell below
and right of the anchor, or left of it or above it where it would pass the edge, and wraps lines wider than the
screen. Its `::key` part colours keys named in `Markup`.

## See also

- [`Tooltip` in the reference](../../../reference/navkit/tooltip.md#tooltip)
- [Toast](toast.md), a box that goes by itself
- [Widget](widget.md), where `tooltip` is declared
