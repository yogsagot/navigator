# Events, commands and keys

Input travels down to the focused widget; a widget's own events travel up from it. A command is an event the user
asks for, by key, menu or button, wherever the keyboard is.

## Events and their handlers

An [`Event`](../../reference/navkit/events.md#event) is a frozen dataclass. Its handler name is derived from the class
name: strip `Event`, snake-case the rest, prefix `on_`.

| Event | Handler |
|---|---|
| `KeyEvent` | `on_key` |
| `MouseClickEvent` | `on_mouse_click` |
| `DoubleClickEvent` | `on_double_click` |
| `PasteEvent` | `on_paste` |
| `ClickEvent` (yours) | `on_click` |
| `MakeDirectory` (a command) | `on_make_directory` |

Every handler is `async def` and returns `True` when it has dealt with the event.

## Emitting your own

Declare the event, list it in the widget's `emits`, and [`emit()`](../../reference/navkit/widget.md#widgetemit) it.
The event goes to the widget itself, then each ancestor, then the application, stopping at the first handler that
returns `True`.

```python
from dataclasses import dataclass

from navkit.events import Event


@dataclass(frozen=True, slots=True)
class PickedEvent(Event):  # handled by on_picked
    name: str
```

<!-- test -->
```python
from navkit.application import Application
from navkit.events import Event, KeyEvent
from navkit.widget import Widget
from navigator.testing import FakeTerminal, run_app


class PickedEvent(Event):  # no fields, so no @dataclass needed
    pass


class Chooser(Widget):
    emits = (PickedEvent,)

    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.can_focus = True

    async def on_key(self, event):
        if event.matches("enter"):
            await self.emit(PickedEvent())
            return True
        return False


class Window(Widget):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.picked = 0
        self.chooser = self.add(Chooser())

    async def on_picked(self, event):
        self.picked += 1
        return True


window = Window()
app = Application(window, terminal=FakeTerminal())
window.chooser.focus()
run_app(app, [KeyEvent("enter")])
assert window.picked == 1
```

Markup wires a child's event to a method by its id: `on_<id>_<event>` (see [The `.nml` language](07-nml-syntax.md)).

## Commands

A [`Command`](../../reference/navkit/commands.md#command) is an event with a `title` for menus and the key bar. It is
emitted from the focused widget outwards, so **the nearest widget with the handler runs it**, whoever bound the key.

```python
from dataclasses import dataclass

from navkit.commands import Command


class MakeDirectory(Command):
    title = "Make directory"
    key_title = "MkDir"  # shorter, for the key bar


@dataclass(frozen=True, slots=True)
class GoTo(Command):  # a command with fields is a dataclass
    title = "Go to"
    line: int = 0
```

## Key tables

A widget's `keys` maps key specs to commands. When a key reaches a widget on the focus path, its table is looked up
before its `on_key`. Tables merge down the class hierarchy, a subclass's binding winning.

<!-- test -->
```python
from navkit.application import Application
from navkit.commands import Command
from navkit.events import KeyEvent
from navkit.widget import Widget
from navigator.testing import FakeTerminal, run_app


class Save(Command):
    title = "Save"


class Editor(Widget):
    keys = {"ctrl+s": Save, "f2": Save}

    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.can_focus = True
        self.saved = 0
        self.modified = False

    def refusal(self, command):
        if isinstance(command, Save) and not self.modified:
            return "Nothing to save"
        return ""

    async def on_save(self, command):
        self.saved += 1
        self.modified = False
        return True

    async def on_key(self, event):
        if event.is_printable:
            self.modified = True
            return True
        return False


editor = Editor()
app = Application(editor, terminal=FakeTerminal())
editor.focus()
run_app(app, [KeyEvent("f2"), KeyEvent("a", "a"), KeyEvent("s", ctrl=True)])
assert editor.saved == 1  # the first F2 found Save disabled, so the key fell through
assert not app.command_enabled(Save)
```

- **Key specs** are lower case, modifiers in the order `ctrl+alt+shift+super`; a space is `space`, `+` is `plus`.
  A chord is keys separated by a blank: `"ctrl+k b"`. A spec that cannot match a key is refused when the class is
  created.
- **A command nobody handles is disabled**, and a disabled command's key falls through as if unbound.
- **The nearest handler decides.** Override [`refusal(command)`](../../reference/navkit/widget.md#widgetrefusal) to
  say why not (a greyed menu item or key bar item shows it as a tooltip);
  [`enables()`](../../reference/navkit/widget.md#widgetenables) is `not refusal(...)`.
- [`checks(command)`](../../reference/navkit/widget.md#widgetchecks) returns `True`/`False` for a toggle, which a menu
  shows as a tick; `None` for anything else.
- Read these from reactive state: menus and the key bar ask them every frame.

In markup the table is a `keys:` block on the root:

```nml
from navkit.widget import Widget
from navml.widgets.dialog.commands import Cancel, Default

Picker(Widget):
    keys:
        escape: Cancel
        enter: Default
```

## The application's table

`Application.keys` is consulted before any widget, for keys that must work anywhere, and **stands aside while a
modal is up**. The application's own `on_key` sees a key after that table and before the widgets.

```python
from navkit.application import Application
from navkit.commands import Command


class Quit(Command):
    title = "Quit"


class MyApp(Application):
    keys = {"alt+x": Quit, "f10": OpenMenu}

    async def on_quit(self, command):
        self.exit()
        return True
```

## Running a command from code

[`run_command(binding, start=None)`](../../reference/navkit/app/input.md#inputrun_command) asks for a command as if
its key had been pressed; menu items and key bar buttons call it.
[`command_enabled()`](../../reference/navkit/app/input.md#inputcommand_enabled) and
[`command_checked()`](../../reference/navkit/app/input.md#inputcommand_checked) answer what a menu needs to show.

```python
async def on_mouse_click(self, event):
    if event.action == "press":
        await self.application.run_command(GoTo(line=1))
        return True
    return False
```

## The key bar

Navigator's key bar is read off the bindings: [`app.bindings()`](../../reference/navkit/app/input.md#inputbindings)
is every key that asks for a command from where the keyboard is now, nearest first.
[`key_label()`](../../reference/navkit/commands.md#key_label) spells a key for show, and
[`key_for()`](../../reference/navkit/commands.md#key_for) finds the key that runs a command.

<!-- test -->
```python
from navkit.application import Application
from navkit.commands import Command, key_for, key_label
from navkit.widget import Widget


class View(Command):
    title = "View"


class Edit(Command):
    title = "Edit"


class Files(Widget):
    keys = {"f3": View, "f4": Edit}

    async def on_view(self, command):
        return True


files = Files()
app = Application(files)
files.can_focus = True
files.focus()
assert {key: type(command) for key, command in app.bindings().items()} == {"f3": View, "f4": Edit}
assert app.command_enabled(View) and not app.command_enabled(Edit)  # nobody handles Edit
assert key_label(key_for(app, View)) == "F3"
```

So a key bar shows *F3 View* in full and *F4 Edit* greyed. Keys a widget takes without a table (a list's Space,
a mode's arrows) are offered to the key bar by
[`key_hints()`](../../reference/navkit/widget.md#widgetkey_hints) as `(label, caption)` pairs. Every key hint belongs on
the key bar, never in a window's frame.
