<!-- source: 805c5d2b0d41 -->
# Logi un izvēlnes

Logi atrodas uz [`Desktop`](../../reference/navml/widgets/desktop/desktop.md#desktop), pārklājoties, un katrs ir
[`Window`](../../reference/navml/widgets/window/window.md#window), ko lietotājs var vilkt, mainīt tā izmēru,
palielināt un aizvērt. Izvēlnes ir neredzamu elementu logrīku koki, ko rāda
[`MenuBar`](../../reference/navml/widgets/menu/menu_bar/menu_bar.md#menubar) vai
[`PopupMenu`](../../reference/navml/widgets/menu/popup_menu/popup_menu.md#popupmenu).

## Logs iezīmēšanā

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

- **Taisnstūris ir stāvoklis.** Vilkšana, izmēra maiņa un palielināšana piešķir `x`, `y`, `width` un `height`, tāpēc
  dodiet tiem sākuma vērtības ar `=`, nekad ne piesaisti.
- `first_focus` nosauc vadīklu, uz kuru pāriet tastatūra ikreiz, kad logs kļūst aktīvs.
- `zoomable`, `resizable`, `closable` un `tileable` (pēc noklusējuma visi ieslēgti) izslēdz attiecīgās rāmja daļas.
- `zoomed = True` atver logu, aizpildot visu darbvirsmu.

## Atvēršana, izcelšana priekšplānā un aizvēršana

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

| Izsaukums | Ko dara |
|---|---|
| [`Desktop.open(window)`](../../reference/navml/widgets/desktop/desktop.md#desktopopen) | pievieno augšpusē, piešķir numuru, nodod tastatūru |
| [`Desktop.activate(window)`](../../reference/navml/widgets/desktop/desktop.md#desktopactivate) | izceļ to priekšplānā un atdod tastatūru vadīklai, kurai tā bija |
| [`Window.move_to(x, y)`](../../reference/navml/widgets/window/window.md#windowmove_to), [`resize_to(w, h)`](../../reference/navml/widgets/window/window.md#windowresize_to), [`locate(x, y, w, h)`](../../reference/navml/widgets/window/window.md#windowlocate) | novieto to, paturot uz darbvirsmas un ne mazāku par minimālo izmēru |
| [`Window.toggle_zoom()`](../../reference/navml/widgets/window/window.md#windowtoggle_zoom) | aizpilda darbvirsmu vai atgriežas atpakaļ |
| [`Window.begin_move()`](../../reference/navml/widgets/window/window.md#windowbegin_move) | Ctrl+F5: bultiņas pārvieto, Shift+bultiņas maina izmēru, Enter patur, Esc atliek atpakaļ |
| [`Desktop.tile()`](../../reference/navml/widgets/desktop/desktop.md#desktoptile), [`cascade()`](../../reference/navml/widgets/desktop/desktop.md#desktopcascade), [`close_all()`](../../reference/navml/widgets/desktop/desktop.md#desktopclose_all) | Logs > Blakus, Kaskāde, Aizvērt visus |
| [`Window.request_close()`](../../reference/navml/widgets/window/window.md#windowrequest_close) | aizver tā, kā to lūdza lietotājs: vispirms jautā, ja logam tas jādara |
| [`Window.close()`](../../reference/navml/widgets/window/window.md#windowclose) | aizver uzreiz, bez jautājumiem |

`Desktop.open_windows` ir reaktīvs logu kortežs, kas tiek aizstāts, kad kāds logs atveras vai aizveras; piesaistiet
tam, lai parādītu tos visus. Logs > Saraksts (Alt+0) ir komanda `WindowManager`, ko izpilda darbvirsma; tā uzskaita
katru logu pēc [`list_name()`](../../reference/navml/widgets/window/window.md#windowlist_name), ko logs var pārdefinēt.

Darbvirsmas pašas taustiņi: Ctrl+F5 izmērs/vieta, Alt+Z palielināšana, F9/Shift+F9 nākamais/iepriekšējais, Ctrl+F4
aizvēršana, Alt+0 saraksts.

## Jautāšana pirms aizvēršanas

Logs, kuram ir ko zaudēt, to pasaka [`must_ask()`](../../reference/navml/widgets/window/window.md#windowmust_ask),
kas ir sinhrona, un jautā
[`ask_to_close()`](../../reference/navml/widgets/window/window.md#windowask_to_close), kas var parādīt dialogu.
Aizvēršanas ikona, Ctrl+F4, Aizvērt visus un iziešana no programmas — visi iet caur tām.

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

## Izvēlņu josla iezīmēšanā

Izvēlnes raksta kā koku. `SubMenu` atver lodziņu, `MenuItem` pieprasa komandu, `MenuLine` ir atdalītājs. Rindas
forma tur katru elementu vienā rindā:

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

- Elements, kura komandu pašlaik nekas nevar izpildīt, ir pelēks; elements bez `command` vienmēr ir pelēks.
- `key` tiek rādīts tikai tad, kad neviena taustiņu tabula komandu nepiesaista; piesaistītais taustiņš tiek nolasīts
  no piesaistes.
- `tooltip` tiek rādīts virs atvērtās izvēlnes; `help_topic` ir tas, ko rāda F1, kamēr elements ir izgaismots.
- ✓ blakus elementam ir komandas `checks()` (rinda `checked:` blokā `commands:`); `ticked: True` to atzīmē jebkurā
  gadījumā.
- Piešķiriet katrai apakšizvēlnei `id`: pēc tā Python to atrod (`main_menu.window`).

## Loga paša izvēlne

Loga bērns `SubMenu` pievienojas joslai, kamēr šis logs ir aktīvs, un to novieto `after`/`before` (joslas paraksts
angliski). `local_menu` padara to pašu izvēlni par loga labā klikšķa un Shift+F10 izvēlni:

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

Josla rāda šādas izvēlnes, kad tās [`context`](../../reference/navml/widgets/menu/menu_bar/menu_bar.md#menubarcontext)
ir šis logs; Navigator to piesaista darbvirsmas aktīvajam logam.

## Izvēlnes no Python

`MenuBar` un `SubMenu` kopīgi lieto
[`MenuContainer`](../../reference/navml/widgets/menu/sub_menu/sub_menu.md#menucontainer) metodes. Enkurs (`before=`,
`after=`, `remove_entry`) ir elements, tā angliskais paraksts bez tildēm vai komanda.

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

## Uznirstošās izvēlnes

[`PopupMenu`](../../reference/navml/widgets/menu/popup_menu/popup_menu.md#popupmenu) parāda vienu `SubMenu` jebkurā
vietā un atbild ar izvēlēto `MenuItem` vai `None`. Tāpat kā dialogu, to palaiž ar `spawn` un gaida tur.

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

## Konteksta izvēlnes

Labais klikšķis, taustiņš Menu vai Shift+F10 atver logrīka konteksta izvēlni. Logs to iegūst no `local_menu`. Jebkurš
cits logrīks iejauc [`ContextMenuHost`](../../reference/navml/widgets/menu/context_menu/context_menu.md#contextmenuhost)
un satur bērnu [`ContextMenu`](../../reference/navml/widgets/menu/context_menu/context_menu.md#contextmenu), kas nekad
nepievienojas joslai:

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

Izvēlētā komanda tiek izpildīta no saimnieka, nevis no tā, kam bija tastatūra. Pārdefinējiet
[`context_menu()`](../../reference/navml/widgets/menu/context_menu/context_menu.md#contextmenuhostcontext_menu), lai
uzbūvētu izvēlni, kas atkarīga no tā, kas atrodas zem rādītāja.

## Komandu palete

Alt+Shift+P atver Navigator komandu paleti: katru iespējoto vai pelēko `MenuItem` ar komandu no vietas, kur bija
tastatūra, un katru komandu ar nosaukumu, ko tur piesaista kāda taustiņu tabula. Jaunai komandai nekas papildus nav
vajadzīgs, lai tā tur parādītos: pietiek ar izvēlnes elementu vai taustiņu piesaisti ar `title`.
