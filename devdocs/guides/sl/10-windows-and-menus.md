<!-- source: 805c5d2b0d41 -->
# Okna in meniji

Okna živijo na [`Desktop`](../../reference/navml/widgets/desktop/desktop.md#desktop), drugo čez drugo, vsako
[`Window`](../../reference/navml/widgets/window/window.md#window), ki ga uporabnik lahko vleče, mu spreminja velikost,
ga poveča in zapre. Meniji so drevesa nevidnih gradnikov za postavke, ki jih pokaže
[`MenuBar`](../../reference/navml/widgets/menu/menu_bar/menu_bar.md#menubar) ali
[`PopupMenu`](../../reference/navml/widgets/menu/popup_menu/popup_menu.md#popupmenu).

## Okno v oznakah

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

- **Pravokotnik je stanje.** Vlečenje, spreminjanje velikosti in povečava prirejajo `x`, `y`, `width` in `height`,
  zato jim dajte začetne vrednosti z `=`, nikoli z vezavo.
- `first_focus` poimenuje kontrolnik, h kateremu gre tipkovnica vsakič, ko okno postane aktivno.
- `zoomable`, `resizable`, `closable` in `tileable` (privzeto vsi vklopljeni) izklopijo dele okvirja okna.
- `zoomed = True` ga odpre čez celo namizje.

## Odpiranje, dvig in zapiranje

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

| Klic | Kaj naredi |
|---|---|
| [`Desktop.open(window)`](../../reference/navml/widgets/desktop/desktop.md#desktopopen) | doda okno na vrh, ga oštevilči, mu da tipkovnico |
| [`Desktop.activate(window)`](../../reference/navml/widgets/desktop/desktop.md#desktopactivate) | ga dvigne in mu vrne kontrolnik, ki je imel tipkovnico |
| [`Window.move_to(x, y)`](../../reference/navml/widgets/window/window.md#windowmove_to), [`resize_to(w, h)`](../../reference/navml/widgets/window/window.md#windowresize_to), [`locate(x, y, w, h)`](../../reference/navml/widgets/window/window.md#windowlocate) | ga postavi, pri čemer ostane na namizju in nad najmanjšo velikostjo |
| [`Window.toggle_zoom()`](../../reference/navml/widgets/window/window.md#windowtoggle_zoom) | zapolni namizje ali se vrne nazaj |
| [`Window.begin_move()`](../../reference/navml/widgets/window/window.md#windowbegin_move) | Ctrl+F5: puščice premikajo, Shift+puščice spreminjajo velikost, Enter obdrži, Esc razveljavi |
| [`Desktop.tile()`](../../reference/navml/widgets/desktop/desktop.md#desktoptile), [`cascade()`](../../reference/navml/widgets/desktop/desktop.md#desktopcascade), [`close_all()`](../../reference/navml/widgets/desktop/desktop.md#desktopclose_all) | *Okno > Tlakuj*, *Kaskadno*, *Zapri vse* |
| [`Window.request_close()`](../../reference/navml/widgets/window/window.md#windowrequest_close) | zapre, kot je zahteval uporabnik: najprej vpraša, če okno mora |
| [`Window.close()`](../../reference/navml/widgets/window/window.md#windowclose) | zapre takoj, brez vprašanj |

`Desktop.open_windows` je reaktivna terka oken, ki se zamenja, ko se kakšno odpre ali zapre; vežite se nanjo, da jih
pokažete vse. *Okno > Seznam* (Alt+0) je ukaz `WindowManager`, ki ga izvede namizje; vsako okno našteje po
[`list_name()`](../../reference/navml/widgets/window/window.md#windowlist_name), ki jo okno lahko preglasi.

Lastne tipke namizja: Ctrl+F5 velikost/premik, Alt+Z povečava, F9/Shift+F9 naslednje/prejšnje, Ctrl+F4 zapre,
Alt+0 seznam.

## Vprašanje pred zapiranjem

Okno, ki ima kaj izgubiti, to pove v [`must_ask()`](../../reference/navml/widgets/window/window.md#windowmust_ask),
ki je sinhrona, in vpraša v
[`ask_to_close()`](../../reference/navml/widgets/window/window.md#windowask_to_close), ki lahko pokaže pogovorno okno.
Ikona za zapiranje, Ctrl+F4, *Zapri vse* in izhod iz programa gredo vsi skozi njiju.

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

## Menijska vrstica v oznakah

Meniji se pišejo kot drevo. `SubMenu` odpre okvir menija, `MenuItem` zahteva ukaz, `MenuLine` je ločilna črta.
Vrstična oblika obdrži vsako postavko v eni vrstici:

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

- Postavka, katere ukaza trenutno nič ne more izvesti, je zatemnjena; postavka brez `command` je vedno zatemnjena.
- `key` se pokaže le, dokler ukaza ne veže nobena tabela tipk; vezana tipka se prebere iz vezave.
- `tooltip` se pokaže nad odprtim menijem; `help_topic` je tisto, kar F1 pokaže, dokler je postavka označena.
- ✓ ob postavki je `checks()` ukaza (vrstica `checked:` v bloku `commands:`); `ticked: True` jo odkljuka ne glede na
  to.
- Vsakemu podmeniju dajte `id`: po njem ga najde Python (`main_menu.window`).

## Lasten meni okna

`SubMenu`, ki je otrok okna, se pridruži menijski vrstici, dokler je to okno aktivno, postavljen po `after`/`before`
(angleški napis v vrstici). `local_menu` naredi isti meni za meni desnega klika in tipk Shift+F10:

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

Vrstica pokaže take menije, ko je njen [`context`](../../reference/navml/widgets/menu/menu_bar/menu_bar.md#menubarcontext)
to okno; Navigator ga veže na aktivno okno namizja.

## Meniji iz Pythona

`MenuBar` in `SubMenu` si delita metode razreda
[`MenuContainer`](../../reference/navml/widgets/menu/sub_menu/sub_menu.md#menucontainer). Sidro (`before=`, `after=`,
`remove_entry`) je postavka, njen angleški napis brez tild ali ukaz.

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

## Pojavni meniji

[`PopupMenu`](../../reference/navml/widgets/menu/popup_menu/popup_menu.md#popupmenu) pokaže en `SubMenu` kjer koli in
odgovori z izbranim `MenuItem` ali `None`. Tako kot pogovorno okno se zažene s `spawn` in se tam čaka z `await`.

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

## Priročni meniji

Desni klik, tipka Menu ali Shift+F10 odpre priročni meni gradnika. Okno ga dobi iz `local_menu`. Vsak drug gradnik
vmeša [`ContextMenuHost`](../../reference/navml/widgets/menu/context_menu/context_menu.md#contextmenuhost) in ima
otroka [`ContextMenu`](../../reference/navml/widgets/menu/context_menu/context_menu.md#contextmenu), ki se nikoli ne
pridruži menijski vrstici:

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

Izbrani ukaz se izvede iz gostitelja, ne iz tistega, kar je imelo tipkovnico. Preglasite
[`context_menu()`](../../reference/navml/widgets/menu/context_menu/context_menu.md#contextmenuhostcontext_menu), da
sestavite meni, ki je odvisen od tega, kar je pod kazalcem miške.

## Paleta ukazov

Alt+Shift+P odpre Navigatorjevo paleto ukazov (*Paleta ukazov*): vsak omogočen ali zatemnjen `MenuItem` z ukazom, gledano od tam, kjer
je bila tipkovnica, in še vsak ukaz z naslovom, ki ga tam veže tabela tipk. Nov ukaz za prikaz ne potrebuje ničesar
dodatnega: dovolj je menijska postavka ali bližnjica tipkovnice s `title`.
