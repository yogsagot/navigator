# The `.nml` language

A `.nml` document declares one widget class: its properties, its children and how they are placed, and one-line
reactions to events. The build turns it into Python (see [Components](08-components.md)). The syntax is
indentation-based, like Kivy's; the model is QML's: a tree of widgets whose property values are expressions that
stay up to date.

## A whole document

```nml
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.check_boxes import CheckBoxes
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.field import Field

#: Ask for a file's new name.
RenameDialog(Dialog):
    #: The name before the rename.
    property old_name: ""

    modal_width: 52
    modal_height: 10
    title: "Rename"

    Field:
        id: entry
        y: 2
        anchors:
            left: 2
            right: 14
        label_text: "~N~ew name"
        label_width: 10

    Button:
        id: browse
        y: 2
        width: 11
        height: 2
        anchors:
            right: 2
        text: "~B~rowse"

    CheckBoxes:
        id: options
        y: 4
        height: 1
        anchors:
            left: 2
            right: 2
        items: ["~K~eep the extension"]
        visible: "." in root.old_name
```

Top to bottom: Python imports, a `#:` doc comment, the root block naming the class and its base, a declared property,
three lines setting properties the base declares, then three children, each a block of its own.

## Lexical rules

- Blocks are made by indentation, with spaces. A tab is an error.
- A line ending in `:` with nothing after it opens a block.
- A logical line continues only while a bracket is open, as in Python.
- `#` starts a comment only when a space, the end of the line or `:` follows it, so `#1e1e2e` in a `style:` block is a
  colour.
- `#:` lines directly above a declaration, a property line or a child are its documentation. The generator copies
  them into the Python it writes.

```nml
from navml.widgets.dialog.static_text import StaticText

Banner:
    # An ordinary comment: dropped.
    #: The text shown.  Kept: it documents the property.
    property message: ""

    StaticText:
        x: 1
        width: max(0, parent.width - 2)
        text: parent.message
        style:
            bg: #1e1e2e
```

## Imports and the root block

A document names its types with ordinary Python `from ... import ...` lines, copied verbatim into the generated
module. `import *` and `from __future__` are refused.

