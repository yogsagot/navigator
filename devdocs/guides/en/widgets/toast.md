# Toast

A passing word: a small framed box that says something happened, a copy in the background finished, and goes by
itself after a few seconds or at a click. It never takes the keyboard and waits for no answer; for that, use a
[Dialog](dialog.md).

![A toast titled Copy saying 12 files copied, at the bottom right of the screen](shots/toast.svg)

## In markup

A toast is made when something happens, so it is put up from a handler rather than declared. A window can still
give one a place of its own:

```nml
from navml.widgets.toast import Toast

#: A board with a toast pinned to its bottom right, shown while there is news.
Board:
    #: The last thing that happened; "" for nothing.
    property news: ""

    Toast:
        id: note
        visible: root.news != ""
        text: root.news
        title: "News"
        seconds: 0.0
        width: self.natural_width
        height: 3
        x: max(0, parent.width - self.width - 1)
        y: max(0, parent.height - 3)
```

`seconds: 0.0` keeps a declared toast for good. One that went by itself would be removed from the tree, and the
markup would have nothing left to show next time.

## In Python

<!-- shot: 44x8 -->
```python
from navkit.reactive import bind
from navml.widgets.toast import Toast


def example() -> Toast:
    toast = Toast("12 files copied", title="Copy", seconds=0.0)  # 0: stays up, for the picture
    toast.height = bind(lambda t: 3)            # bound: the root sizes what it holds unless told
    toast.width = bind(lambda t: t.natural_width)
    toast.x = bind(lambda t: max(0, t.parent.width - t.width - 1) if t.parent else 0)
    toast.y = bind(lambda t: max(0, t.parent.height - t.height) if t.parent else 0)
    return toast
```

Add it to the widget it shows over, usually the root: `app.root.add(toast)`. Its height and width are bound, not
assigned, or the root's layout makes it as big as the screen; bind `x` and `y` too to keep it in a corner through a
resize. It counts its `seconds` from when it is mounted, and removes itself when they pass or it is clicked; give
`gone` a callable to hear about it, to close up a stack of them:

```python
from navkit.reactive import bind
from navml.widgets.toast import Toast


def show(root, text):
    toast = Toast(text, title="Done")                # five seconds, then gone
    toast.height = bind(lambda t: 3)
    toast.width = bind(lambda t: t.natural_width)
    toast.x, toast.y = 1, 1
    toast.gone = lambda t: print("gone:", t.text)
    return root.add(toast)
```

`dismiss()` takes one away at once.

## Properties

| Property | Default | What it is |
|---|---|---|
| `text` | `""` | What it says, on one line. |
| `title` | `""` | On the top edge, as a window's title is. |
| `seconds` | `5.0` (`TOAST_SECONDS`) | How long it stays up; `0.0` or less for until clicked. A float: `seconds=0` is refused. |
| `natural_width` | computed | How wide it would like to be: the text with a space and the frame either side, or the title's room. |
| `gone` | `None` | Called with the toast once it has gone. |

Its height is 3 rows. A left click on it dismisses it. Its colours are the `Toast` rule's in the stylesheet, the
tooltip's in Navigator's themes.

## See also

- [`Toast` in the reference](../../../reference/navml/widgets/toast/toast.md#toast)
- [Tooltip](tooltip.md), the other box that comes and goes by itself
- [Dialog](dialog.md) for a message that waits for an answer
