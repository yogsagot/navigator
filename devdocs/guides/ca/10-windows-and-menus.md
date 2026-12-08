<!-- source: 805c5d2b0d41 -->
# Finestres i menús

Les finestres viuen en un [`Desktop`](../../reference/navml/widgets/desktop/desktop.md#desktop), superposades, i
cadascuna és una [`Window`](../../reference/navml/widgets/window/window.md#window) que l'usuari pot arrossegar,
redimensionar, ampliar i tancar. Els menús són arbres de ginys (widgets) d'entrada invisibles que mostra un
[`MenuBar`](../../reference/navml/widgets/menu/menu_bar/menu_bar.md#menubar) o un
[`PopupMenu`](../../reference/navml/widgets/menu/popup_menu/popup_menu.md#popupmenu).

## Una finestra en marcatge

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

- **El rectangle és estat.** Arrossegar, redimensionar i ampliar assignen `x`, `y`, `width` i `height`, així que
  doneu-los valors inicials amb `=`, mai amb una vinculació.
- `first_focus` anomena el control que rep el teclat cada vegada que la finestra passa a ser activa.
- `zoomable`, `resizable`, `closable` i `tileable` (tots activats per defecte) desactiven les parts del marc.
- `zoomed = True` l'obre ocupant tot l'escriptori.

## Obrir, portar al davant i tancar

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

| Crida | Què fa |
|---|---|
| [`Desktop.open(window)`](../../reference/navml/widgets/desktop/desktop.md#desktopopen) | l'afegeix al damunt, la numera i li dona el teclat |
| [`Desktop.activate(window)`](../../reference/navml/widgets/desktop/desktop.md#desktopactivate) | la porta al davant i li torna el control que tenia el teclat |
| [`Window.move_to(x, y)`](../../reference/navml/widgets/window/window.md#windowmove_to), [`resize_to(w, h)`](../../reference/navml/widgets/window/window.md#windowresize_to), [`locate(x, y, w, h)`](../../reference/navml/widgets/window/window.md#windowlocate) | la col·loca, dins de l'escriptori i per damunt de la seva mida mínima |
| [`Window.toggle_zoom()`](../../reference/navml/widgets/window/window.md#windowtoggle_zoom) | ocupa tot l'escriptori, o torna enrere |
| [`Window.begin_move()`](../../reference/navml/widgets/window/window.md#windowbegin_move) | Ctrl+F5: les fletxes la mouen, Shift+fletxes la redimensionen, Enter ho manté, Esc ho desfà |
| [`Desktop.tile()`](../../reference/navml/widgets/desktop/desktop.md#desktoptile), [`cascade()`](../../reference/navml/widgets/desktop/desktop.md#desktopcascade), [`close_all()`](../../reference/navml/widgets/desktop/desktop.md#desktopclose_all) | *Finestra > Mosaic*, *Cascada*, *Tanca-ho tot* |
| [`Window.request_close()`](../../reference/navml/widgets/window/window.md#windowrequest_close) | la tanca com ho ha demanat l'usuari: pregunta abans si la finestra ho requereix |
| [`Window.close()`](../../reference/navml/widgets/window/window.md#windowclose) | la tanca ara, sense preguntes |

`Desktop.open_windows` és una tupla reactiva de les finestres, que se substitueix quan se n'obre o se'n tanca una;
vinculeu-vos-hi per mostrar-les totes. *Finestra > Llista* (Alt+0) és l'ordre `WindowManager`, que executa
l'escriptori; enumera cada finestra pel seu
[`list_name()`](../../reference/navml/widgets/window/window.md#windowlist_name), que una finestra pot sobreescriure.

Les tecles pròpies de l'escriptori: Ctrl+F5 mida/moure, Alt+Z ampliar, F9/Shift+F9 següent/anterior, Ctrl+F4 tancar,
Alt+0 la llista.

## Preguntar abans de tancar

Una finestra que té alguna cosa a perdre ho diu a
[`must_ask()`](../../reference/navml/widgets/window/window.md#windowmust_ask), que és síncron, i pregunta a
[`ask_to_close()`](../../reference/navml/widgets/window/window.md#windowask_to_close), que pot mostrar un diàleg. La
icona de tancament, Ctrl+F4, *Tanca-ho tot* i sortir del programa passen tots per aquests mètodes.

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

## La barra de menús en marcatge

Els menús s'escriuen com un arbre. `SubMenu` obre una caixa, `MenuItem` demana una ordre i `MenuLine` és un
separador. La forma en línia manté cada entrada en una sola línia:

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

- Una entrada l'ordre de la qual ara no pot executar res surt en gris; una entrada sense `command` sempre surt en
  gris.
- `key` només es mostra mentre cap taula de tecles no vincula l'ordre; una tecla vinculada es llegeix de la
  vinculació.
- `tooltip` es mostra damunt del menú obert; `help_topic` és el que mostra F1 mentre l'entrada està ressaltada.
- Una ✓ al costat d'una entrada és el `checks()` de l'ordre (una línia `checked:` en un bloc `commands:`);
  `ticked: True` la marca igualment.
- Doneu un `id` a cada submenú: és com el troba Python (`main_menu.window`).

## El menú propi d'una finestra

Un fill `SubMenu` d'una finestra s'afegeix a la barra mentre aquella finestra és activa, situat per `after`/`before`
(un títol anglès de la barra). `local_menu` fa del mateix menú el menú del clic dret i de Shift+F10:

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

La barra mostra aquests menús quan el seu
[`context`](../../reference/navml/widgets/menu/menu_bar/menu_bar.md#menubarcontext) és la finestra; Navigator el
vincula a la finestra activa de l'escriptori.

## Menús des de Python

`MenuBar` i `SubMenu` comparteixen els mètodes de
[`MenuContainer`](../../reference/navml/widgets/menu/sub_menu/sub_menu.md#menucontainer). Una referència de posició
(`before=`, `after=`, `remove_entry`) és una entrada, el seu títol anglès sense titlles, o una ordre.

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

## Menús emergents

Un [`PopupMenu`](../../reference/navml/widgets/menu/popup_menu/popup_menu.md#popupmenu) mostra un `SubMenu` a qualsevol
lloc i respon el `MenuItem` triat, o `None`. Com un diàleg, s'engega amb `spawn` i s'espera allà.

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

## Menús contextuals

Un clic dret, la tecla Menú o Shift+F10 obren el menú contextual d'un giny. Una finestra n'obté un de `local_menu`.
Qualsevol altre giny incorpora el mixin
[`ContextMenuHost`](../../reference/navml/widgets/menu/context_menu/context_menu.md#contextmenuhost) i conté un fill
[`ContextMenu`](../../reference/navml/widgets/menu/context_menu/context_menu.md#contextmenu), que mai no s'afegeix a la
barra:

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

L'ordre triada s'executa des de l'amfitrió, no des del que tenia el teclat. Sobreescriviu
[`context_menu()`](../../reference/navml/widgets/menu/context_menu/context_menu.md#contextmenuhostcontext_menu) per
construir un menú que depengui del que hi ha sota el punter.

## La paleta d'ordres

Alt+Shift+P obre la paleta d'ordres de Navigator: cada `MenuItem` amb una ordre, activat o en gris, des d'on era el
teclat, més cada ordre amb títol que hi vincula una taula de tecles. Una ordre nova no necessita res més per aparèixer-hi:
n'hi ha prou amb una entrada de menú o una drecera de teclat amb un `title`.
