# Widgets from Python

Everything markup does can be done in Python: markup only generates Python. This page builds, changes, binds, finds,
focuses and removes widgets in code, and closes the rules that bite.

## Constructing

Every [`Widget`](../../reference/navkit/widget.md#widget) takes its geometry and `parent` as keywords. A component also
takes each property it declares:

```python
from navkit.widget import Widget
from navml.widgets import Button, Dialog, Field, Label

root = Widget(width=80, height=24)
panel = Widget(parent=root, x=0, y=1, width=40, height=20)   # added to root
dialog = Dialog(title="Connect", buttons="ok-cancel", modal_width=50, modal_height=9)
host = Field(parent=dialog, x=2, y=2, width=46, label_text="~H~ost", label_width=8)
ok = Button("~G~o", parent=dialog, x=2, y=5, width=11, height=2, default=True)
```

Every child a component's markup builds is already there after the constructor: `dialog.ok`, `dialog.cancel`,
`host.entry`.

## Adding and placement

`parent.add(child)` (or `parent=` in the constructor) attaches a widget. Added to a widget that is already on screen,
it is laid out and mounted at once.

A plain `Widget` parent lays its children out into its own size unless a side is **bound**. To place a child
yourself, bind it:

```python
from navkit.widget import Widget

root = Widget(width=80, height=24)
status = Widget(parent=root)
status.pin_rect(0, 23, 80, 1)                 # this rectangle, kept
backdrop = Widget(parent=root)
backdrop.fill_parent()                        # the parent's whole area, following it
sidebar = Widget(parent=root)
sidebar.pin_edges(left=0, top=1, bottom=1)    # insets, as markup's anchors:
sidebar.width = 20
```

Children of a markup component (a `Dialog`, a `Window`) keep what they are given: a component never lays its children
out.

## A widget of your own, run headless

<!-- test -->
```python
from navkit.application import Application
from navkit.events import KeyEvent
from navkit.reactive import reactive
from navkit.screen import Surface
from navkit.widget import Widget
from navigator.testing import FakeTerminal, run_app


class Counter(Widget):
    count: int = reactive(0)

    def __init__(self, **kwargs) -> None:
        super().__init__(**kwargs)
        self.can_focus = True

    def render(self, surface: Surface) -> None:
        surface.draw_text(0, 0, f"Count: {self.count}", self.style, self.width)

    async def on_key(self, event: KeyEvent) -> bool:
        if event.key == "+":
            self.count += 1          # a reactive write: the widget repaints
            return True
        return False                 # not ours: let it go on


root = Widget()
counter = Counter(parent=root)
counter.pin_rect(2, 1, 20, 1)
terminal = FakeTerminal(40, 5)
app = Application(root, terminal=terminal)

run_app(app, [
    lambda app: counter.focus(),
    KeyEvent(key="+", char="+"),
    KeyEvent(key="+", char="+"),
])
assert counter.count == 2
assert "Count: 0" in terminal.frames[0]
```

- Every `on_*` handler is `async def`; a synchronous one is refused when the class is made.
- A handler returns True when it consumed the event.
- A reactive attribute written anywhere repaints whatever read it.

## Changing properties

Assign a reactive attribute and everything that reads it follows. Two things are refused or missed:

- **Assigning over a live binding raises.** `unbind()` it first.
- **A collection must be replaced, not mutated**, to count as changed: `w.items = [*w.items, "new"]`, never
  `w.items.append("new")`.

<!-- test -->
```python
from navkit.reactive import ReactiveError, bind, is_bound, unbind
from navkit.widget import Widget

root = Widget(width=80, height=24)
side = Widget(parent=root)
side.width = bind(lambda w: w.parent.width // 2)     # what markup's `width: parent.width // 2` is
assert side.width == 40
root.width = 100
assert side.width == 50

try:
    side.width = 10
except ReactiveError:
    pass                                             # bound: refused
else:
    raise AssertionError("assigning over a binding should raise")

unbind(side, Widget.width)                           # keep 50, follow nothing
side.width = 10
assert side.width == 10 and not is_bound(side, Widget.width)
```

`unbind()` names the attribute by its declaration (`Widget.width`, `Label.text`), not by a string.

A **yielding** binding is a default that a plain assignment replaces instead of refusing. Markup's translated captions
are bound that way, which is why `dialog.ok.text = "~S~ave"` works over `text: "O~K~"`:

```python
from navkit.i18n import tr
from navkit.reactive import bind
from navml.widgets import Label

caption = Label()
caption.text = bind(lambda _o: tr("~N~ame"), yielding=True)   # follows the language
caption.text = "~T~itle"                                    # allowed: replaces it
```

A widget's look is authored with `inline_style` or `merge_style()`; its `style` is computed and cannot be assigned.

## Effects belong in `mounted()`

An [`effect`](../../reference/navkit/reactive.md#effect) runs a function now and again whenever what it read changes.
Removing a widget disposes its effects, so a widget that can be removed and put back (every dialog, every window)
declares them in [`mounted()`](../../reference/navkit/widget.md#widgetmounted), which runs on every attach. Release
anything outside the reactive graph (a timer, a process) in
[`unmounting()`](../../reference/navkit/widget.md#widgetunmounting).

<!-- test -->
```python
from navkit.application import Application
from navkit.reactive import effect, reactive
from navkit.widget import Widget
from navigator.testing import FakeTerminal, settle


class Watcher(Widget):
    ticks: int = reactive(0)

    def mounted(self) -> None:
        super().mounted()
        self.seen = []
        effect(self, lambda w: w.seen.append(w.ticks))


root = Widget()
app = Application(root, terminal=FakeTerminal(40, 5))
watcher = Watcher(parent=root)        # mounted: the effect runs once
watcher.ticks = 1
settle()                              # what the loop does between events
assert watcher.seen == [0, 1]

root.remove(watcher)                  # its effects are disposed
watcher.ticks = 2
settle()
assert watcher.seen == [0, 1] and not watcher.is_mounted
```

Outside a running loop, call `settle()` from `navigator.testing` between a change and reading what an effect did.

## Finding widgets

There is no query language; the tree is plain attributes.

```python
def find_all(widget, kind):
    """Every widget of class *kind* under *widget*."""
    for child in widget.children:
        if isinstance(child, kind):
            yield child
        yield from find_all(child, kind)
```

| To reach | Use |
|---|---|
| a markup child | its `id` as an attribute: `dialog.ok`, `field.entry` |
| the tree | `widget.children`, `widget.parent` |
| the application | `widget.application` (None until attached) |
| what has the keyboard | `app.focused` |
| the dialog or menu on top | `app.modal` |
| the windows | `desktop.windows()`, `desktop.active_window` |
| a dialog's controls | `dialog.controls()` |

`Widget.name` is what a `#name` selector in a stylesheet matches; it is not an id.

## Focus

[`focus()`](../../reference/navkit/widget.md#widgetfocus) gives a widget the keyboard and answers whether it could: it
must have `can_focus`, be visible, not disabled, attached, and inside the dialog on top if there is one.
`app.focus_next()` and `app.focus_next(reverse=True)` are Tab and Shift+Tab.

**Move the focus in the same call that changes what is shown**, never from an effect, which runs only after the
whole batch of events:

```python
from navkit.widget import Widget


class Pages(Widget):
    def show_page(self, page: Widget, first: Widget) -> None:
        for child in self.children:
            child.visible = child is page
        first.focus()            # here, in this call
```

A dialog or window says which control gets the keyboard first with `first_focus`, in markup or as a keyword.

## Removing

`parent.remove(child)` unmounts the child and everything under it, runs their `unmounting()`, disposes their effects
and drops the focus if it was inside. The widget can be added again later.

```python
from navkit.widget import Widget

root = Widget(width=80, height=24)
note = Widget(parent=root)
root.remove(note)
assert note.parent is None
root.add(note)                    # back again; mounted() runs again
```

## Closing windows and dialogs

```python
async def finish(dialog, window) -> None:
    dialog.close("done")          # execute() answers "done"
    dialog.close()                # ... or None, a cancel
    window.request_close()        # as the close icon: asks first if must_ask()
    window.close()                # at once
```

Never remove a dialog or a window from its parent by hand: `close()` also answers whoever awaits it and activates the
next window.

## Starting dialogs from handlers

A handler that awaits a dialog freezes the program: it holds the loop that would paint the dialog and deliver its
keys. Start the work with `spawn` and return:

```python
from navkit.events import KeyEvent
from navkit.widget import Widget
from navml.widgets import Dialog


class Panel(Widget):
    async def on_key(self, event: KeyEvent) -> bool:
        if event.key == "f8":
            self.spawn(self.erase())    # started; the handler returns at once
            return True
        return False

    async def erase(self) -> None:
        answer = await Dialog(title="Erase", prompt="Erase it?", buttons="yes-no").execute(self.application)
        if answer is True:
            ...
```

`spawn` needs a running application; it raises on a widget that is not attached to one.
