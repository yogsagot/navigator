<!-- source: 805c5d2b0d41 -->
# Finestre e menu

Le finestre vivono su un [`Desktop`](../../reference/navml/widgets/desktop/desktop.md#desktop), sovrapposte, e ognuna
è una [`Window`](../../reference/navml/widgets/window/window.md#window) che l'utente può trascinare, ridimensionare,
ingrandire e chiudere. I menu sono alberi di widget invisibili, uno per voce, che un
[`MenuBar`](../../reference/navml/widgets/menu/menu_bar/menu_bar.md#menubar) o un
[`PopupMenu`](../../reference/navml/widgets/menu/popup_menu/popup_menu.md#popupmenu) mostra.

## Una finestra in markup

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

- **Il rettangolo è stato.** Un trascinamento, un ridimensionamento e uno zoom assegnano `x`, `y`, `width` e
  `height`, quindi dai loro valori iniziali con `=`, mai con un binding.
- `first_focus` indica il controllo a cui va la tastiera ogni volta che la finestra diventa attiva.
- `zoomable`, `resizable`, `closable` e `tileable` (tutti attivi per impostazione predefinita) disattivano le parti
  della cornice.
- `zoomed = True` la apre a riempire il desktop.

## Aprire, portare in primo piano e chiudere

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

| Chiamata | Che cosa fa |
|---|---|
| [`Desktop.open(window)`](../../reference/navml/widgets/desktop/desktop.md#desktopopen) | la aggiunge in cima, le dà un numero, le dà la tastiera |
| [`Desktop.activate(window)`](../../reference/navml/widgets/desktop/desktop.md#desktopactivate) | la porta in primo piano e restituisce la tastiera al controllo che l'aveva |
| [`Window.move_to(x, y)`](../../reference/navml/widgets/window/window.md#windowmove_to), [`resize_to(w, h)`](../../reference/navml/widgets/window/window.md#windowresize_to), [`locate(x, y, w, h)`](../../reference/navml/widgets/window/window.md#windowlocate) | la posiziona, tenendola sul desktop e sopra la sua dimensione minima |
| [`Window.toggle_zoom()`](../../reference/navml/widgets/window/window.md#windowtoggle_zoom) | riempie il desktop, o torna indietro |
| [`Window.begin_move()`](../../reference/navml/widgets/window/window.md#windowbegin_move) | Ctrl+F5: le frecce spostano, Shift+frecce ridimensionano, Enter conferma, Esc annulla |
| [`Desktop.tile()`](../../reference/navml/widgets/desktop/desktop.md#desktoptile), [`cascade()`](../../reference/navml/widgets/desktop/desktop.md#desktopcascade), [`close_all()`](../../reference/navml/widgets/desktop/desktop.md#desktopclose_all) | Finestra > Affianca, Cascata, Chiudi tutte |
| [`Window.request_close()`](../../reference/navml/widgets/window/window.md#windowrequest_close) | chiude come ha chiesto l'utente: prima chiede, se la finestra lo richiede |
| [`Window.close()`](../../reference/navml/widgets/window/window.md#windowclose) | chiude subito, senza domande |

`Desktop.open_windows` è una tupla reattiva delle finestre, sostituita quando una si apre o si chiude; collegati a
essa con un binding per mostrarle tutte. Finestra > Elenco (Alt+0) è il comando `WindowManager`, che esegue il
desktop; elenca ogni finestra con
[`list_name()`](../../reference/navml/widgets/window/window.md#windowlist_name), che una finestra può ridefinire.

I tasti propri del desktop: Ctrl+F5 dimensione/spostamento, Alt+Z zoom, F9/Shift+F9 successiva/precedente, Ctrl+F4
chiusura, Alt+0 l'elenco.

## Chiedere prima di chiudere

Una finestra che ha qualcosa da perdere lo dice in
[`must_ask()`](../../reference/navml/widgets/window/window.md#windowmust_ask), che è sincrono, e chiede in
[`ask_to_close()`](../../reference/navml/widgets/window/window.md#windowask_to_close), che può mostrare una finestra di
dialogo. L'icona di chiusura, Ctrl+F4, Chiudi tutte e l'uscita dal programma passano tutti da questi due metodi.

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

## La barra dei menu in markup

I menu si scrivono come un albero. `SubMenu` apre un riquadro, `MenuItem` richiede un comando, `MenuLine` è un
separatore. La forma in linea tiene ogni voce su una riga:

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

- Una voce il cui comando non può essere eseguito da nessuno in quel momento è in grigio; una voce senza `command` è
  sempre in grigio.
- `key` viene mostrato solo finché nessuna tabella dei tasti assegna il comando; un tasto assegnato viene letto
  dall'assegnazione.
- `tooltip` compare sopra il menu aperto; `help_topic` è ciò che F1 mostra mentre la voce è evidenziata.
- Un ✓ accanto a una voce è il `checks()` del comando (una riga `checked:` in un blocco `commands:`); `ticked: True`
  la spunta comunque.
- Dai a ogni sottomenu un `id`: è così che Python lo trova (`main_menu.window`).

## Il menu proprio di una finestra

Un `SubMenu` figlio di una finestra entra nella barra mentre quella finestra è attiva, posizionato da `after`/`before`
(un'etichetta inglese della barra). `local_menu` rende lo stesso menu il suo menu del clic destro e di Shift+F10:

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

La barra mostra tali menu quando il suo
[`context`](../../reference/navml/widgets/menu/menu_bar/menu_bar.md#menubarcontext) è la finestra; Navigator lo
collega con un binding alla finestra attiva del desktop.

## Menu da Python

`MenuBar` e `SubMenu` condividono i metodi di
[`MenuContainer`](../../reference/navml/widgets/menu/sub_menu/sub_menu.md#menucontainer). Un riferimento di posizione
(`before=`, `after=`, `remove_entry`) è una voce, la sua etichetta inglese senza tilde, oppure un comando.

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

## Menu a comparsa

Un [`PopupMenu`](../../reference/navml/widgets/menu/popup_menu/popup_menu.md#popupmenu) mostra un `SubMenu` in un punto
qualsiasi e risponde con il `MenuItem` scelto, o con `None`. Come una finestra di dialogo, si avvia con `spawn` e lo si
attende lì.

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

## Menu contestuali

Un clic destro, il tasto Menu o Shift+F10 aprono il menu contestuale di un widget. Una finestra lo riceve da
`local_menu`. Qualsiasi altro widget include come mixin
[`ContextMenuHost`](../../reference/navml/widgets/menu/context_menu/context_menu.md#contextmenuhost) e contiene un figlio
[`ContextMenu`](../../reference/navml/widgets/menu/context_menu/context_menu.md#contextmenu), che non entra mai nella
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

Il comando scelto viene eseguito dall'host, non da ciò che aveva la tastiera. Ridefinisci
[`context_menu()`](../../reference/navml/widgets/menu/context_menu/context_menu.md#contextmenuhostcontext_menu) per
costruire un menu che dipende da ciò che si trova sotto il puntatore.

## La tavolozza dei comandi

Alt+Shift+P apre la tavolozza dei comandi di Navigator: ogni `MenuItem` con un comando, attivo o in grigio, a partire
da dove si trovava la tastiera, più ogni comando con un titolo che una tabella dei tasti assegna lì. Un nuovo comando
non ha bisogno di nient'altro per comparire: basta una voce di menu o un'assegnazione di tasto con un `title`.
