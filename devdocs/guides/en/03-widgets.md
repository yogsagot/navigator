# Widgets

A [`Widget`](../../reference/navkit/widget.md#widget) is a rectangle in a tree. It paints its own cells, may take the
keyboard, and receives the mouse events aimed at it. Everything on the screen, from a panel row's frame to the
whole desktop, is one.

## Geometry

`x`, `y`, `width` and `height` are reactive and **relative to the parent**. The root sits at the screen's origin.

```python
from navkit.widget import Widget

box = Widget(x=2, y=1, width=30, height=8, name="box")
```

The application calls [`layout(width, height)`](../../reference/navkit/widget.md#widgetlayout) on the root at every
resize. By default a widget takes the whole area and hands it to its children, stepping around any side that
carries a binding. So **a widget placed from Python binds its sides** instead of assigning them, or the first layout
makes it as big as its parent:

```python
from navkit.reactive import bind

popup.pin_rect(10, 3, 40, 12)            # fixed rectangle
overlay.fill_parent()                    # follows the parent's size
status.height = bind(lambda w: 1)        # a size of its own ...
status.pin_edges(left=0, right=0, bottom=0)  # ... and insets from the parent's edges
```

[`pin_rect()`](../../reference/navkit/widget.md#widgetpin_rect),
[`fill_parent()`](../../reference/navkit/widget.md#widgetfill_parent) and
[`pin_edges()`](../../reference/navkit/widget.md#widgetpin_edges) are shorthands for [bindings](04-reactive.md); any
other shape is a `bind()` of your own:

```python
sidebar.width = bind(lambda w: w.parent.width // 3)
```

In markup, geometry is written as properties and `anchors:`, and all of it is bound.

## Painting

[`render(surface)`](../../reference/navkit/widget.md#widgetrender) paints the widget but not its children. The
[`Surface`](../../reference/navkit/screen.md#surface) covers exactly the widget, so paint from `0, 0`; nothing outside
can be reached.

```python
from navkit.screen import DOUBLE_BOX


class Frame(Widget):
    parts = ("title",)

    def render(self, surface):
        surface.draw_box(0, 0, self.width, self.height, self.style, charset=DOUBLE_BOX, fill=" ")
        caption = " Files "
        surface.draw_text((self.width - len(caption)) // 2, 0, caption, self.part_style("title"))
```

- [`fill(x, y, w, h, char, style)`](../../reference/navkit/screen.md#surfacefill) fills a rectangle.
- [`draw_text(x, y, text, style, max_width)`](../../reference/navkit/screen.md#surfacedraw_text) paints one string
  and returns the cells used.
- [`draw_runs(x, y, runs, max_width)`](../../reference/navkit/screen.md#surfacedraw_runs) paints one string in several
  styles, given as `(text, style)` pairs.
- [`draw_box(x, y, w, h, style, charset=, fill=)`](../../reference/navkit/screen.md#surfacedraw_box) draws a frame.

**Paint text with `draw_text`/`draw_runs`, never one cell at a time.** They lay out Hebrew and Arabic, wide
characters and combining marks, and mirror on a right-to-left screen. A caption with a highlighted letter is one
`draw_runs` call:

```python
surface.draw_runs(1, 0, [("~", normal), ("C", hot), ("opy", normal)])
```

Colours come from the stylesheet: `self.style` for the widget, `self.part_style("row", selected=True)` for a
named part it paints (see [Stylesheets](06-stylesheets.md)).
[`render_after()`](../../reference/navkit/widget.md#widgetrender_after) paints over the children, for decoration that
must sit on top.

## The tree

[`add(child)`](../../reference/navkit/widget.md#widgetadd) appends and returns the child; the last child is on top.
[`remove(child)`](../../reference/navkit/widget.md#widgetremove) detaches it and everything under it. `parent` and
`children` are what they say.

```python
window = desktop.add(Window())
desktop.raise_child(window)   # reorder; never remove and re-add to raise
desktop.remove(window)
```

A child can also be given its parent in the constructor: `Label(parent=dialog)`.

## Lifecycle: `mounted()` and `unmounting()`

A widget is *mounted* while it is in an application's tree
([`is_mounted`](../../reference/navkit/widget.md#widgetis_mounted)).
[`mounted()`](../../reference/navkit/widget.md#widgetmounted) is called once it joins (parents first);
[`unmounting()`](../../reference/navkit/widget.md#widgetunmounting) just before it leaves (children first). Both are
plain synchronous methods.

```python
class Clock(Widget):
    def mounted(self):
        # The application, the stylesheet and the size are all there now.
        self._timer = self.application.call_every(1, self._tick)

    def unmounting(self):
        # Release what the reactive layer does not own: timers, processes, files.
        self._timer.cancel()

    async def _tick(self):
        self.invalidate()
```

Effects are created in `mounted()` too; `remove()` disposes them (see [Reactive values](04-reactive.md)).

## Focus

Keys go to [`Application.focused`](../../reference/navkit/application.md#applicationfocused). A widget that wants
them sets `can_focus = True` and takes the keyboard with [`focus()`](../../reference/navkit/widget.md#widgetfocus).
[`focus_next()`](../../reference/navkit/app/focus.md#focusfocus_next) moves along the tab order (visible, focusable
widgets in tree order).

A key goes to the focused widget first, then to each of its ancestors, until a handler returns `True`. With
nothing focused it reaches only the root.

```python
field = dialog.add(InputLine())
field.can_focus = True        # InputLine already does this
field.focus()                 # False if it cannot take focus now
assert field.focused          # computed; also the :focused state in a stylesheet
```

Set `can_focus` in `__init__` or with markup, never as a plain class attribute: that would shadow the reactive one.

## Keys and the mouse

`on_key` gets a [`KeyEvent`](../../reference/navkit/events.md#keyevent): `name` is the whole key (`"ctrl+shift+f6"`),
`matches()` compares with specs, `char` is the text typed, `is_printable` says whether to insert it.

```python
async def on_key(self, event):
    if event.matches("ctrl+y"):
        self.delete_line()
    elif event.is_printable:
        self.insert(event.char)
    else:
        return False  # not ours: let the ancestors have it
    return True
```

`on_mouse_click` gets a [`MouseClickEvent`](../../reference/navkit/events.md#mouseclickevent) in **the widget's own
coordinates**. It is every mouse report, moves and wheel included, so check `action` and `button`.
A double click arrives as a `DoubleClickEvent` (`on_double_click`) after its press; a paste as a `PasteEvent`
(`on_paste`), offered to the focus path like a key.

```python
async def on_mouse_click(self, event):
    if event.button == "left" and event.action == "press":
        self.cursor = event.y
        return True
    if event.is_wheel:
        self.scroll(-3 if event.button == "wheel_up" else 3)
        return True
    return False
```

Keys bound to commands are a better tool than a long `on_key`; see
[Events, commands and keys](05-events-commands-keys.md).

## Modal widgets and overlays

[`Application.overlay(widget)`](../../reference/navkit/app/focus.md#focusoverlay) adds a widget as the root's last
child, on top of everything. A widget with `modal = True` takes all input while mounted: focus stays inside it,
clicks outside reach nothing, and the application's own key table stands aside. Removing it hands the focus back.

<!-- test -->
```python
from navkit.application import Application
from navkit.events import KeyEvent
from navkit.widget import Widget
from navigator.testing import FakeTerminal, run_app


class Popup(Widget):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.modal = True
        self.can_focus = True

    def render(self, surface):
        surface.draw_box(0, 0, self.width, self.height, self.style, fill=" ")
        surface.draw_text(2, 1, "Esc closes", self.style)

    async def on_key(self, event):
        if event.matches("escape"):
            self.parent.remove(self)
        return True  # a modal keeps every key


class Screen(Widget):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.can_focus = True
        self.seen = []

    async def on_key(self, event):
        self.seen.append(event.name)
        if event.matches("f2"):
            popup = Popup()
            popup.pin_rect(5, 2, 20, 3)  # bound, or it would fill the screen
            self.application.overlay(popup)
        return True


screen = Screen()
app = Application(screen, terminal=FakeTerminal(40, 10))
screen.focus()
modals = []
run_app(app, [
    KeyEvent("f2"),
    lambda app: modals.append(app.modal),
    KeyEvent("a", "a"),          # goes to the popup, not to the screen
    KeyEvent("escape"),
    KeyEvent("b", "b"),          # back to the screen
])
assert isinstance(modals[0], Popup)
assert screen.seen == ["f2", "b"]
assert app.focused is screen and app.modal is None
```

Dialogs, windows and menus are built on this; navml's `Dialog.execute()` overlays itself and answers when it
closes ([Dialogs and controls](09-dialogs-and-controls.md)). A dialog's geometry must be bound for the same reason
as the popup's here.

## The cursor

The terminal's cursor is shown only where a widget on the focus path asks for it.
[`cursor_position()`](../../reference/navkit/widget.md#widgetcursor_position) returns `(x, y)` in the widget's own
coordinates, or `None`. Its shape is the [`caret`](../../reference/navkit/widget.md#widgetcaret) style property.

<!-- test -->
```python
from navkit.application import Application
from navkit.events import KeyEvent
from navkit.reactive import reactive
from navkit.widget import Widget
from navigator.testing import FakeTerminal, run_app


class Line(Widget):
    text: str = reactive("")

    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.can_focus = True

    def render(self, surface):
        surface.fill(0, 0, self.width, 1, " ", self.style)
        surface.draw_text(0, 0, self.text, self.style)

    def cursor_position(self):
        return (len(self.text), 0)

    async def on_key(self, event):
        if event.is_printable:
            self.text += event.char
            return True
        if event.matches("backspace"):
            self.text = self.text[:-1]
            return True
        return False


line = Line()
app = Application(line, terminal=FakeTerminal(20, 1))
line.focus()
run_app(app, [KeyEvent("h", "h"), KeyEvent("i", "i"), KeyEvent("x", "x"), KeyEvent("backspace")])
assert line.text == "hi"
assert line.cursor_position() == (2, 0)
```
