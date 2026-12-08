<!-- source: 805c5d2b0d41 -->
# Xanelas e menús

As xanelas viven nun [`Desktop`](../../reference/navml/widgets/desktop/desktop.md#desktop), superpostas, e cada unha é
unha [`Window`](../../reference/navml/widgets/window/window.md#window) que o usuario pode arrastrar, redimensionar,
ampliar e pechar. Os menús son árbores de widgets de entrada invisibles que mostra unha
[`MenuBar`](../../reference/navml/widgets/menu/menu_bar/menu_bar.md#menubar) ou un
[`PopupMenu`](../../reference/navml/widgets/menu/popup_menu/popup_menu.md#popupmenu).

## Unha xanela en marcado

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

- **O rectángulo é estado.** Arrastrar, redimensionar e ampliar asignan `x`, `y`, `width` e `height`, así que déalles
  valores iniciais con `=`, nunca cunha vinculación.
- `first_focus` nomea o control que recibe o teclado cada vez que a xanela pasa a ser a activa.
- `zoomable`, `resizable`, `closable` e `tileable` (todos activados por defecto) desactivan partes do marco.
- `zoomed = True` ábrea ocupando todo o escritorio.

## Abrir, traer á fronte e pechar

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

| Chamada | Fai |
|---|---|
| [`Desktop.open(window)`](../../reference/navml/widgets/desktop/desktop.md#desktopopen) | engádea enriba, numérea e dálle o teclado |
| [`Desktop.activate(window)`](../../reference/navml/widgets/desktop/desktop.md#desktopactivate) | tráea á fronte e devólvelle o control que tiña o teclado |
| [`Window.move_to(x, y)`](../../reference/navml/widgets/window/window.md#windowmove_to), [`resize_to(w, h)`](../../reference/navml/widgets/window/window.md#windowresize_to), [`locate(x, y, w, h)`](../../reference/navml/widgets/window/window.md#windowlocate) | colócaa, mantida dentro do escritorio e por riba do seu tamaño mínimo |
| [`Window.toggle_zoom()`](../../reference/navml/widgets/window/window.md#windowtoggle_zoom) | ocupa o escritorio, ou volve atrás |
| [`Window.begin_move()`](../../reference/navml/widgets/window/window.md#windowbegin_move) | Ctrl+F5: as frechas moven, Shift+frechas redimensionan, Enter conserva, Esc desfai |
| [`Desktop.tile()`](../../reference/navml/widgets/desktop/desktop.md#desktoptile), [`cascade()`](../../reference/navml/widgets/desktop/desktop.md#desktopcascade), [`close_all()`](../../reference/navml/widgets/desktop/desktop.md#desktopclose_all) | *Xanela > Mosaico*, *Fervenza*, *Pechar todo* |
| [`Window.request_close()`](../../reference/navml/widgets/window/window.md#windowrequest_close) | pecha como o pediu o usuario: pregunta antes se a xanela o require |
| [`Window.close()`](../../reference/navml/widgets/window/window.md#windowclose) | pecha agora, sen preguntas |

`Desktop.open_windows` é unha tupla reactiva coas xanelas, substituída cando se abre ou se pecha unha; vincule algo a
ela para mostralas todas. *Xanela > Lista* (Alt+0) é a orde `WindowManager`, que executa o escritorio; lista cada xanela
por [`list_name()`](../../reference/navml/widgets/window/window.md#windowlist_name), que unha xanela pode sobrescribir.

As teclas propias do escritorio: Ctrl+F5 tamaño/mover, Alt+Z ampliar, F9/Shift+F9 seguinte/anterior, Ctrl+F4 pechar,
Alt+0 a lista.

## Preguntar antes de pechar

Unha xanela que ten algo que perder dío en
[`must_ask()`](../../reference/navml/widgets/window/window.md#windowmust_ask), que é síncrono, e pregunta en
[`ask_to_close()`](../../reference/navml/widgets/window/window.md#windowask_to_close), que pode mostrar unha caixa de
diálogo. A icona de pechar, Ctrl+F4, *Pechar todo* e saír do programa pasan todos por eles.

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

## A barra de menú en marcado

Os menús escríbense como unha árbore. `SubMenu` abre unha caixa, `MenuItem` pide unha orde, `MenuLine` é un
separador. A forma en liña mantén cada entrada nunha soa liña:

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

- Un elemento cuxa orde ninguén pode executar agora aparece en gris; un elemento sen `command` está sempre en gris.
- `key` só se mostra mentres ningunha táboa de teclas vincula a orde; unha tecla vinculada lese da vinculación.
- `tooltip` móstrase sobre o menú aberto; `help_topic` é o que mostra F1 mentres a entrada está resaltada.
- Un ✓ xunto a un elemento é o `checks()` da orde (unha liña `checked:` nun bloque `commands:`); `ticked: True`
  márcao en calquera caso.
- Dea un `id` a cada submenú: é como o atopa Python (`main_menu.window`).

## O menú propio dunha xanela

Un fillo `SubMenu` dunha xanela únese á barra mentres esa xanela está activa, colocado por `after`/`before` (un texto
da barra en inglés). `local_menu` fai deste mesmo menú o seu menú do clic dereito e de Shift+F10:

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

A barra mostra eses menús cando o seu
[`context`](../../reference/navml/widgets/menu/menu_bar/menu_bar.md#menubarcontext) é a xanela; Navigator vincúlao á
xanela activa do escritorio.

## Menús desde Python

`MenuBar` e `SubMenu` comparten os métodos de
[`MenuContainer`](../../reference/navml/widgets/menu/sub_menu/sub_menu.md#menucontainer). Unha áncora (`before=`,
`after=`, `remove_entry`) é unha entrada, o seu texto en inglés sen tiles ou unha orde.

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

## Menús emerxentes

Un [`PopupMenu`](../../reference/navml/widgets/menu/popup_menu/popup_menu.md#popupmenu) mostra un `SubMenu` en
calquera lugar e responde co `MenuItem` escollido, ou `None`. Como unha caixa de diálogo, iníciase con `spawn` e
agárdase alí.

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

## Menús contextuais

Un clic dereito, a tecla Menú ou Shift+F10 abren o menú contextual dun widget. Unha xanela obtén un de `local_menu`.
Calquera outro widget mestura
[`ContextMenuHost`](../../reference/navml/widgets/menu/context_menu/context_menu.md#contextmenuhost) e contén un fillo
[`ContextMenu`](../../reference/navml/widgets/menu/context_menu/context_menu.md#contextmenu), que nunca se une á barra:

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

A orde escollida execútase desde o anfitrión, non desde o que tivese o teclado. Sobrescriba
[`context_menu()`](../../reference/navml/widgets/menu/context_menu/context_menu.md#contextmenuhostcontext_menu) para
construír un menú que dependa do que hai baixo o punteiro.

## A paleta de ordes

Alt+Shift+P abre a paleta de ordes de Navigator: todos os `MenuItem` con orde, activos ou en gris, desde onde estaba o
teclado, máis todas as ordes con título que alí vincula unha táboa de teclas. Unha orde nova non precisa nada máis
para aparecer: abonda cun elemento de menú ou un atallo de teclado cun `title`.
