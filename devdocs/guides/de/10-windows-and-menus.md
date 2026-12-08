<!-- source: 805c5d2b0d41 -->
# Fenster und Menüs

Fenster liegen überlappend auf einem [`Desktop`](../../reference/navml/widgets/desktop/desktop.md#desktop), jedes ein
[`Window`](../../reference/navml/widgets/window/window.md#window), das der Benutzer ziehen, in der Größe ändern, zoomen
und schließen kann. Menüs sind Bäume unsichtbarer Eintrags-Widgets, die eine
[`MenuBar`](../../reference/navml/widgets/menu/menu_bar/menu_bar.md#menubar) oder ein
[`PopupMenu`](../../reference/navml/widgets/menu/popup_menu/popup_menu.md#popupmenu) anzeigt.

## Ein Fenster im Markup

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

- **Das Rechteck ist Zustand.** Ziehen, Größenänderung und Zoom weisen `x`, `y`, `width` und `height` zu; geben Sie
  ihnen daher Startwerte mit `=`, nie eine Bindung.
- `first_focus` nennt das Steuerelement, das die Tastatur bekommt, sobald das Fenster aktiv wird.
- `zoomable`, `resizable`, `closable` und `tileable` (alle standardmäßig an) schalten die Teile des Rahmens ab.
- `zoomed = True` öffnet es so, dass es den Desktop ausfüllt.

## Öffnen, nach vorn holen und schließen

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

| Aufruf | Bewirkt |
|---|---|
| [`Desktop.open(window)`](../../reference/navml/widgets/desktop/desktop.md#desktopopen) | oben hinzufügen, nummerieren, ihm die Tastatur geben |
| [`Desktop.activate(window)`](../../reference/navml/widgets/desktop/desktop.md#desktopactivate) | nach vorn holen und dem Steuerelement, das die Tastatur hatte, sie zurückgeben |
| [`Window.move_to(x, y)`](../../reference/navml/widgets/window/window.md#windowmove_to), [`resize_to(w, h)`](../../reference/navml/widgets/window/window.md#windowresize_to), [`locate(x, y, w, h)`](../../reference/navml/widgets/window/window.md#windowlocate) | platzieren, auf dem Desktop und über der Mindestgröße gehalten |
| [`Window.toggle_zoom()`](../../reference/navml/widgets/window/window.md#windowtoggle_zoom) | den Desktop ausfüllen oder zurück |
| [`Window.begin_move()`](../../reference/navml/widgets/window/window.md#windowbegin_move) | Ctrl+F5: Pfeile verschieben, Shift+Pfeile ändern die Größe, Enter behält, Esc macht rückgängig |
| [`Desktop.tile()`](../../reference/navml/widgets/desktop/desktop.md#desktoptile), [`cascade()`](../../reference/navml/widgets/desktop/desktop.md#desktopcascade), [`close_all()`](../../reference/navml/widgets/desktop/desktop.md#desktopclose_all) | Fenster > Nebeneinander, Überlappend, Alle schließen |
| [`Window.request_close()`](../../reference/navml/widgets/window/window.md#windowrequest_close) | schließen, wie der Benutzer es verlangt hat: fragt zuerst nach, wenn das Fenster es muss |
| [`Window.close()`](../../reference/navml/widgets/window/window.md#windowclose) | sofort schließen, ohne Fragen |

`Desktop.open_windows` ist ein reaktives Tupel der Fenster, das ersetzt wird, wenn eines geöffnet oder geschlossen
wird; binden Sie daran, um alle anzuzeigen. Fenster > Liste (Alt+0) ist der Befehl `WindowManager`, den der Desktop
ausführt; er führt jedes Fenster unter seinem
[`list_name()`](../../reference/navml/widgets/window/window.md#windowlist_name) auf, den ein Fenster überschreiben
kann.

Die eigenen Tasten des Desktops: Ctrl+F5 Größe/Position, Alt+Z Zoom, F9/Shift+F9 nächstes/vorheriges, Ctrl+F4
schließen, Alt+0 die Liste.

## Vor dem Schließen nachfragen

Ein Fenster, das etwas zu verlieren hat, sagt das in
[`must_ask()`](../../reference/navml/widgets/window/window.md#windowmust_ask), das synchron ist, und fragt in
[`ask_to_close()`](../../reference/navml/widgets/window/window.md#windowask_to_close) nach, das einen Dialog zeigen
darf. Das Schließsymbol, Ctrl+F4, Alle schließen und das Beenden laufen alle über diese beiden.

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

## Die Menüleiste im Markup

Menüs werden als Baum geschrieben. `SubMenu` öffnet ein Feld, `MenuItem` fordert einen Befehl an, `MenuLine` ist ein
Trenner. Die Inline-Form hält jeden Eintrag auf einer Zeile:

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

- Ein Eintrag, dessen Befehl gerade nichts ausführen kann, ist ausgegraut; ein Eintrag ohne `command` ist immer
  ausgegraut.
- `key` wird nur angezeigt, solange keine Tastentabelle den Befehl bindet; eine gebundene Taste wird aus der
  Tastenbelegung gelesen.
- `tooltip` erscheint über dem offenen Menü; `help_topic` ist das, was F1 zeigt, während der Eintrag hervorgehoben ist.
- Ein ✓ neben einem Eintrag ist `checks()` des Befehls (eine `checked:`-Zeile in einem `commands:`-Block);
  `ticked: True` setzt es in jedem Fall.
- Geben Sie jedem Untermenü eine `id`: Darüber findet Python es (`main_menu.window`).

## Das eigene Menü eines Fensters

Ein `SubMenu`-Kind eines Fensters kommt in die Leiste, solange dieses Fenster aktiv ist, platziert durch
`after`/`before` (eine englische Beschriftung der Leiste). `local_menu` macht dasselbe Menü zu seinem Menü für
Rechtsklick und Shift+F10:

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

Die Leiste zeigt solche Menüs, wenn ihr
[`context`](../../reference/navml/widgets/menu/menu_bar/menu_bar.md#menubarcontext) das Fenster ist; Navigator bindet
ihn an das aktive Fenster des Desktops.

## Menüs aus Python

`MenuBar` und `SubMenu` teilen sich die Methoden von
[`MenuContainer`](../../reference/navml/widgets/menu/sub_menu/sub_menu.md#menucontainer). Ein Anker (`before=`,
`after=`, `remove_entry`) ist ein Eintrag, seine englische Beschriftung ohne Tilden oder ein Befehl.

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

## Popup-Menüs

Ein [`PopupMenu`](../../reference/navml/widgets/menu/popup_menu/popup_menu.md#popupmenu) zeigt ein `SubMenu` an
beliebiger Stelle und antwortet mit dem gewählten `MenuItem` oder `None`. Wie ein Dialog wird es mit `spawn` gestartet
und dort mit `await` erwartet.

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

## Kontextmenüs

Ein Rechtsklick, die Menütaste oder Shift+F10 öffnet das Kontextmenü eines Widgets. Ein Fenster bekommt eines aus
`local_menu`. Jedes andere Widget mischt
[`ContextMenuHost`](../../reference/navml/widgets/menu/context_menu/context_menu.md#contextmenuhost) ein und enthält ein
[`ContextMenu`](../../reference/navml/widgets/menu/context_menu/context_menu.md#contextmenu)-Kind, das nie in die
Leiste kommt:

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

Der gewählte Befehl wird vom Host aus ausgeführt, nicht von dem, was gerade die Tastatur hatte. Überschreiben Sie
[`context_menu()`](../../reference/navml/widgets/menu/context_menu/context_menu.md#contextmenuhostcontext_menu), um ein
Menü zu bauen, das davon abhängt, was unter dem Mauszeiger liegt.

## Die Befehlspalette

Alt+Shift+P öffnet die Befehlspalette von Navigator: jedes aktive oder ausgegraute `MenuItem` mit einem Befehl, von dort
aus, wo die Tastatur war, dazu jeder Befehl mit Titel, den eine Tastentabelle dort bindet. Ein neuer Befehl braucht
nichts weiter, um zu erscheinen: Ein Menüeintrag oder eine Tastenbelegung mit einem `title` genügt.
