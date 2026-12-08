<!-- source: 805c5d2b0d41 -->
# Madirisha na menyu

Madirisha huishi kwenye [`Desktop`](../../reference/navml/widgets/desktop/desktop.md#desktop), yakipishana, kila moja likiwa [`Window`](../../reference/navml/widgets/window/window.md#window) ambalo mtumiaji anaweza kuliburuta, kubadilisha ukubwa wake, kulikuza na kulifunga. Menyu ni miti ya wijeti zisizoonekana za vipengee, ambazo [`MenuBar`](../../reference/navml/widgets/menu/menu_bar/menu_bar.md#menubar) au [`PopupMenu`](../../reference/navml/widgets/menu/popup_menu/popup_menu.md#popupmenu) huonyesha.

## Dirisha katika markup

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

- **Mstatili ni hali (state).** Kuburuta, kubadilisha ukubwa na kukuza huweka `x`, `y`, `width` na `height`, kwa hiyo yape thamani za kuanzia kwa `=`, kamwe si ufungaji (binding).
- `first_focus` hutaja kidhibiti ambacho kibodi huenda kwake kila dirisha linapokuwa amilifu.
- `zoomable`, `resizable`, `closable` na `tileable` (zote zimewashwa kwa chaguo-msingi) huzima sehemu za fremu ya dirisha.
- `zoomed = True` hulifungua likijaza eneo-kazi.

## Kufungua, kuinua na kufunga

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

| Mwito | Hufanya |
|---|---|
| [`Desktop.open(window)`](../../reference/navml/widgets/desktop/desktop.md#desktopopen) | huongeza juu, hulipa namba, hulipa kibodi |
| [`Desktop.activate(window)`](../../reference/navml/widgets/desktop/desktop.md#desktopactivate) | huliinua na kulirudishia kidhibiti kilichokuwa na kibodi |
| [`Window.move_to(x, y)`](../../reference/navml/widgets/window/window.md#windowmove_to), [`resize_to(w, h)`](../../reference/navml/widgets/window/window.md#windowresize_to), [`locate(x, y, w, h)`](../../reference/navml/widgets/window/window.md#windowlocate) | huliweka mahali, likibaki kwenye eneo-kazi na juu ya ukubwa wake wa chini |
| [`Window.toggle_zoom()`](../../reference/navml/widgets/window/window.md#windowtoggle_zoom) | hujaza eneo-kazi, au hurudi nyuma |
| [`Window.begin_move()`](../../reference/navml/widgets/window/window.md#windowbegin_move) | Ctrl+F5: mishale husogeza, Shift+mishale hubadilisha ukubwa, Enter huhifadhi, Esc hutendua |
| [`Desktop.tile()`](../../reference/navml/widgets/desktop/desktop.md#desktoptile), [`cascade()`](../../reference/navml/widgets/desktop/desktop.md#desktopcascade), [`close_all()`](../../reference/navml/widgets/desktop/desktop.md#desktopclose_all) | *Dirisha > Vigae*, *Mporomoko*, *Funga yote* |
| [`Window.request_close()`](../../reference/navml/widgets/window/window.md#windowrequest_close) | hufunga kama mtumiaji alivyoomba: huuliza kwanza ikiwa dirisha linapaswa |
| [`Window.close()`](../../reference/navml/widgets/window/window.md#windowclose) | hufunga sasa, bila maswali |

`Desktop.open_windows` ni tuple tendaji (reactive) ya madirisha, inayobadilishwa dirisha linapofunguliwa au kufungwa; ifunge (bind) ili kuyaonyesha yote. *Dirisha > Orodha* (Alt+0) ni amri ya `WindowManager`, ambayo eneo-kazi huiendesha; huorodhesha kila dirisha kwa [`list_name()`](../../reference/navml/widgets/window/window.md#windowlist_name), ambayo dirisha linaweza kuibatilisha (override).

Vitufe vya eneo-kazi lenyewe: Ctrl+F5 ukubwa/kuhamisha, Alt+Z kukuza, F9/Shift+F9 linalofuata/lililotangulia, Ctrl+F4 kufunga, Alt+0 orodha.

## Kuuliza kabla ya kufunga

Dirisha lenye kitu cha kupoteza husema hivyo katika [`must_ask()`](../../reference/navml/widgets/window/window.md#windowmust_ask), ambayo ni ya kisawazishi (synchronous), na huuliza katika [`ask_to_close()`](../../reference/navml/widgets/window/window.md#windowask_to_close), ambayo inaweza kuonyesha kisanduku cha mazungumzo. Ikoni ya kufunga, Ctrl+F4, *Funga yote* na kutoka kwenye programu vyote hupitia hizo.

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

## Upau wa menyu katika markup

Menyu huandikwa kama mti. `SubMenu` hufungua kisanduku, `MenuItem` huomba amri, `MenuLine` ni kitenganishi. Muundo wa mstari mmoja huweka kila kipengee kwenye mstari mmoja:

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

- Kipengee ambacho amri yake hakuna kinachoweza kuiendesha kwa sasa hufifishwa; kipengee kisicho na `command` hufifishwa daima.
- `key` huonyeshwa tu wakati hakuna jedwali la vitufe linalofunga amri hiyo; kitufe kilichofungwa husomwa kutoka kwenye ufungaji.
- `tooltip` huonekana juu ya menyu iliyo wazi; `help_topic` ndicho F1 huonyesha wakati kipengee kimeangaziwa.
- Alama ✓ kando ya kipengee ni `checks()` ya amri (mstari wa `checked:` katika kizuizi cha `commands:`); `ticked: True` huiweka alama bila kujali.
- Mpe kila menyu ndogo `id`: ndivyo Python inavyoipata (`main_menu.window`).

## Menyu ya dirisha lenyewe

`SubMenu` iliyo mtoto wa dirisha hujiunga na upau wakati dirisha hilo ni amilifu, ikiwekwa kwa `after`/`before` (maelezo ya upau kwa Kiingereza). `local_menu` hufanya menyu hiyohiyo kuwa menyu yake ya kubofya kulia na ya Shift+F10:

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

Upau huonyesha menyu kama hizo wakati [`context`](../../reference/navml/widgets/menu/menu_bar/menu_bar.md#menubarcontext) yake ni dirisha hilo; Navigator huifunga kwa dirisha amilifu la eneo-kazi.

## Menyu kutoka Python

`MenuBar` na `SubMenu` hushiriki mbinu za [`MenuContainer`](../../reference/navml/widgets/menu/sub_menu/sub_menu.md#menucontainer). Nanga (`before=`, `after=`, `remove_entry`) ni kipengee, maelezo yake ya Kiingereza bila tilde, au amri.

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

## Menyu ibukizi

[`PopupMenu`](../../reference/navml/widgets/menu/popup_menu/popup_menu.md#popupmenu) huonyesha `SubMenu` moja mahali popote na hujibu `MenuItem` iliyochaguliwa, au `None`. Kama kisanduku cha mazungumzo, huanzishwa kwa `spawn` na kusubiriwa (await) humo.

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

## Menyu za muktadha

Kubofya kulia, kitufe cha Menu au Shift+F10 hufungua menyu ya muktadha ya wijeti. Dirisha hupata moja kutoka `local_menu`. Wijeti nyingine yoyote huchanganya [`ContextMenuHost`](../../reference/navml/widgets/menu/context_menu/context_menu.md#contextmenuhost) (mixin) na hushikilia mtoto wa [`ContextMenu`](../../reference/navml/widgets/menu/context_menu/context_menu.md#contextmenu), ambaye hajiungi kamwe na upau:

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

Amri iliyochaguliwa huendeshwa kutoka kwa mwenyeji (host), si kutoka kwa chochote kilichokuwa na kibodi. Batilisha [`context_menu()`](../../reference/navml/widgets/menu/context_menu/context_menu.md#contextmenuhostcontext_menu) ili kujenga menyu inayotegemea kilicho chini ya kiashiria cha kipanya.

## Paleti ya amri

Alt+Shift+P hufungua *Paleti ya amri* ya Navigator: kila `MenuItem` yenye amri, iwe imewashwa au imefifishwa, kutoka mahali kibodi ilipokuwa, pamoja na kila amri yenye kichwa ambayo jedwali la vitufe hufunga hapo. Amri mpya haihitaji chochote cha ziada ili ionekane: kipengee cha menyu au njia ya mkato yenye `title` kinatosha.
