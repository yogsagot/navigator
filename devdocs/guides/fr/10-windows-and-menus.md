<!-- source: 805c5d2b0d41 -->
# Fenêtres et menus

Les fenêtres vivent sur un [`Desktop`](../../reference/navml/widgets/desktop/desktop.md#desktop), en se chevauchant,
chacune étant une [`Window`](../../reference/navml/widgets/window/window.md#window) que l'utilisateur peut faire
glisser, redimensionner, agrandir et fermer. Les menus sont des arbres de widgets d'entrée invisibles qu'affiche une
[`MenuBar`](../../reference/navml/widgets/menu/menu_bar/menu_bar.md#menubar) ou un
[`PopupMenu`](../../reference/navml/widgets/menu/popup_menu/popup_menu.md#popupmenu).

## Une fenêtre en balisage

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

- **Le rectangle est un état.** Un glissement, un redimensionnement et un zoom affectent `x`, `y`, `width` et
  `height` ; donnez-leur donc des valeurs de départ avec `=`, jamais une liaison.
- `first_focus` nomme le contrôle qui reçoit le clavier chaque fois que la fenêtre devient active.
- `zoomable`, `resizable`, `closable` et `tileable` (tous activés par défaut) désactivent les parties du cadre.
- `zoomed = True` l'ouvre en remplissant le bureau.

## Ouvrir, amener au premier plan et fermer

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

| Appel | Effet |
|---|---|
| [`Desktop.open(window)`](../../reference/navml/widgets/desktop/desktop.md#desktopopen) | l'ajoute au-dessus, la numérote, lui donne le clavier |
| [`Desktop.activate(window)`](../../reference/navml/widgets/desktop/desktop.md#desktopactivate) | l'amène au premier plan et rend le clavier au contrôle qui l'avait |
| [`Window.move_to(x, y)`](../../reference/navml/widgets/window/window.md#windowmove_to), [`resize_to(w, h)`](../../reference/navml/widgets/window/window.md#windowresize_to), [`locate(x, y, w, h)`](../../reference/navml/widgets/window/window.md#windowlocate) | la place, en la gardant sur le bureau et au-dessus de sa taille minimale |
| [`Window.toggle_zoom()`](../../reference/navml/widgets/window/window.md#windowtoggle_zoom) | remplit le bureau, ou revient en arrière |
| [`Window.begin_move()`](../../reference/navml/widgets/window/window.md#windowbegin_move) | Ctrl+F5 : les flèches déplacent, Shift+flèches dimensionnent, Enter garde, Esc annule |
| [`Desktop.tile()`](../../reference/navml/widgets/desktop/desktop.md#desktoptile), [`cascade()`](../../reference/navml/widgets/desktop/desktop.md#desktopcascade), [`close_all()`](../../reference/navml/widgets/desktop/desktop.md#desktopclose_all) | *Fenêtre > Mosaïque*, *Cascade*, *Tout fermer* |
| [`Window.request_close()`](../../reference/navml/widgets/window/window.md#windowrequest_close) | ferme comme l'utilisateur l'a demandé : demande d'abord si la fenêtre le doit |
| [`Window.close()`](../../reference/navml/widgets/window/window.md#windowclose) | ferme tout de suite, sans questions |

`Desktop.open_windows` est un tuple réactif des fenêtres, remplacé quand l'une s'ouvre ou se ferme ; liez-vous à lui
pour les afficher toutes. *Fenêtre > Liste* (Alt+0) est la commande `WindowManager`, que le bureau exécute ; elle
liste chaque fenêtre par [`list_name()`](../../reference/navml/widgets/window/window.md#windowlist_name), qu'une
fenêtre peut redéfinir.

Les touches propres au bureau : Ctrl+F5 taille/déplacement, Alt+Z zoom, F9/Shift+F9 suivante/précédente, Ctrl+F4
fermer, Alt+0 la liste.

## Demander avant de fermer

Une fenêtre qui a quelque chose à perdre le dit dans
[`must_ask()`](../../reference/navml/widgets/window/window.md#windowmust_ask), qui est synchrone, et demande dans
[`ask_to_close()`](../../reference/navml/widgets/window/window.md#windowask_to_close), qui peut afficher une boîte de
dialogue. L'icône de fermeture, Ctrl+F4, *Tout fermer* et la sortie du programme passent tous par elles.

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

## La barre de menus en balisage

Les menus s'écrivent comme un arbre. `SubMenu` ouvre une boîte, `MenuItem` demande une commande, `MenuLine` est un
séparateur. La forme en ligne garde chaque entrée sur une seule ligne :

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

- Un élément dont personne ne peut exécuter la commande en ce moment est grisé ; un élément sans `command` est
  toujours grisé.
- `key` n'est affiché que tant qu'aucune table de touches ne lie la commande ; une touche liée est lue dans la
  liaison.
- `tooltip` s'affiche au-dessus du menu ouvert ; `help_topic` est ce que F1 affiche tant que l'entrée est en
  surbrillance.
- Un ✓ à côté d'un élément, c'est le `checks()` de la commande (une ligne `checked:` dans un bloc `commands:`) ;
  `ticked: True` le coche quoi qu'il en soit.
- Donnez un `id` à chaque sous-menu : c'est ainsi que Python le trouve (`main_menu.window`).

## Le menu propre à une fenêtre

Un `SubMenu` enfant d'une fenêtre rejoint la barre tant que cette fenêtre est active, placé par `after`/`before` (une
légende anglaise de la barre). `local_menu` fait du même menu son menu du clic droit et de Shift+F10 :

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

La barre affiche ces menus quand son
[`context`](../../reference/navml/widgets/menu/menu_bar/menu_bar.md#menubarcontext) est la fenêtre ; Navigator le lie
à la fenêtre active du bureau.

## Les menus depuis Python

`MenuBar` et `SubMenu` partagent les méthodes de
[`MenuContainer`](../../reference/navml/widgets/menu/sub_menu/sub_menu.md#menucontainer). Une ancre (`before=`,
`after=`, `remove_entry`) est une entrée, sa légende anglaise sans tildes, ou une commande.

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

## Menus surgissants

Un [`PopupMenu`](../../reference/navml/widgets/menu/popup_menu/popup_menu.md#popupmenu) affiche un `SubMenu` n'importe
où et répond le `MenuItem` choisi, ou `None`. Comme une boîte de dialogue, il est lancé avec `spawn` et attendu
là-bas.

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

## Menus contextuels

Un clic droit, la touche Menu ou Shift+F10 ouvre le menu contextuel d'un widget. Une fenêtre en reçoit un de
`local_menu`. Tout autre widget intègre le mixin
[`ContextMenuHost`](../../reference/navml/widgets/menu/context_menu/context_menu.md#contextmenuhost) et contient un
enfant [`ContextMenu`](../../reference/navml/widgets/menu/context_menu/context_menu.md#contextmenu), qui ne rejoint
jamais la barre :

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

La commande choisie s'exécute depuis l'hôte, pas depuis ce qui avait le clavier. Redéfinissez
[`context_menu()`](../../reference/navml/widgets/menu/context_menu/context_menu.md#contextmenuhostcontext_menu) pour
construire un menu qui dépend de ce qui se trouve sous le pointeur.

## La palette de commandes

Alt+Shift+P ouvre la palette de commandes de Navigator : chaque `MenuItem` activé ou grisé qui a une commande, à
partir de l'endroit où était le clavier, plus chaque commande avec titre qu'une table de touches y lie. Une nouvelle
commande n'a besoin de rien de plus pour y apparaître : un élément de menu ou un raccourci clavier avec un `title`
suffit.
