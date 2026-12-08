# Windows and menus

Windows live on a [`Desktop`](../../reference/navml/widgets/desktop/desktop.md#desktop), overlapping, each one a
[`Window`](../../reference/navml/widgets/window/window.md#window) the user can drag, resize, zoom and close. Menus are
trees of invisible entry widgets that a [`MenuBar`](../../reference/navml/widgets/menu/menu_bar/menu_bar.md#menubar) or a
[`PopupMenu`](../../reference/navml/widgets/menu/popup_menu/popup_menu.md#popupmenu) shows.

## A window in markup

```nml
from navml.commands import CloseWindow
from navml.widgets.dialog.list_viewer import ListViewer
from navml.widgets.window import Window

#: A list of bookmarks, in a window of its own.
BookmarkWindow(Window):
    title: "Bookmarks"
    help_topic: "bookmarks.md"
    x = 10
    y = 3
    width = 40
    height = 15
    min_width: 24
    first_focus: list

    keys:
        escape: CloseWindow

    ListViewer:
        id: list
        framed: False
        anchors:
            fill: 1
```

- **The rectangle is state.** A drag, a resize and a zoom assign `x`, `y`, `width` and `height`, so give them starting
  values with `=`, never a binding.
- `first_focus` names the control the keyboard goes to whenever the window becomes active.
- `zoomable`, `resizable`, `closable` and `tileable` (all on by default) switch the chrome's parts off.
- `zoomed = True` opens it filling the desktop.

## Opening, raising and closing

```python
from navml.widgets import Desktop, Window

desktop = Desktop()
notes = desktop.open(Window(title="Notes", x=2, y=1, width=30, height=10))
log = desktop.open(Window(title="Log", x=10, y=4, width=30, height=10))

desktop.active_window          # log: the last opened is on top
desktop.activate(notes)        # bring notes forward with its keyboard
desktop.windows()              # bottom to top
desktop.window_numbered(1)     # notes: Win+1 / Alt+Shift+F1
notes.close()                  # off the desktop; the next one is activated
```

| Call | Does |
|---|---|
| [`Desktop.open(window)`](../../reference/navml/widgets/desktop/desktop.md#desktopopen) | add on top, number it, give it the keyboard |
| [`Desktop.activate(window)`](../../reference/navml/widgets/desktop/desktop.md#desktopactivate) | raise it and give it back the control that had the keyboard |
| [`Window.move_to(x, y)`](../../reference/navml/widgets/window/window.md#windowmove_to), [`resize_to(w, h)`](../../reference/navml/widgets/window/window.md#windowresize_to), [`locate(x, y, w, h)`](../../reference/navml/widgets/window/window.md#windowlocate) | place it, kept on the desktop and above its minimum size |
| [`Window.toggle_zoom()`](../../reference/navml/widgets/window/window.md#windowtoggle_zoom) | fill the desktop, or go back |
| [`Window.begin_move()`](../../reference/navml/widgets/window/window.md#windowbegin_move) | Ctrl+F5: arrows move, Shift+arrows size, Enter keeps, Esc undoes |
| [`Desktop.tile()`](../../reference/navml/widgets/desktop/desktop.md#desktoptile), [`cascade()`](../../reference/navml/widgets/desktop/desktop.md#desktopcascade), [`close_all()`](../../reference/navml/widgets/desktop/desktop.md#desktopclose_all) | Window > Tile, Cascade, Close all |
| [`Window.request_close()`](../../reference/navml/widgets/window/window.md#windowrequest_close) | close as the user asked: asks first if the window must |
| [`Window.close()`](../../reference/navml/widgets/window/window.md#windowclose) | close now, no questions |

`Desktop.open_windows` is a reactive tuple of the windows, replaced when one opens or closes; bind to it to show
them all. Window > List (Alt+0) is the `WindowManager` command, which the desktop runs; it lists each window by
[`list_name()`](../../reference/navml/widgets/window/window.md#windowlist_name), which a window may override.

The desktop's own keys: Ctrl+F5 size/move, Alt+Z zoom, F9/Shift+F9 next/previous, Ctrl+F4 close, Alt+0 the list.

## Asking before closing

A window with something to lose says so in [`must_ask()`](../../reference/navml/widgets/window/window.md#windowmust_ask),
which is synchronous, and asks in
[`ask_to_close()`](../../reference/navml/widgets/window/window.md#windowask_to_close), which may show a dialog. The close
icon, Ctrl+F4, Close all and quitting all go through them.

<!-- test -->
```python
from navkit.application import Application
from navkit.events import KeyEvent
from navkit.widget import Widget
from navml.widgets import Desktop, Dialog, Window
from navigator.testing import FakeTerminal, Until, run_app


class Notes(Window):
    def __init__(self, **kwargs) -> None:
        super().__init__(**kwargs)
        self.changed = True

    def must_ask(self) -> bool:
        return self.changed

    async def ask_to_close(self) -> bool:
        answer = await Dialog(
            title=self.title, prompt="Discard the changes?", buttons="yes-no"
        ).execute(self.application)
        return answer is True


root = Widget()
desktop = Desktop(parent=root)
desktop.fill_parent()
app = Application(root, terminal=FakeTerminal(80, 24))

notes = desktop.open(Notes(title="One", x=2, y=1, width=30, height=10))
other = desktop.open(Window(title="Two", x=10, y=4, width=30, height=10))
assert [w.number for w in desktop.windows()] == [1, 2]

desktop.tile()                       # one above the other
assert (notes.y, other.y) == (0, 12)

desktop.activate(notes)
run_app(app, [
    KeyEvent(key="f4", ctrl=True),   # Ctrl+F4: close the active window
    Until(lambda app: isinstance(app.modal, Dialog)),
    KeyEvent(key="enter"),           # Yes
    Until(lambda app: notes not in desktop.windows()),
])
assert desktop.active_window is other and other.number == 1
```

## The menu bar in markup

Menus are written as a tree. `SubMenu` opens a box, `MenuItem` asks for a command, `MenuLine` is a separator. The
inline form keeps each entry on one line:

```nml
from navml.commands import CascadeWindows, CloseWindow, NextWindow, TileWindows, WindowManager, ZoomWindow
from navml.widgets.menu.menu_bar import MenuBar
from navml.widgets.menu.menu_item import MenuItem
from navml.widgets.menu.menu_line import MenuLine
from navml.widgets.menu.sub_menu import SubMenu

#: The application's menu.
MainMenu(MenuBar):
    SubMenu: text='~W~indow'
        id: window
        tooltip: "Arrange and switch windows"
        MenuItem: text='~Z~oom', command=ZoomWindow
        MenuItem: text='~N~ext', command=NextWindow
        MenuLine:
        MenuItem: text='~T~ile', command=TileWindows
        MenuItem: text='C~a~scade', command=CascadeWindows
        SubMenu: text='~M~ore'
            id: window_more
            MenuItem: text='~L~ist...', command=WindowManager, key='Alt-0'
        MenuLine:
        MenuItem: text='~C~lose', command=CloseWindow
            tooltip: "Close the active window"
```

- An item whose command nothing can run right now is greyed; an item with no `command` is always greyed.
- `key` is shown only while no key table binds the command; a bound key is read off the binding.
- `tooltip` shows over the open menu; `help_topic` is what F1 shows while the entry is highlighted.
- A ✓ beside an item is the command's `checks()` (a `checked:` line in a `commands:` block); `ticked: True` ticks it
  regardless.
- Give every submenu an `id`: it is how Python finds it (`main_menu.window`).

## A window's own menu

A `SubMenu` child of a window joins the bar while that window is active, placed by `after`/`before` (an English bar
caption). `local_menu` makes the same menu its right-click and Shift+F10 menu:

```nml
from navml.commands import CloseWindow, ZoomWindow
from navml.widgets.menu.menu_item import MenuItem
from navml.widgets.menu.menu_line import MenuLine
from navml.widgets.menu.sub_menu import SubMenu
from navml.widgets.window import Window

GameWindow(Window):
    title: "Game"
    local_menu: game_menu

    SubMenu: text='~G~ame', after='File'
        id: game_menu
        tooltip: "This window's commands"
        MenuItem: text='~Z~oom', command=ZoomWindow
        MenuLine:
        MenuItem: text='~C~lose', command=CloseWindow
```

The bar shows such menus when its [`context`](../../reference/navml/widgets/menu/menu_bar/menu_bar.md#menubarcontext)
is the window; Navigator binds it to the desktop's active window.

## Menus from Python

`MenuBar` and `SubMenu` share [`MenuContainer`](../../reference/navml/widgets/menu/sub_menu/sub_menu.md#menucontainer)'s
methods. An anchor (`before=`, `after=`, `remove_entry`) is an entry, its English caption without tildes, or a command.

<!-- test -->
```python
from navkit.commands import Command
from navml.widgets import MenuBar


class Greet(Command):
    title = "Greet"


bar = MenuBar()
file = bar.add_submenu("~F~ile")
file.add_item("~O~pen", key="F3")
file.add_line()
file.add_item("~Q~uit")
file.add_item("~G~reet", Greet, before="Quit")

assert [getattr(e, "text", "---") for e in file.entries()] == ["~O~pen", "---", "~G~reet", "~Q~uit"]
assert bar.item_for(Greet).text == "~G~reet"
assert [e.text for e in bar.path_to(Greet)] == ["~F~ile", "~G~reet"]

file.entry("Open").disabled = True    # greyed whatever its command says
file.entry("Quit").hidden = True      # left out of the box
file.move_entry(Greet, after="Open")
file.remove_entry(Greet)
```

## Popup menus

A [`PopupMenu`](../../reference/navml/widgets/menu/popup_menu/popup_menu.md#popupmenu) shows one `SubMenu` anywhere and
answers the `MenuItem` chosen, or `None`. Like a dialog, it is started with `spawn` and awaited there.

<!-- test -->
```python
from navkit.application import Application
from navkit.events import KeyEvent
from navkit.widget import Widget
from navml.widgets import PopupMenu, SubMenu
from navigator.testing import FakeTerminal, Until, run_app

sort = SubMenu()
for caption in ("By ~n~ame", "By ~s~ize", "By ~d~ate"):
    sort.add_item(caption)       # no command: a choice, never greyed

chosen = []


async def pick(app: Application) -> None:
    item = await PopupMenu(sort, 5, 2, title="Sort").execute(app)
    chosen.append(item.text if item is not None else None)


app = Application(Widget(), terminal=FakeTerminal(60, 16))
run_app(app, [
    lambda app: app.spawn(pick(app)),
    KeyEvent(key="s", char="s"),
    Until(lambda app: chosen),
])
assert chosen == ["By ~s~ize"]
```

## Context menus

A right click, the Menu key or Shift+F10 opens a widget's context menu. A window gets one from `local_menu`. Any other
widget mixes in [`ContextMenuHost`](../../reference/navml/widgets/menu/context_menu/context_menu.md#contextmenuhost) and
holds a [`ContextMenu`](../../reference/navml/widgets/menu/context_menu/context_menu.md#contextmenu) child, which never
joins the bar:

```python
from navml.widgets import ContextMenu, ContextMenuHost, ListViewer
from navml.widgets.dialog.commands import ClipboardCopy


class FileList(ContextMenuHost, ListViewer):
    def __init__(self, **kwargs) -> None:
        super().__init__(**kwargs)
        menu = ContextMenu(parent=self)
        menu.add_item("~C~opy", ClipboardCopy)

    def prepare_context(self, x: int, y: int) -> None:
        index = self.index_at(x, y)          # move to the row clicked first
        if index is not None:
            self.cursor = index
```

The chosen command runs from the host, not from whatever had the keyboard. Override
[`context_menu()`](../../reference/navml/widgets/menu/context_menu/context_menu.md#contextmenuhostcontext_menu) to build a
menu that depends on what is under the pointer.

## The command palette

Alt+Shift+P opens Navigator's command palette: every enabled-or-greyed `MenuItem` with a command, from where the
keyboard was, plus every titled command a key table binds there. A new command needs nothing extra to appear: a menu
item or a key binding with a `title` is enough.
