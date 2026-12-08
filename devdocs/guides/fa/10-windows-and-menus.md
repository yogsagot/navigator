<!-- source: 805c5d2b0d41 -->
# پنجره‌ها و منوها

پنجره‌ها روی یک [`Desktop`](../../reference/navml/widgets/desktop/desktop.md#desktop) قرار دارند و روی هم می‌افتند؛
هر کدام یک [`Window`](../../reference/navml/widgets/window/window.md#window) است که کاربر می‌تواند آن را بکشد، اندازه‌اش
را تغییر دهد، بزرگ کند و ببندد. منوها درخت‌هایی از ویجت‌های نامرئی گزینه‌اند که یک
[`MenuBar`](../../reference/navml/widgets/menu/menu_bar/menu_bar.md#menubar) یا یک
[`PopupMenu`](../../reference/navml/widgets/menu/popup_menu/popup_menu.md#popupmenu) نشانشان می‌دهد.

## پنجره در نشانه‌گذاری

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

- **مستطیل، وضعیت است.** کشیدن، تغییر اندازه و بزرگ کردن به `x`، `y`، `width` و `height` مقدار می‌دهند، پس مقدار
  آغازینشان را با `=` بدهید، هرگز با پیوند.
- `first_focus` کنترلی را نام می‌برد که هر بار پنجره فعال می‌شود صفحه‌کلید به آن می‌رود.
- `zoomable`، `resizable`، `closable` و `tileable` (همه به‌طور پیش‌فرض روشن) بخش‌های قاب پنجره را خاموش می‌کنند.
- `zoomed = True` پنجره را در حالتی باز می‌کند که کل میزکار را پر کرده است.

## باز کردن، به جلو آوردن و بستن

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

| فراخوانی | چه می‌کند |
|---|---|
| [`Desktop.open(window)`](../../reference/navml/widgets/desktop/desktop.md#desktopopen) | آن را روی همه می‌افزاید، شماره می‌دهد و صفحه‌کلید را به آن می‌دهد |
| [`Desktop.activate(window)`](../../reference/navml/widgets/desktop/desktop.md#desktopactivate) | آن را به جلو می‌آورد و کنترلی را که صفحه‌کلید را داشت به آن بازمی‌گرداند |
| [`Window.move_to(x, y)`](../../reference/navml/widgets/window/window.md#windowmove_to)، [`resize_to(w, h)`](../../reference/navml/widgets/window/window.md#windowresize_to)، [`locate(x, y, w, h)`](../../reference/navml/widgets/window/window.md#windowlocate) | آن را جای می‌دهد، درون میزکار و بزرگ‌تر از کمینهٔ اندازه‌اش |
| [`Window.toggle_zoom()`](../../reference/navml/widgets/window/window.md#windowtoggle_zoom) | میزکار را پر می‌کند، یا برمی‌گردد |
| [`Window.begin_move()`](../../reference/navml/widgets/window/window.md#windowbegin_move) | `Ctrl+F5`: پیکان‌ها جابه‌جا می‌کنند، `Shift`+پیکان‌ها اندازه را تغییر می‌دهند، `Enter` نگه می‌دارد، `Esc` برمی‌گرداند |
| [`Desktop.tile()`](../../reference/navml/widgets/desktop/desktop.md#desktoptile)، [`cascade()`](../../reference/navml/widgets/desktop/desktop.md#desktopcascade)، [`close_all()`](../../reference/navml/widgets/desktop/desktop.md#desktopclose_all) | *پنجره > کاشی*، *آبشاری*، *بستن همه* |
| [`Window.request_close()`](../../reference/navml/widgets/window/window.md#windowrequest_close) | بستن به درخواست کاربر: اگر پنجره باید بپرسد، نخست می‌پرسد |
| [`Window.close()`](../../reference/navml/widgets/window/window.md#windowclose) | همین حالا می‌بندد، بی‌پرسش |

`Desktop.open_windows` یک tuple واکنشی از پنجره‌هاست که با باز یا بسته شدن هر پنجره جایگزین می‌شود؛ برای نشان دادن
همهٔ آن‌ها به آن پیوند دهید. *پنجره > فهرست* (`Alt+0`) فرمان `WindowManager` است که میزکار اجرایش می‌کند؛ هر پنجره
را با [`list_name()`](../../reference/navml/widgets/window/window.md#windowlist_name) فهرست می‌کند که پنجره می‌تواند
آن را بازنویسی (override) کند.

کلیدهای خود میزکار: `Ctrl+F5` اندازه/جابه‌جایی، `Alt+Z` بزرگ کردن، `F9`/`Shift+F9` بعدی/پیشین، `Ctrl+F4` بستن،
`Alt+0` فهرست.

## پرسیدن پیش از بستن

پنجره‌ای که چیزی برای از دست دادن دارد این را در
[`must_ask()`](../../reference/navml/widgets/window/window.md#windowmust_ask) می‌گوید، که همگام است، و در
[`ask_to_close()`](../../reference/navml/widgets/window/window.md#windowask_to_close) می‌پرسد، که می‌تواند کادر
گفتگویی نشان دهد. نماد بستن، `Ctrl+F4`، *بستن همه* و خروج از برنامه همه از این دو می‌گذرند.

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

## نوار منو در نشانه‌گذاری

منوها به شکل درخت نوشته می‌شوند. `SubMenu` کادری باز می‌کند، `MenuItem` فرمانی درخواست می‌کند و `MenuLine` جداکننده
است. شکل درون‌خطی هر گزینه را در یک سطر نگه می‌دارد:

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

- گزینه‌ای که فعلاً هیچ‌چیز نمی‌تواند فرمانش را اجرا کند خاکستری است؛ گزینهٔ بدون `command` همیشه خاکستری است.
- `key` فقط تا وقتی نشان داده می‌شود که هیچ جدول کلیدها فرمان را پیوند نداده باشد؛ کلید پیوندشده از خود پیوند خوانده
  می‌شود.
- `tooltip` روی منوی باز نشان داده می‌شود؛ `help_topic` چیزی است که `F1` هنگام برجسته بودن گزینه نشان می‌دهد.
- علامت ✓ کنار یک گزینه از `checks()` فرمان می‌آید (سطر `checked:` در بلوک `commands:`)؛ `ticked: True` آن را در هر
  حال تیک می‌زند.
- به هر زیرمنو یک `id` بدهید: Python آن را از این راه پیدا می‌کند (`main_menu.window`).

## منوی خود پنجره

یک `SubMenu` که فرزند پنجره است، تا وقتی آن پنجره فعال است به نوار می‌پیوندد و جایش با `after`/`before` (یک عنوان
انگلیسی نوار) تعیین می‌شود. `local_menu` همان منو را منوی کلیک راست و `Shift+F10` پنجره می‌کند:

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

نوار چنین منوهایی را وقتی نشان می‌دهد که
[`context`](../../reference/navml/widgets/menu/menu_bar/menu_bar.md#menubarcontext) آن همان پنجره باشد؛ Navigator آن
را به پنجرهٔ فعال میزکار پیوند می‌دهد.

## منوها از Python

`MenuBar` و `SubMenu` متدهای
[`MenuContainer`](../../reference/navml/widgets/menu/sub_menu/sub_menu.md#menucontainer) را به اشتراک دارند. یک لنگر
(`before=`، `after=`، `remove_entry`) یک گزینه است، یا عنوان انگلیسی آن بدون `~`، یا یک فرمان.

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

## منوهای بازشو

یک [`PopupMenu`](../../reference/navml/widgets/menu/popup_menu/popup_menu.md#popupmenu) یک `SubMenu` را هر جا که بخواهید
نشان می‌دهد و `MenuItem` انتخاب‌شده، یا `None`، را پاسخ می‌دهد. مانند کادر گفتگو، با `spawn` آغاز می‌شود و همان‌جا
منتظرش می‌مانند.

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

## منوهای زمینه

کلیک راست، کلید Menu یا `Shift+F10` منوی زمینهٔ یک ویجت را باز می‌کند. پنجره منوی زمینه‌اش را از `local_menu` می‌گیرد.
هر ویجت دیگری [`ContextMenuHost`](../../reference/navml/widgets/menu/context_menu/context_menu.md#contextmenuhost) را
به‌عنوان میکسین (mixin) می‌گیرد و فرزندی از نوع
[`ContextMenu`](../../reference/navml/widgets/menu/context_menu/context_menu.md#contextmenu) دارد که هرگز به نوار
نمی‌پیوندد:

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

فرمان انتخاب‌شده از میزبان اجرا می‌شود، نه از هر آنچه صفحه‌کلید را داشت. برای ساختن منویی که به آنچه زیر اشاره‌گر است
بستگی دارد، [`context_menu()`](../../reference/navml/widgets/menu/context_menu/context_menu.md#contextmenuhostcontext_menu)
را بازنویسی کنید.

## پالت فرمان

`Alt+Shift+P` پالت فرمان Navigator را باز می‌کند: هر `MenuItem` فعال یا خاکستری که فرمانی دارد، از جایی که صفحه‌کلید
بود، به‌علاوهٔ هر فرمان عنوان‌داری که یک جدول کلیدها در آنجا پیوند داده است. فرمان تازه برای پیدا شدن در آن به چیز
دیگری نیاز ندارد: یک گزینهٔ منو یا یک کلید میانبر با `title` کافی است.
