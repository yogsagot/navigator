<!-- source: 805c5d2b0d41 -->
# Ikkunat ja valikot

Ikkunat ovat [`Desktop`](../../reference/navml/widgets/desktop/desktop.md#desktop)-työpöydällä päällekkäin, ja kukin
niistä on [`Window`](../../reference/navml/widgets/window/window.md#window), jota käyttäjä voi vetää, jonka kokoa hän
voi muuttaa ja jonka hän voi suurentaa ja sulkea. Valikot ovat näkymättömien kohta-widgetien puita, jotka
[`MenuBar`](../../reference/navml/widgets/menu/menu_bar/menu_bar.md#menubar) tai
[`PopupMenu`](../../reference/navml/widgets/menu/popup_menu/popup_menu.md#popupmenu) näyttää.

## Ikkuna merkintäkielellä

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

- **Suorakulmio on tilaa.** Vetäminen, koon muuttaminen ja suurentaminen sijoittavat arvot `x`, `y`, `width` ja
  `height`, joten anna niille alkuarvot `=`-merkillä, ei koskaan sidontaa.
- `first_focus` nimeää ohjausobjektin, jolle näppäimistö siirtyy aina, kun ikkuna tulee aktiiviseksi.
- `zoomable`, `resizable`, `closable` ja `tileable` (kaikki oletuksena päällä) kytkevät kehyksen osia pois.
- `zoomed = True` avaa ikkunan koko työpöydän kokoisena.

## Avaaminen, nostaminen ja sulkeminen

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

| Kutsu | Mitä se tekee |
|---|---|
| [`Desktop.open(window)`](../../reference/navml/widgets/desktop/desktop.md#desktopopen) | lisää ikkunan päällimmäiseksi, numeroi sen ja antaa sille näppäimistön |
| [`Desktop.activate(window)`](../../reference/navml/widgets/desktop/desktop.md#desktopactivate) | nostaa ikkunan ja palauttaa näppäimistön ohjausobjektille, jolla se oli |
| [`Window.move_to(x, y)`](../../reference/navml/widgets/window/window.md#windowmove_to), [`resize_to(w, h)`](../../reference/navml/widgets/window/window.md#windowresize_to), [`locate(x, y, w, h)`](../../reference/navml/widgets/window/window.md#windowlocate) | sijoittaa ikkunan pitäen sen työpöydällä ja vähimmäiskokoaan suurempana |
| [`Window.toggle_zoom()`](../../reference/navml/widgets/window/window.md#windowtoggle_zoom) | täyttää työpöydän tai palaa takaisin |
| [`Window.begin_move()`](../../reference/navml/widgets/window/window.md#windowbegin_move) | Ctrl+F5: nuolet siirtävät, Shift+nuolet muuttavat kokoa, Enter hyväksyy, Esc peruu |
| [`Desktop.tile()`](../../reference/navml/widgets/desktop/desktop.md#desktoptile), [`cascade()`](../../reference/navml/widgets/desktop/desktop.md#desktopcascade), [`close_all()`](../../reference/navml/widgets/desktop/desktop.md#desktopclose_all) | Ikkuna > Vierekkäin, Limittäin, Sulje kaikki |
| [`Window.request_close()`](../../reference/navml/widgets/window/window.md#windowrequest_close) | sulkee kuten käyttäjä pyysi: kysyy ensin, jos ikkunan täytyy |
| [`Window.close()`](../../reference/navml/widgets/window/window.md#windowclose) | sulkee heti, kysymättä |

`Desktop.open_windows` on reaktiivinen ikkunoiden monikko (tuple), joka korvataan, kun jokin ikkuna avautuu tai
sulkeutuu; sido siihen, kun haluat näyttää ne kaikki. Ikkuna > Luettelo (Alt+0) on `WindowManager`-komento, jonka
työpöytä suorittaa; se luettelee jokaisen ikkunan sen
[`list_name()`](../../reference/navml/widgets/window/window.md#windowlist_name)-nimellä, jonka ikkuna voi määritellä
uudelleen.

Työpöydän omat näppäimet: Ctrl+F5 koko/siirto, Alt+Z suurenna, F9/Shift+F9 seuraava/edellinen, Ctrl+F4 sulje, Alt+0
luettelo.

## Kysyminen ennen sulkemista

Ikkuna, jolla on jotain menetettävää, kertoo sen synkronisessa metodissa
[`must_ask()`](../../reference/navml/widgets/window/window.md#windowmust_ask) ja kysyy metodissa
[`ask_to_close()`](../../reference/navml/widgets/window/window.md#windowask_to_close), joka voi näyttää valintaikkunan.
Sulkemiskuvake, Ctrl+F4, Sulje kaikki ja ohjelman lopettaminen kulkevat kaikki niiden kautta.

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

## Valikkorivi merkintäkielellä

Valikot kirjoitetaan puuna. `SubMenu` avaa laatikon, `MenuItem` pyytää komentoa, `MenuLine` on erotin. Rivinsisäinen
muoto pitää kunkin kohdan yhdellä rivillä:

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

- Kohta, jonka komentoa mikään ei juuri nyt voi suorittaa, on harmaana; kohta ilman `command`-arvoa on aina harmaana.
- `key` näytetään vain niin kauan kuin mikään näppäintaulukko ei sido komentoa; sidottu näppäin luetaan sidonnasta.
- `tooltip` näkyy avoimen valikon päällä; `help_topic` on se, minkä F1 näyttää kohdan ollessa korostettuna.
- ✓ kohdan vieressä on komennon `checks()` (`checked:`-rivi `commands:`-lohkossa); `ticked: True` merkitsee kohdan
  siitä riippumatta.
- Anna jokaiselle alivalikolle `id`: sen avulla Python löytää sen (`main_menu.window`).

## Ikkunan oma valikko

Ikkunan `SubMenu`-lapsi liittyy valikkoriviin, kun ikkuna on aktiivinen, ja sen paikan määräävät `after`/`before`
(valikkorivin englanninkielinen otsikko). `local_menu` tekee samasta valikosta ikkunan hiiren oikean painikkeen ja
Shift+F10:n valikon:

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

Valikkorivi näyttää tällaiset valikot, kun sen
[`context`](../../reference/navml/widgets/menu/menu_bar/menu_bar.md#menubarcontext) on kyseinen ikkuna; Navigator sitoo
sen työpöydän aktiiviseen ikkunaan.

## Valikot Pythonista

`MenuBar` ja `SubMenu` jakavat
[`MenuContainer`](../../reference/navml/widgets/menu/sub_menu/sub_menu.md#menucontainer)-luokan metodit. Ankkuri
(`before=`, `after=`, `remove_entry`) on kohta, sen englanninkielinen otsikko ilman tildejä tai komento.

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

## Ponnahdusvalikot

[`PopupMenu`](../../reference/navml/widgets/menu/popup_menu/popup_menu.md#popupmenu) näyttää yhden `SubMenu`-valikon
missä tahansa ja vastaa valitulla `MenuItem`-kohdalla tai arvolla `None`. Valintaikkunan tapaan se käynnistetään
`spawn`-kutsulla ja sitä odotetaan siellä.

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

## Pikavalikot

Hiiren oikea napsautus, Menu-näppäin tai Shift+F10 avaa widgetin pikavalikon. Ikkuna saa sellaisen
`local_menu`-ominaisuudesta. Mikä tahansa muu widget ottaa mukaan mixin-luokan
[`ContextMenuHost`](../../reference/navml/widgets/menu/context_menu/context_menu.md#contextmenuhost) ja sisältää
[`ContextMenu`](../../reference/navml/widgets/menu/context_menu/context_menu.md#contextmenu)-lapsen, joka ei koskaan
liity valikkoriviin:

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

Valittu komento suoritetaan isännästä, ei siitä, jolla näppäimistö oli. Määrittele
[`context_menu()`](../../reference/navml/widgets/menu/context_menu/context_menu.md#contextmenuhostcontext_menu) uudelleen,
kun haluat rakentaa valikon, joka riippuu siitä, mitä osoittimen alla on.

## Komentopaletti

Alt+Shift+P avaa Navigatorin komentopaletin: siinä ovat kaikki käytössä olevat tai harmaina näkyvät `MenuItem`-kohdat,
joilla on komento, siitä kohdasta katsottuna, jossa näppäimistö oli, sekä kaikki otsikolliset komennot, jotka jokin
näppäintaulukko sitoo siellä. Uusi komento ei tarvitse mitään lisää näkyäkseen: valikon kohta tai näppäinsidos, jolla
on `title`, riittää.
