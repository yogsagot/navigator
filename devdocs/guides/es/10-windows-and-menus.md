<!-- source: 805c5d2b0d41 -->
# Ventanas y menús

Las ventanas viven en un [`Desktop`](../../reference/navml/widgets/desktop/desktop.md#desktop), superpuestas, y cada una
es una [`Window`](../../reference/navml/widgets/window/window.md#window) que el usuario puede arrastrar, redimensionar,
ampliar y cerrar. Los menús son árboles de widgets de entrada invisibles que muestra una
[`MenuBar`](../../reference/navml/widgets/menu/menu_bar/menu_bar.md#menubar) o un
[`PopupMenu`](../../reference/navml/widgets/menu/popup_menu/popup_menu.md#popupmenu).

## Una ventana en marcado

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

- **El rectángulo es estado.** Arrastrar, redimensionar y ampliar asignan `x`, `y`, `width` y `height`, así que deles
  valores iniciales con `=`, nunca un enlace.
- `first_focus` nombra el control al que va el teclado cada vez que la ventana pasa a estar activa.
- `zoomable`, `resizable`, `closable` y `tileable` (todos activados por defecto) desactivan partes del marco.
- `zoomed = True` la abre ocupando todo el escritorio.

## Abrir, traer al frente y cerrar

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

| Llamada | Qué hace |
|---|---|
| [`Desktop.open(window)`](../../reference/navml/widgets/desktop/desktop.md#desktopopen) | la añade encima, le da un número y le da el teclado |
| [`Desktop.activate(window)`](../../reference/navml/widgets/desktop/desktop.md#desktopactivate) | la trae al frente y devuelve el teclado al control que lo tenía |
| [`Window.move_to(x, y)`](../../reference/navml/widgets/window/window.md#windowmove_to), [`resize_to(w, h)`](../../reference/navml/widgets/window/window.md#windowresize_to), [`locate(x, y, w, h)`](../../reference/navml/widgets/window/window.md#windowlocate) | la coloca, dentro del escritorio y por encima de su tamaño mínimo |
| [`Window.toggle_zoom()`](../../reference/navml/widgets/window/window.md#windowtoggle_zoom) | ocupa todo el escritorio, o vuelve atrás |
| [`Window.begin_move()`](../../reference/navml/widgets/window/window.md#windowbegin_move) | Ctrl+F5: las flechas mueven, Shift+flechas cambian el tamaño, Enter conserva, Esc deshace |
| [`Desktop.tile()`](../../reference/navml/widgets/desktop/desktop.md#desktoptile), [`cascade()`](../../reference/navml/widgets/desktop/desktop.md#desktopcascade), [`close_all()`](../../reference/navml/widgets/desktop/desktop.md#desktopclose_all) | Ventana > Mosaico, Cascada, Cerrar todo |
| [`Window.request_close()`](../../reference/navml/widgets/window/window.md#windowrequest_close) | cierra como lo pidió el usuario: pregunta antes si la ventana lo exige |
| [`Window.close()`](../../reference/navml/widgets/window/window.md#windowclose) | cierra ya, sin preguntas |

`Desktop.open_windows` es una tupla reactiva de las ventanas, que se reemplaza cuando una se abre o se cierra; enlácese
a ella para mostrarlas todas. Ventana > Lista (Alt+0) es el comando `WindowManager`, que ejecuta el escritorio; lista
cada ventana por su [`list_name()`](../../reference/navml/widgets/window/window.md#windowlist_name), que una ventana
puede redefinir.

Las teclas propias del escritorio: Ctrl+F5 tamaño/mover, Alt+Z ampliar, F9/Shift+F9 siguiente/anterior, Ctrl+F4
cerrar, Alt+0 la lista.

## Preguntar antes de cerrar

Una ventana que tiene algo que perder lo dice en
[`must_ask()`](../../reference/navml/widgets/window/window.md#windowmust_ask), que es síncrono, y pregunta en
[`ask_to_close()`](../../reference/navml/widgets/window/window.md#windowask_to_close), que puede mostrar un cuadro de
diálogo. El icono de cierre, Ctrl+F4, Cerrar todo y salir de la aplicación pasan todos por ellos.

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

## La barra de menús en marcado

Los menús se escriben como un árbol. `SubMenu` abre un cuadro, `MenuItem` pide un comando, `MenuLine` es un separador.
La forma en línea deja cada entrada en una sola línea:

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

- Un elemento cuyo comando nadie puede ejecutar en ese momento aparece atenuado; un elemento sin `command` está siempre
  atenuado.
- `key` solo se muestra mientras ninguna tabla de teclas asigna el comando; una tecla asignada se lee de la asignación.
- `tooltip` se muestra sobre el menú abierto; `help_topic` es lo que muestra F1 mientras la entrada está resaltada.
- Una ✓ junto a un elemento es el `checks()` del comando (una línea `checked:` en un bloque `commands:`);
  `ticked: True` la marca en cualquier caso.
- Dé a cada submenú un `id`: así es como Python lo encuentra (`main_menu.window`).

## El menú propio de una ventana

Un hijo `SubMenu` de una ventana se une a la barra mientras esa ventana está activa, colocado según `after`/`before` (un
rótulo de la barra en inglés). `local_menu` hace de ese mismo menú su menú de clic derecho y de Shift+F10:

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

La barra muestra esos menús cuando su
[`context`](../../reference/navml/widgets/menu/menu_bar/menu_bar.md#menubarcontext) es la ventana; Navigator lo enlaza
a la ventana activa del escritorio.

## Menús desde Python

`MenuBar` y `SubMenu` comparten los métodos de
[`MenuContainer`](../../reference/navml/widgets/menu/sub_menu/sub_menu.md#menucontainer). Un ancla (`before=`, `after=`,
`remove_entry`) es una entrada, su rótulo en inglés sin los `~`, o un comando.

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

## Menús emergentes

Un [`PopupMenu`](../../reference/navml/widgets/menu/popup_menu/popup_menu.md#popupmenu) muestra un `SubMenu` en
cualquier lugar y responde con el `MenuItem` elegido, o `None`. Como un cuadro de diálogo, se inicia con `spawn` y se
espera allí.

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

## Menús contextuales

Un clic derecho, la tecla Menú o Shift+F10 abren el menú contextual de un widget. Una ventana lo obtiene de
`local_menu`. Cualquier otro widget incorpora el mixin
[`ContextMenuHost`](../../reference/navml/widgets/menu/context_menu/context_menu.md#contextmenuhost) y contiene un hijo
[`ContextMenu`](../../reference/navml/widgets/menu/context_menu/context_menu.md#contextmenu), que nunca se une a la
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

El comando elegido se ejecuta desde el anfitrión, no desde lo que tuviera el teclado. Redefina
[`context_menu()`](../../reference/navml/widgets/menu/context_menu/context_menu.md#contextmenuhostcontext_menu) para
construir un menú que dependa de lo que hay bajo el puntero.

## La paleta de comandos

Alt+Shift+P abre la paleta de comandos de Navigator: cada `MenuItem` con comando, activo o atenuado, desde donde
estaba el teclado, más cada comando con título que una tabla de teclas asigna allí. Un comando nuevo no necesita nada
más para aparecer: basta un elemento de menú o una asignación de teclas con `title`.