The root block's head names the class. `Name(Base):` derives from an imported class; a bare `Name:` derives from
[`Widget`](../../reference/navkit/widget.md#widget).

```nml
from navml.widgets.window import Window

#: A window on the desktop.
NotesWindow(Window):
    title: "Notes"
```

- The root block takes no `id`: it is `root` in every expression.
- Write a bare `Banner:`, never `Banner(Widget):`; a named base must be imported.
- A child's type must be constructible with no arguments: a child block compiles to `Type(parent=self)`.

## Children and ids

A capitalised head inside a block is a child widget. An `id` makes it an attribute of the root, reachable from every
expression in the document and from the Python half.

```nml
from navml.widgets.dialog.input_line import InputLine
from navml.widgets.dialog.label import Label

Prompt:
    Label:
        x: 0
        width: 8
        text: "~Q~uery"
        link: query

    InputLine:
        id: query
        x: 9
        width: max(0, parent.width - 9)
```

- An id is unique in the document and must not shadow a property of the root (`name` is `Widget.name`, so it is
  refused).
- In Python the child is `prompt.query`.

## Property lines

`name: expression` sets a property. An expression that reads anything reactive becomes a **binding**: it is evaluated
again whenever what it read changes.

```nml
from navml.widgets.dialog.static_text import StaticText

Status:
    property count: 0

    StaticText:
        id: line
        width: parent.width
        text: "Nothing" if root.count == 0 else str(root.count)
        visible: parent.height > 0
```

Names in an expression resolve in this order:

| Name | Means |
|---|---|
| `self` | the widget the line is on |
| `parent` | that widget's parent |
| `root` | the component the document declares |
| a property of the widget itself (`width`, `text`) | that property |
| an `id` | that child of the root |
| anything else | a global: a builtin or an import |

A bare name means the widget's own property first: under a `Label`, `text` is the label's caption even if there is
an `id: text`. Write `root.text` to reach the child.

A line that reads nothing reactive is a plain assignment (`width: 11`). A line reading an imported module or object
(`SETTINGS.interface.clock`) is bound, since that can change.

## Set once: `name = expression`

`=` instead of `:` evaluates the expression once, while the widget is built, and assigns the result. Use it for a
property the widget itself changes later (a panel's path, a window's rectangle), which a binding would forbid.

```nml
from navml.widgets.window import Window

#: Opens at a fixed place; the user moves it afterwards.
ToolWindow(Window):
    x = 4
    y = 2
    width = 40
    height = 12
    title: "Tools"
```

Assigning over a live binding raises, so anything that navigates a property must not bind it.

## Declarations

Five directive lines declare things on the root's class. All are root-block lines.

```nml
from navml.widgets.dialog.input_line import InputLine

Search:
    #: A new reactive property, with its default.
    property case_sensitive: False

    #: A property a stylesheet sets: its default, then the other values allowed.
    style_property icons: auto | none

    #: Another name for a child's property, read and written through.
    alias query: entry.value

    #: Override a plain class attribute the base already has.
    class default_height: 1

    #: An event class this component emits, created in the generated module.
    event Submitted

    InputLine:
        id: entry
        width: parent.width
```

- `property` values are expressions; the type is inferred from the default.
- `style_property` values are stylesheet values, not Python: `auto | none`, `0`, `true`.
- `alias` targets are `id.attribute`, one level deep. A binding assigned through an alias is evaluated against the
  aliasing widget.
- `class` must name an attribute the base already has, and its value may use only the imports.
- `event Submitted` gives the class an `emits` entry and a handler name, `on_submitted`. An event the Python half
  emits is declared in Python instead, never in both.

## Handlers

`on_<event>: statement` on a widget is a one-line handler. Its one argument is `event`; it always consumes the event.
`await` is allowed.

```nml
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.dialog import Dialog

AskDialog(Dialog):
    buttons: "none"
    event Picked

    Button:
        id: pick
        x: 2
        y: 2
        width: 11
        height: 2
        text: "~P~ick"
        on_click: await root.emit(Picked())

    Button:
        id: later
        x: 15
        y: 2
        width: 11
        height: 2
        text: "~L~ater"
        on_click: root.close("later")
```

- A line may only handle an event the widget's class emits (`Button` emits `ClickEvent`, so `on_click`).
- Anything longer than one statement is a method in the Python half, which the line calls.
- To start a dialog from a handler, hand it to `spawn`: `on_click: root.spawn(root.edit_link())`. Never await a
  dialog inside a handler.

Every child with an `id` also gets an `on_<id>_<event>` method for each event its class emits. The generated one
does nothing; override it in the Python half:

```nml
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.dialog import Dialog

PathDialog(Dialog):
    Button:
        id: browse
        x: 2
        y: 2
        width: 11
        height: 2
        text: "~B~rowse"
```

```python
# path_dialog.py
from navkit.events import Event
from navml.widgets.dialog.dialog import Dialog


class PathDialog(Dialog):
    async def on_browse_click(self, event: Event) -> bool:
        self.spawn(self.browse())
        return True

    async def browse(self) -> None:
        ...
```

An explicit `on_click:` line on that child replaces the `on_browse_click` route.

## The inline child form

A child's head may carry its properties as keyword arguments. Each becomes the property line it stands for, so the
result is the same as the block form. A body may still follow.

```nml
from navml.commands import CloseWindow, ZoomWindow
from navml.widgets.menu.menu_item import MenuItem
from navml.widgets.menu.menu_line import MenuLine
from navml.widgets.menu.sub_menu import SubMenu
from navml.widgets.window import Window

ViewerWindow(Window):
    SubMenu: text='~V~iew', after='File'
        id: view_menu
        tooltip: "What the viewer shows"
        MenuItem: text='~Z~oom', command=ZoomWindow, key='Alt-Z'
        MenuLine:
        MenuItem: text='~C~lose', command=CloseWindow
            tooltip: "Close this window"
```

Not allowed on the head: `id=`, `on_*=`, and the blocks (`style`, `keys`, `anchors`, `when`). The root block has no
inline form.

## `style:`

A `style:` block on any widget is a stylesheet declaration set for that widget alone. It is checked at build time;
`$variables` are resolved when the program runs. See [Stylesheets](06-stylesheets.md).

```nml
from navml.widgets.dialog.static_text import StaticText

Footer:
    style:
        bg: $dialog-bg

    StaticText:
        width: parent.width
        text: "Ready"
        style:
            fg: yellow
            bold: true
```

## `keys:`

On the root only: the component's key table, key spec to command.

```nml
from navml.commands import CloseWindow, ZoomWindow
from navml.widgets.window import Window

LogWindow(Window):
    keys:
        escape: CloseWindow
        f5: ZoomWindow
        ctrl+k z: ZoomWindow
```

`ctrl+k z` is a chord: two keys in turn. See [Events, commands and keys](05-events-commands-keys.md).

## `commands:`

On the root only: the commands this component handles, one statement each. `enabled:` and `checked:` lines under a
command say when it can run and whether a menu ticks it.

```nml
from navml.commands import ZoomWindow
from navml.widgets.dialog.commands import Clear
from navml.widgets.dialog.input_line import InputLine
from navml.widgets.window import Window

EditorWindow(Window):
    commands:
        ZoomWindow: root.toggle_zoom()
            checked: root.zoomed
        Clear: root.entry.value = ""
            enabled: root.entry.value != ""

    InputLine:
        id: entry
        x: 1
        y: 1
        width: max(0, parent.width - 2)
```

Each line compiles to the method the command is delivered to (`on_zoom_window`, `on_clear`). A handler that needs
more than one statement, or must decline the command, stays in Python.

## `anchors:`

Where a widget sits, said as edges. The build turns them into `x`/`y`/`width`/`height` bindings.

```nml
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.list_viewer import ListViewer
from navml.widgets.dialog.static_text import StaticText

Picker:
    StaticText:
        id: heading
        anchors:
            left: 1
            right: 1
            top: 0
        text: "Pick one"

    ListViewer:
        id: list
        anchors:
            left: 1
            right: 1
            below: heading + 1
            bottom: 3

    Button:
        id: ok
        width: 11
        height: 2
        anchors:
            center: horizontal
            bottom: 0
        text: "O~K~"
```

| Key | Means |
|---|---|
| `left`, `top` | inset from the parent's start edge |
| `right`, `bottom` | inset from the parent's end edge; alone, the widget keeps its size |
| `after: id + gap`, `below: id + gap` | that far past a sibling's end edge |
| `before: id + gap`, `above: id + gap` | that far short of a sibling's start edge |
| a start and an end on one axis | stretch between them |
| `fill: N` | all four insets |
| `center: horizontal`, `vertical`, `both` | centred in the parent |

An anchored side cannot also be written as a property line. Children of a layout are placed by the layout and take no
anchors.

## `when` blocks

`when CONDITION:` holds property lines (and at most one `anchors:` block) that replace the widget's own while the
condition holds. Each line it replaces must also be written outside it.

```nml
from navml.widgets.dialog.label import Label
from navml.widgets.dialog.radio_buttons import RadioButtons

Choice:
    Label:
        x: 2
        y: 1
        width: 14
        when parent.width < 60:
            y: 2
        text: "~M~ode"
        link: mode

    RadioButtons:
        id: mode
        x: 18
        y: 1
        width: max(0, parent.width - 20)
        height: 1
        when parent.width < 60:
            x: 2
            y: 3
            width: max(0, parent.width - 4)
            height: 2
        items: ["~F~ast", "~S~afe"]
```

Several `when` blocks: the first whose condition holds wins.

## Reserved names

- `self`, `root`, `parent` and `event` mean something in every expression; no id, property or import may take them.
- `when` is a keyword; no property or id may be called that.
- Everything the generator writes for itself starts with `_`, so any other name is free.

## Captions are translated

A string literal given to `text`, `title`, `label_text`, `items` or `prompt` is translated automatically and follows
a language change. Other properties' strings (`key:`, `history_id:`) are names and stay as written. See
[Translation and right-to-left text](13-i18n.md).
