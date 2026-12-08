<!-- source: 805c5d2b0d41 -->
# Langai ir meniu

Langai gyvena [`Desktop`](../../reference/navml/widgets/desktop/desktop.md#desktop) darbalaukyje, persidengdami; kiekvienas
jų yra [`Window`](../../reference/navml/widgets/window/window.md#window), kurį naudotojas gali tempti, keisti jo dydį,
išdidinti ir užverti. Meniu yra nematomų punktų valdiklių medžiai, kuriuos rodo
[`MenuBar`](../../reference/navml/widgets/menu/menu_bar/menu_bar.md#menubar) arba
[`PopupMenu`](../../reference/navml/widgets/menu/popup_menu/popup_menu.md#popupmenu).

## Langas žymėjime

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

- **Stačiakampis yra būsena.** Tempimas, dydžio keitimas ir išdidinimas priskiria `x`, `y`, `width` ir `height`,
  todėl pradines reikšmes jiems duokite su `=`, niekada ne susiejimu.
- `first_focus` nurodo valdymo elementą, į kurį pereina klaviatūra kaskart, kai langas tampa aktyvus.
- `zoomable`, `resizable`, `closable` ir `tileable` (visi pagal nutylėjimą įjungti) išjungia atitinkamas rėmo dalis.
- `zoomed = True` atveria langą per visą darbalaukį.

## Atvėrimas, iškėlimas ir užvėrimas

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

| Iškvietimas | Ką daro |
|---|---|
| [`Desktop.open(window)`](../../reference/navml/widgets/desktop/desktop.md#desktopopen) | prideda viršuje, sunumeruoja ir atiduoda jam klaviatūrą |
| [`Desktop.activate(window)`](../../reference/navml/widgets/desktop/desktop.md#desktopactivate) | iškelia jį ir grąžina klaviatūrą tam valdymo elementui, kuris ją turėjo |
| [`Window.move_to(x, y)`](../../reference/navml/widgets/window/window.md#windowmove_to), [`resize_to(w, h)`](../../reference/navml/widgets/window/window.md#windowresize_to), [`locate(x, y, w, h)`](../../reference/navml/widgets/window/window.md#windowlocate) | padeda jį į vietą, neišleisdamas už darbalaukio ir ne mažesnį už minimalų dydį |
| [`Window.toggle_zoom()`](../../reference/navml/widgets/window/window.md#windowtoggle_zoom) | užpildo darbalaukį arba grįžta atgal |
| [`Window.begin_move()`](../../reference/navml/widgets/window/window.md#windowbegin_move) | Ctrl+F5: rodyklės perkelia, Shift+rodyklės keičia dydį, Enter palieka, Esc atšaukia |
| [`Desktop.tile()`](../../reference/navml/widgets/desktop/desktop.md#desktoptile), [`cascade()`](../../reference/navml/widgets/desktop/desktop.md#desktopcascade), [`close_all()`](../../reference/navml/widgets/desktop/desktop.md#desktopclose_all) | *Langas > Išklotinė*, *Kaskada*, *Užverti visus* |
| [`Window.request_close()`](../../reference/navml/widgets/window/window.md#windowrequest_close) | užveria taip, kaip paprašė naudotojas: pirma paklausia, jei langas to reikalauja |
| [`Window.close()`](../../reference/navml/widgets/window/window.md#windowclose) | užveria iškart, be klausimų |

`Desktop.open_windows` yra reaktyvusis langų kortežas, pakeičiamas, kai langas atveriamas ar užveriamas; susiekite su
juo, kad parodytumėte juos visus. *Langas > Sąrašas* (Alt+0) yra komanda `WindowManager`, kurią vykdo darbalaukis; ji
išvardija kiekvieną langą pagal
[`list_name()`](../../reference/navml/widgets/window/window.md#windowlist_name), kurį langas gali perrašyti.

Paties darbalaukio klavišai: Ctrl+F5 dydis/perkėlimas, Alt+Z išdidinimas, F9/Shift+F9 kitas/ankstesnis, Ctrl+F4
užvėrimas, Alt+0 sąrašas.

## Klausimas prieš užveriant

Langas, kuris turi ką prarasti, tai praneša sinchroniniame metode
[`must_ask()`](../../reference/navml/widgets/window/window.md#windowmust_ask), o klausia metode
[`ask_to_close()`](../../reference/navml/widgets/window/window.md#windowask_to_close), kuris gali parodyti dialogo
langą. Per juos eina uždarymo ženklelis, Ctrl+F4, *Užverti visus* ir išėjimas iš programos.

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

## Meniu juosta žymėjime

Meniu rašomi kaip medis. `SubMenu` atveria langelį, `MenuItem` paprašo komandos, `MenuLine` yra skirtukas. Įterptinė
forma kiekvieną punktą laiko vienoje eilutėje:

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

- Punktas, kurio komandos šiuo metu niekas negali įvykdyti, yra pilkas; punktas be `command` visada pilkas.
- `key` rodomas tik tol, kol jokia klavišų lentelė komandos nepriskiria; priskirtas klavišas paimamas iš priskyrimo.
- `tooltip` rodomas virš atverto meniu; `help_topic` yra tai, ką F1 rodo, kol punktas paryškintas.
- ✓ šalia punkto yra komandos `checks()` (eilutė `checked:` bloke `commands:`); `ticked: True` jį pažymi bet kuriuo
  atveju.
- Kiekvienam submeniu duokite `id`: pagal jį Python jį randa (`main_menu.window`).

## Paties lango meniu

`SubMenu`, esantis lango vaikas, prisijungia prie juostos, kol tas langas aktyvus, ir atsiduria vietoje, kurią nurodo
`after`/`before` (angliška juostos antraštė). `local_menu` tą patį meniu paverčia lango dešiniojo spustelėjimo ir
Shift+F10 meniu:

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

Juosta tokius meniu rodo, kai jos [`context`](../../reference/navml/widgets/menu/menu_bar/menu_bar.md#menubarcontext)
yra tas langas; Navigator jį susieja su aktyviu darbalaukio langu.

## Meniu iš Python

`MenuBar` ir `SubMenu` dalijasi [`MenuContainer`](../../reference/navml/widgets/menu/sub_menu/sub_menu.md#menucontainer)
metodais. Inkaras (`before=`, `after=`, `remove_entry`) yra punktas, jo angliška antraštė be tildžių arba komanda.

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

## Iškylantieji meniu

[`PopupMenu`](../../reference/navml/widgets/menu/popup_menu/popup_menu.md#popupmenu) parodo vieną `SubMenu` bet kur ir
atsako pasirinktu `MenuItem` arba `None`. Kaip ir dialogo langas, jis paleidžiamas su `spawn` ir ten laukiamas.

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

## Kontekstiniai meniu

Dešinysis spustelėjimas, klavišas Menu arba Shift+F10 atveria valdiklio kontekstinį meniu. Langas jį gauna iš
`local_menu`. Bet kuris kitas valdiklis įmaišo
[`ContextMenuHost`](../../reference/navml/widgets/menu/context_menu/context_menu.md#contextmenuhost) ir turi vaiką
[`ContextMenu`](../../reference/navml/widgets/menu/context_menu/context_menu.md#contextmenu), kuris niekada
neprisijungia prie juostos:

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

Pasirinkta komanda vykdoma iš šeimininko, o ne iš to, kas turėjo klaviatūrą. Perrašykite
[`context_menu()`](../../reference/navml/widgets/menu/context_menu/context_menu.md#contextmenuhostcontext_menu), kad
sukurtumėte meniu, priklausantį nuo to, kas yra po pelės žymekliu.

## Komandų paletė

Alt+Shift+P atveria Navigator komandų paletę: kiekvieną įjungtą arba pilką `MenuItem` su komanda, ten, kur buvo
klaviatūra, ir dar kiekvieną pavadintą komandą, kurią ten priskiria klavišų lentelė. Naujai komandai nieko daugiau
nereikia, kad joje atsirastų: užtenka meniu punkto arba klavišų priskyrimo su `title`.
