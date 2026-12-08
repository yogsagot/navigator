<!-- source: 805c5d2b0d41 -->
# Պատուհաններ և մենյուներ

Պատուհանները ապրում են [`Desktop`](../../reference/navml/widgets/desktop/desktop.md#desktop)-ի վրա՝ իրար վրա ծածկվելով, և յուրաքանչյուրը [`Window`](../../reference/navml/widgets/window/window.md#window) է, որը օգտատերը կարող է քաշել, չափափոխել, մեծացնել և փակել։ Մենյուները անտեսանելի կետ-վիջեթների ծառեր են, որոնք ցույց է տալիս [`MenuBar`](../../reference/navml/widgets/menu/menu_bar/menu_bar.md#menubar)-ը կամ [`PopupMenu`](../../reference/navml/widgets/menu/popup_menu/popup_menu.md#popupmenu)-ն։

## Պատուհան նշագրման մեջ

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

- **Ուղղանկյունը վիճակ է։** Քաշելը, չափափոխելը և մեծացնելը վերագրում են `x`, `y`, `width` և `height` հատկությունները, ուստի նրանց սկզբնական արժեքները տվեք `=`-ով, երբեք՝ կապումով։
- `first_focus`-ը նշում է այն կառավարման տարրը, որին անցնում է ստեղնաշարը, երբ պատուհանը դառնում է ակտիվ։
- `zoomable`, `resizable`, `closable` և `tileable` հատկությունները (լռելյայն բոլորը միացված են) անջատում են շրջանակի համապատասխան մասերը։
- `zoomed = True` արժեքով պատուհանը բացվում է ամբողջ աշխատասեղանով։

## Բացում, առաջ բերում և փակում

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

| Կանչ | Ինչ է անում |
|---|---|
| [`Desktop.open(window)`](../../reference/navml/widgets/desktop/desktop.md#desktopopen) | ավելացնում է վերևում, համարակալում և տալիս ստեղնաշարը |
| [`Desktop.activate(window)`](../../reference/navml/widgets/desktop/desktop.md#desktopactivate) | առաջ է բերում և ստեղնաշարը վերադարձնում այն կառավարման տարրին, որն ուներ այն |
| [`Window.move_to(x, y)`](../../reference/navml/widgets/window/window.md#windowmove_to), [`resize_to(w, h)`](../../reference/navml/widgets/window/window.md#windowresize_to), [`locate(x, y, w, h)`](../../reference/navml/widgets/window/window.md#windowlocate) | տեղադրում է՝ պահելով աշխատասեղանի վրա և նվազագույն չափից ոչ փոքր |
| [`Window.toggle_zoom()`](../../reference/navml/widgets/window/window.md#windowtoggle_zoom) | լցնում է աշխատասեղանը կամ վերադառնում |
| [`Window.begin_move()`](../../reference/navml/widgets/window/window.md#windowbegin_move) | Ctrl+F5. սլաքները տեղափոխում են, Shift+սլաքները՝ չափափոխում, Enter-ը պահում է, Esc-ը՝ հետ բերում |
| [`Desktop.tile()`](../../reference/navml/widgets/desktop/desktop.md#desktoptile), [`cascade()`](../../reference/navml/widgets/desktop/desktop.md#desktopcascade), [`close_all()`](../../reference/navml/widgets/desktop/desktop.md#desktopclose_all) | *Պատուհան > Կողք կողքի*, *Կասկադ*, *Փակել բոլորը* |
| [`Window.request_close()`](../../reference/navml/widgets/window/window.md#windowrequest_close) | փակում է այնպես, ինչպես խնդրել է օգտատերը. նախ հարցնում է, եթե պատուհանը պետք է հարցնի |
| [`Window.close()`](../../reference/navml/widgets/window/window.md#windowclose) | փակում է անմիջապես, առանց հարցերի |

`Desktop.open_windows`-ը պատուհանների ռեակտիվ tuple է, որը փոխարինվում է, երբ որևէ պատուհան բացվում կամ փակվում է. կապեք դրան՝ բոլորը ցույց տալու համար։ *Պատուհան > Ցուցակ* (Alt+0) կետը `WindowManager` հրամանն է, որը կատարում է աշխատասեղանը. այն յուրաքանչյուր պատուհան թվարկում է [`list_name()`](../../reference/navml/widgets/window/window.md#windowlist_name)-ով, որը պատուհանը կարող է վերասահմանել։

Աշխատասեղանի սեփական ստեղները՝ Ctrl+F5՝ չափ/տեղափոխում, Alt+Z՝ մեծացում, F9/Shift+F9՝ հաջորդ/նախորդ, Ctrl+F4՝ փակում, Alt+0՝ ցուցակ։

## Հարցնել փակելուց առաջ

Պատուհանը, որը կարող է ինչ-որ բան կորցնել, այդ մասին ասում է [`must_ask()`](../../reference/navml/widgets/window/window.md#windowmust_ask) մեթոդում, որը սինխրոն է, և հարցնում է [`ask_to_close()`](../../reference/navml/widgets/window/window.md#windowask_to_close) մեթոդում, որը կարող է ցույց տալ երկխոսության պատուհան։ Փակման պատկերակը, Ctrl+F4-ը, *Փակել բոլորը* կետը և ծրագրից դուրս գալը բոլորն անցնում են դրանցով։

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

## Մենյուի գոտին նշագրման մեջ

Մենյուները գրվում են ծառի տեսքով։ `SubMenu`-ն բացում է տուփ, `MenuItem`-ը խնդրում է հրաման, `MenuLine`-ը բաժանարար է։ Ներտողային ձևը յուրաքանչյուր կետ պահում է մեկ տողում․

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

- Կետը, որի հրամանը ներկայումս ոչինչ չի կարող կատարել, մոխրագույն է. առանց `command`-ի կետը միշտ մոխրագույն է։
- `key`-ը ցուցադրվում է միայն այնքան ժամանակ, քանի դեռ որևէ ստեղների աղյուսակ չի կցում հրամանը. կցված ստեղնը կարդացվում է կցումից։
- `tooltip`-ը ցուցադրվում է բաց մենյուի վրա. `help_topic`-ն այն է, ինչ F1-ը ցույց է տալիս, քանի դեռ կետն ընդգծված է։
- Կետի կողքի ✓ նշանը հրամանի `checks()`-ն է (`checked:` տող `commands:` բլոկում). `ticked: True`-ն այն նշում է անկախ դրանից։
- Յուրաքանչյուր ենթամենյուի տվեք `id`. դրանով է Python-ը այն գտնում (`main_menu.window`)։

## Պատուհանի սեփական մենյուն

Պատուհանի զավակ `SubMenu`-ն միանում է գոտուն, քանի դեռ այդ պատուհանը ակտիվ է, և տեղադրվում է `after`/`before`-ով (գոտու անգլերեն վերնագիր)։ `local_menu`-ն նույն մենյուն դարձնում է պատուհանի աջ սեղմման և Shift+F10-ի մենյու․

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

Գոտին այդպիսի մենյուներ ցույց է տալիս, երբ նրա [`context`](../../reference/navml/widgets/menu/menu_bar/menu_bar.md#menubarcontext)-ը այդ պատուհանն է. Navigator-ը այն կապում է աշխատասեղանի ակտիվ պատուհանին։

## Մենյուներ Python-ից

`MenuBar`-ը և `SubMenu`-ն ունեն [`MenuContainer`](../../reference/navml/widgets/menu/sub_menu/sub_menu.md#menucontainer)-ի ընդհանուր մեթոդները։ Խարիսխը (`before=`, `after=`, `remove_entry`) կա՛մ կետ է, կա՛մ նրա անգլերեն վերնագիրը՝ առանց ալիքանիշերի (tilde), կա՛մ հրաման։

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

## Թռուցիկ մենյուներ

[`PopupMenu`](../../reference/navml/widgets/menu/popup_menu/popup_menu.md#popupmenu)-ն ցանկացած տեղում ցույց է տալիս մեկ `SubMenu` և պատասխանում ընտրված `MenuItem`-ով կամ `None`-ով։ Ինչպես երկխոսության պատուհանը, այն գործարկվում է `spawn`-ով և սպասվում (await) այնտեղ։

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

## Համատեքստային մենյուներ

Աջ սեղմումը, Menu ստեղնը կամ Shift+F10-ը բացում են վիջեթի համատեքստային մենյուն։ Պատուհանը այն ստանում է `local_menu`-ից։ Ցանկացած այլ վիջեթ խառնում է (mixin) [`ContextMenuHost`](../../reference/navml/widgets/menu/context_menu/context_menu.md#contextmenuhost) դասը և պահում [`ContextMenu`](../../reference/navml/widgets/menu/context_menu/context_menu.md#contextmenu) զավակ, որը երբեք չի միանում գոտուն․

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

Ընտրված հրամանը կատարվում է հյուրընկալող վիջեթից, ոչ թե այն տարրից, որն ուներ ստեղնաշարը։ Վերասահմանեք [`context_menu()`](../../reference/navml/widgets/menu/context_menu/context_menu.md#contextmenuhostcontext_menu)-ն՝ այնպիսի մենյու կառուցելու համար, որը կախված է ցուցիչի տակ գտնվողից։

## Հրամանների պալիտրա

Alt+Shift+P-ն բացում է Navigator-ի հրամանների պալիտրան (command palette)՝ հրաման ունեցող յուրաքանչյուր `MenuItem`, միացված թե մոխրագույն, այնտեղից, որտեղ ստեղնաշարն էր, գումարած վերնագիր ունեցող յուրաքանչյուր հրաման, որը այնտեղ կցում է որևէ ստեղների աղյուսակ։ Նոր հրամանին հայտնվելու համար ոչինչ հավելյալ պետք չէ. բավական է `title` ունեցող մենյուի կետ կամ ստեղների կցում։
