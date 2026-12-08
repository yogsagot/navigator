# Reactive values

A reactive attribute looks like a plain attribute but remembers who read it. Change it, and everything derived
from it is out of date; the widgets that painted it repaint. All of it lives in
[`navkit.reactive`](../../reference/navkit/reactive.md).

| Declaration | What it is |
|---|---|
| [`reactive(default)`](../../reference/navkit/reactive.md#reactive) | a source: a value you assign |
| [`computed`](../../reference/navkit/reactive.md#computed) | a value derived from others, recomputed when read after they change |
| [`bind(expression)`](../../reference/navkit/reactive.md#bind) | a reactive attribute of *one instance* following an expression |
| [`effect(obj, function)`](../../reference/navkit/reactive.md#effect) | a side effect re-run after its inputs change |

## `reactive` and `computed`

<!-- test -->
```python
from navkit.reactive import computed, reactive


class Selection:
    names: tuple[str, ...] = reactive(())
    cursor: int = reactive(0)

    @computed
    def current(self) -> str | None:
        return self.names[self.cursor] if self.names else None


selection = Selection()
selection.names = ("a.txt", "b.txt")
selection.cursor = 1
assert selection.current == "b.txt"  # recomputed on read, once
```

Any object with a `__dict__` can carry them; on a [`Widget`](../../reference/navkit/widget.md#widget), a change to
any reactive attribute asks for a repaint. Give a mutable default with `factory=`:
`entries: list = reactive(factory=list)`.

**A write is checked against the annotation.** `count: int = reactive(0)` refuses a `str` with
[`ReactiveTypeError`](../../reference/navkit/reactive.md#reactivetypeerror) (a `TypeError`). Annotate as `Any`, or not
at all, to skip the check.

## Collections must be replaced

A change is noticed when the attribute is assigned a *different* value. Mutating a list in place and assigning it
back changes nothing.

```python
panel.entries.append(entry)               # nobody is told
panel.entries = panel.entries             # still nobody: the same object

panel.entries = [*panel.entries, entry]   # a new list: noticed
widget.classes = widget.classes | {"hot"} # frozensets the same way (or add_class())
```

## A computed may not write

A computed is pure: it may be re-run at any moment, even in the middle of a paint. Assigning a reactive attribute
from one raises [`ReactiveError`](../../reference/navkit/reactive.md#reactiveerror). Use an effect for that.

```python
class Panel(Widget):
    @computed
    def total(self):
        self.status = "counting"  # ReactiveError: Panel.total is computed and may not assign Panel.status
        return sum(entry.size for entry in self.entries)
```

## Bindings

`obj.attr = bind(lambda obj: ...)` makes one instance's attribute follow an expression. The expression gets the
object that owns the attribute; it runs lazily and re-runs only when something it read has changed. This is what
markup's property expressions compile to.

<!-- test -->
```python
from navkit.reactive import ReactiveError, bind, is_bound, reactive, unbind
from navkit.widget import Widget

parent = Widget(width=80, height=25)
child = parent.add(Widget())
child.width = bind(lambda w: w.parent.width // 2)
assert child.width == 40
parent.width = 100
assert child.width == 50

try:
    child.width = 10  # assigning over a live binding raises
except ReactiveError:
    pass

unbind(child, Widget.width)  # keeps the last value; now assignable again
child.width = 10
assert not is_bound(child, Widget.width)
```

- **Assigning a value over a live binding raises.** `unbind()` first, or assign another `bind()` to replace it.
- [`unbind()`](../../reference/navkit/reactive.md#unbind), [`is_bound()`](../../reference/navkit/reactive.md#is_bound)
  and [`peek()`](../../reference/navkit/reactive.md#peek) name the attribute by its class attribute
  (`Widget.width`), not by a string.
- `bind()` on an attribute that is not reactive is simply stored: nothing follows. Its repr,
  `<unassigned binding ...>`, gives that away.
- A widget property that the widget itself navigates, such as a panel's `path`, cannot be bound: it is assigned
  as the user moves. Give it a starting value instead.

## Effects

An effect runs once at once (which is how it learns what it reads), then again after any of those values changes.
It runs **after the batch of events, before the paint**, never in the middle of a handler. It may assign, read the
disk through a thread, or anything else.

<!-- test -->
```python
from navkit.application import Application
from navkit.events import KeyEvent
from navkit.reactive import effect, reactive
from navkit.widget import Widget
from navigator.testing import FakeTerminal, run_app


class Viewer(Widget):
    path: str = reactive("")
    title: str = reactive("")

    def mounted(self):
        # In mounted(), not __init__: remove() disposes a widget's effects.
        effect(self, Viewer._retitle)

    def _retitle(self):
        self.title = f"View: {self.path or 'nothing'}"

    async def on_key(self, event):
        self.path = "/etc/hosts"
        return True


viewer = Viewer()
run_app(Application(viewer, terminal=FakeTerminal()), [KeyEvent("enter")])
assert viewer.title == "View: /etc/hosts"
```

**Effects belong in `mounted()`** for any widget that can be removed and put back:
[`remove()`](../../reference/navkit/widget.md#widgetremove) disposes the effects of the whole subtree, and a widget
put back is mounted again. `effect()` returns a handle whose `dispose()` stops it earlier.

Use [`peek(obj, Class.attr)`](../../reference/navkit/reactive.md#peek) to read a value inside an effect without
depending on it, typically the attribute the effect is about to assign.

## Testing without an application

With no loop running, nothing flushes the queued effects. A test that changes a model directly calls
[`settle()`](../../reference/navigator/testing.md#settle) before asserting.

<!-- test -->
```python
from navkit.reactive import effect, reactive
from navigator.testing import settle


class Model:
    query: str = reactive("")


model = Model()
searches = []
effect(model, lambda m: searches.append(m.query))
model.query = "*.py"
assert searches == [""]  # queued, not run
settle()
assert searches == ["", "*.py"]
```
