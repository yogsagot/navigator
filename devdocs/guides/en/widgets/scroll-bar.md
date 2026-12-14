# ScrollBar

A bar with an arrow at each end and a thumb showing where a view sits in something longer than itself: Turbo
Vision's `TScrollBar`. It is a mouse affordance and never takes the keyboard; the view beside it has the keys.
A [ListViewer](list-viewer.md) has one already; this page is for a view of your own.

![A vertical and a horizontal scroll bar in a dialog](shots/scroll-bar.svg)

## In markup

**A scroll bar emits rather than moving itself.** A click, a drag or the wheel raises a `ScrollEvent` carrying the
value asked for; the owner decides, and moves the bar (and its view) by setting `value`:

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.scroll_bar import ScrollBar

#: A page of a long text, and the bar beside it.
PageDialog(Dialog):
    modal_width: 40
    modal_height: 12
    title: "Page"

    ScrollBar:
        id: bar
        y: 1
        width: 1
        height: 7
        anchors:
            right: 1
        maximum: 100
        page: 10
        on_scroll: bar.value = event.value
```

A bound `value` (`value: parent.top`) is the usual shape: the handler moves what it is bound to instead.

## In Python

<!-- shot: 44x14 -->
```python
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.scroll_bar import ScrollBar, ScrollEvent


def example() -> Dialog:
    dialog = Dialog(title="Page", modal_width=40, modal_height=12)
    down = ScrollBar(parent=dialog, x=37, y=1, width=1, height=7, maximum=100, value=40, page=10)
    ScrollBar(parent=dialog, x=2, y=5, width=30, height=1, orientation="horizontal", maximum=100, value=75, page=10)

    async def scrolled(event: ScrollEvent) -> bool:
        down.value = event.value      # the owner decides; the bar does not move itself
        return True

    down.on_scroll = scrolled
    return dialog
```

`await bar.scroll_to(value)` asks the same from code: it emits, and moves nothing.

## Properties

| Property | Default | What it is |
|---|---|---|
| `orientation` | `"vertical"` | `vertical` or `horizontal`. |
| `value` | `0` | Where the view starts, from 0 to `maximum`. |
| `maximum` | `0` | The largest `value`. Zero: nothing to scroll, a full track and no thumb. |
| `page` | `1` | How far a click on the track moves, and how long the thumb is drawn. |
| `step` | `1` | How far a click on an arrow moves. |

| Style property | Default | What it is |
|---|---|---|
| `chars` | the terminal's | Which characters the arrows, track and thumb are drawn from. |

Its parts are `arrow` and `thumb`, for a stylesheet to colour apart from the track.

## Events and the mouse

| Event | Carries | When |
|---|---|---|
| `ScrollEvent` (`on_scroll`) | `value`: where the user asked to go | A click, a drag of the thumb, the wheel |

- A press on an arrow steps by `step`, on the track by `page`, and both repeat while held over the part pressed.
- A press on the thumb drags it: the bar takes the mouse until the release.
- The wheel moves three steps a notch.

## See also

- [`ScrollBar` in the reference](../../../reference/navml/widgets/dialog/scroll_bar/scroll_bar.md#scrollbar)
- [ListViewer](list-viewer.md), [TreeView](tree-view.md)
- [Events, commands and keys](../05-events-commands-keys.md)
