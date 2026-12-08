<!-- source: 805c5d2b0d41 -->
# Pəncərələr və menyular

Pəncərələr [`Desktop`](../../reference/navml/widgets/desktop/desktop.md#desktop) üzərində bir-birini örtərək yaşayır;
hər biri istifadəçinin sürükləyə, ölçüsünü dəyişə, böyüdə və bağlaya bildiyi bir
[`Window`](../../reference/navml/widgets/window/window.md#window)-dur. Menyular görünməz bənd vidcetlərindən ibarət
ağaclardır; onları [`MenuBar`](../../reference/navml/widgets/menu/menu_bar/menu_bar.md#menubar) və ya
[`PopupMenu`](../../reference/navml/widgets/menu/popup_menu/popup_menu.md#popupmenu) göstərir.

## Nişanlamada pəncərə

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

- **Düzbucaqlı vəziyyətdir.** Sürükləmə, ölçü dəyişmə və böyütmə `x`, `y`, `width` və `height`-a qiymət mənimsədir,
  ona görə onlara bağlama ilə deyil, `=` ilə başlanğıc qiymət verin.
- `first_focus` pəncərə hər dəfə aktiv olanda klaviaturanın keçdiyi idarəetmə elementini göstərir.
- `zoomable`, `resizable`, `closable` və `tileable` (hamısı standart olaraq açıqdır) çərçivənin hissələrini söndürür.
- `zoomed = True` onu bütün masaüstünü dolduraraq açır.

## Açmaq, önə gətirmək və bağlamaq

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

| Çağırış | Nə edir |
|---|---|
| [`Desktop.open(window)`](../../reference/navml/widgets/desktop/desktop.md#desktopopen) | ən üstə əlavə edir, nömrələyir, klaviaturanı ona verir |
| [`Desktop.activate(window)`](../../reference/navml/widgets/desktop/desktop.md#desktopactivate) | önə gətirir və klaviaturanın olduğu idarəetmə elementini ona qaytarır |
| [`Window.move_to(x, y)`](../../reference/navml/widgets/window/window.md#windowmove_to), [`resize_to(w, h)`](../../reference/navml/widgets/window/window.md#windowresize_to), [`locate(x, y, w, h)`](../../reference/navml/widgets/window/window.md#windowlocate) | yerləşdirir; masaüstündə və minimum ölçüsündən böyük saxlanır |
| [`Window.toggle_zoom()`](../../reference/navml/widgets/window/window.md#windowtoggle_zoom) | masaüstünü doldurur və ya geri qayıdır |
| [`Window.begin_move()`](../../reference/navml/widgets/window/window.md#windowbegin_move) | Ctrl+F5: oxlar yerini, Shift+oxlar ölçüsünü dəyişir, Enter saxlayır, Esc geri qaytarır |
| [`Desktop.tile()`](../../reference/navml/widgets/desktop/desktop.md#desktoptile), [`cascade()`](../../reference/navml/widgets/desktop/desktop.md#desktopcascade), [`close_all()`](../../reference/navml/widgets/desktop/desktop.md#desktopclose_all) | *Pəncərə > Düz*, *Pilləli*, *Hamısını bağla* |
| [`Window.request_close()`](../../reference/navml/widgets/window/window.md#windowrequest_close) | istifadəçinin istədiyi kimi bağlayır: pəncərə soruşmalıdırsa, əvvəl soruşur |
| [`Window.close()`](../../reference/navml/widgets/window/window.md#windowclose) | dərhal, sualsız bağlayır |

`Desktop.open_windows` pəncərələrin reaktiv kortejidir (tuple); pəncərə açılanda və ya bağlananda əvəz olunur. Hamısını
göstərmək üçün ona bağlayın. *Pəncərə > Siyahı* (Alt+0) masaüstünün icra etdiyi `WindowManager` əmridir; o, hər
pəncərəni [`list_name()`](../../reference/navml/widgets/window/window.md#windowlist_name) ilə sadalayır və pəncərə
bu metodu yenidən təyin edə bilər.

Masaüstünün öz düymələri: Ctrl+F5 ölçü/yer, Alt+Z böyütmə, F9/Shift+F9 növbəti/əvvəlki, Ctrl+F4 bağlama, Alt+0 siyahı.

## Bağlamazdan əvvəl soruşmaq

İtirəcəyi bir şey olan pəncərə bunu sinxron
[`must_ask()`](../../reference/navml/widgets/window/window.md#windowmust_ask) metodunda bildirir və
dialoq göstərə bilən [`ask_to_close()`](../../reference/navml/widgets/window/window.md#windowask_to_close) metodunda
soruşur. Bağlama işarəsi, Ctrl+F4, *Hamısını bağla* və proqramdan çıxış hamısı onlardan keçir.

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

## Nişanlamada menyu zolağı

Menyular ağac kimi yazılır. `SubMenu` menyu qutusu açır, `MenuItem` əmr istəyir, `MenuLine` ayırıcıdır. Daxili forma
hər bəndi bir sətirdə saxlayır:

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

- Hazırda heç kimin icra edə bilmədiyi əmrə malik bənd boz göstərilir; `command`-i olmayan bənd həmişə bozdur.
- `key` yalnız əmri heç bir düymə cədvəli təyin etmədikdə göstərilir; təyin edilmiş düymə təyinatdan oxunur.
- `tooltip` açıq menyunun üstündə görünür; `help_topic` bənd seçili olarkən F1-in göstərdiyidir.
- Bəndin yanındakı ✓ əmrin `checks()`-idir (`commands:` blokundakı `checked:` sətri); `ticked: True` onu hər halda
  işarələyir.
- Hər alt menyuya `id` verin: Python onu bununla tapır (`main_menu.window`).

## Pəncərənin öz menyusu

Pəncərənin uşağı olan `SubMenu` həmin pəncərə aktiv olduğu müddətdə menyu zolağına qoşulur və `after`/`before` (zolağın
ingiliscə başlığı) ilə yerləşdirilir. `local_menu` eyni menyunu onun sağ klik və Shift+F10 menyusu edir:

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

Menyu zolağı belə menyuları onun [`context`](../../reference/navml/widgets/menu/menu_bar/menu_bar.md#menubarcontext)-i
həmin pəncərə olduqda göstərir; Navigator onu masaüstünün aktiv pəncərəsinə bağlayır.

## Python-dan menyular

`MenuBar` və `SubMenu` [`MenuContainer`](../../reference/navml/widgets/menu/sub_menu/sub_menu.md#menucontainer)-in
metodlarını paylaşır. Lövbər (`before=`, `after=`, `remove_entry`) bənd özü, onun tildasız ingiliscə başlığı və ya
əmrdir.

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

## Açılan menyular

[`PopupMenu`](../../reference/navml/widgets/menu/popup_menu/popup_menu.md#popupmenu) bir `SubMenu`-nu istənilən yerdə
göstərir və seçilmiş `MenuItem`-i, ya da `None` qaytarır. Dialoq kimi, o da `spawn` ilə işə salınır və orada gözlənilir.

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

## Kontekst menyuları

Sağ klik, Menu düyməsi və ya Shift+F10 vidcetin kontekst menyusunu açır. Pəncərə onu `local_menu`-dan alır. İstənilən
başqa vidcet [`ContextMenuHost`](../../reference/navml/widgets/menu/context_menu/context_menu.md#contextmenuhost)-u
qarışdırır (mixin) və heç vaxt menyu zolağına qoşulmayan
[`ContextMenu`](../../reference/navml/widgets/menu/context_menu/context_menu.md#contextmenu) uşağını saxlayır:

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

Seçilmiş əmr klaviaturanın olduğu yerdən deyil, sahib vidcetdən icra olunur. Göstəricinin altında olandan asılı
menyu qurmaq üçün
[`context_menu()`](../../reference/navml/widgets/menu/context_menu/context_menu.md#contextmenuhostcontext_menu)
metodunu yenidən təyin edin.

## Əmr palitrası

Alt+Shift+P Navigator-un əmr palitrasını açır: klaviaturanın olduğu yerdən əlçatan, aktiv və ya boz olan, əmri olan
hər `MenuItem`, üstəlik orada düymə cədvəlinin təyin etdiyi başlıqlı hər əmr. Yeni əmrin orada görünməsi üçün əlavə heç
nə lazım deyil: `title`-ı olan menyu bəndi və ya düymə təyinatı kifayətdir.
