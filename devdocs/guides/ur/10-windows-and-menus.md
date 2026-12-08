<!-- source: 805c5d2b0d41 -->
# ونڈوز اور مینو

ونڈوز ایک [`Desktop`](../../reference/navml/widgets/desktop/desktop.md#desktop) پر ایک دوسرے کے اوپر رہتی ہیں، ہر ایک [`Window`](../../reference/navml/widgets/window/window.md#window) ہوتی ہے جسے صارف گھسیٹ سکتا ہے، اس کا سائز بدل سکتا ہے، اسے بڑا کر سکتا ہے اور بند کر سکتا ہے۔ مینو غیر مرئی آئٹم ویجٹس کے درخت ہیں جنہیں ایک [`MenuBar`](../../reference/navml/widgets/menu/menu_bar/menu_bar.md#menubar) یا ایک [`PopupMenu`](../../reference/navml/widgets/menu/popup_menu/popup_menu.md#popupmenu) دکھاتا ہے۔

## مارک اپ میں ونڈو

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

- **مستطیل حالت (state) ہے۔** گھسیٹنا، سائز بدلنا اور بڑا کرنا `x`، `y`، `width` اور `height` میں ویلیو لکھتے ہیں، اس لیے انہیں ابتدائی ویلیو `=` سے دیں، کبھی بائنڈنگ نہیں۔
- `first_focus` اس کنٹرول کا نام ہے جسے کی بورڈ ملتا ہے جب بھی ونڈو فعال ہو۔
- `zoomable`، `resizable`، `closable` اور `tileable` (سب پہلے سے آن) فریم کے حصے بند کرتے ہیں۔
- `zoomed = True` اسے ڈیسک ٹاپ بھرتے ہوئے کھولتا ہے۔

## کھولنا، اوپر لانا اور بند کرنا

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

| کال | کیا کرتی ہے |
|---|---|
| [`Desktop.open(window)`](../../reference/navml/widgets/desktop/desktop.md#desktopopen) | سب سے اوپر جوڑتی ہے، نمبر دیتی ہے، کی بورڈ دیتی ہے |
| [`Desktop.activate(window)`](../../reference/navml/widgets/desktop/desktop.md#desktopactivate) | اوپر لاتی ہے اور کی بورڈ اسی کنٹرول کو واپس دیتی ہے جس کے پاس تھا |
| [`Window.move_to(x, y)`](../../reference/navml/widgets/window/window.md#windowmove_to)، [`resize_to(w, h)`](../../reference/navml/widgets/window/window.md#windowresize_to)، [`locate(x, y, w, h)`](../../reference/navml/widgets/window/window.md#windowlocate) | جگہ دیتی ہیں، ڈیسک ٹاپ پر اور کم از کم سائز سے اوپر رکھتے ہوئے |
| [`Window.toggle_zoom()`](../../reference/navml/widgets/window/window.md#windowtoggle_zoom) | ڈیسک ٹاپ بھرتی ہے، یا واپس جاتی ہے |
| [`Window.begin_move()`](../../reference/navml/widgets/window/window.md#windowbegin_move) | Ctrl+F5: تیر منتقل کرتے ہیں، Shift+تیر سائز بدلتے ہیں، Enter رکھتا ہے، Esc واپس کرتا ہے |
| [`Desktop.tile()`](../../reference/navml/widgets/desktop/desktop.md#desktoptile)، [`cascade()`](../../reference/navml/widgets/desktop/desktop.md#desktopcascade)، [`close_all()`](../../reference/navml/widgets/desktop/desktop.md#desktopclose_all) | *ونڈو > ٹائل*، *جھرنا*، *سب بند* |
| [`Window.request_close()`](../../reference/navml/widgets/window/window.md#windowrequest_close) | ایسے بند کرتی ہے جیسے صارف نے کہا: اگر ونڈو کو پوچھنا ہو تو پہلے پوچھتی ہے |
| [`Window.close()`](../../reference/navml/widgets/window/window.md#windowclose) | ابھی بند کرتی ہے، بغیر سوال کے |

`Desktop.open_windows` ونڈوز کا ایک ری ایکٹو ٹپل ہے، جو کسی ونڈو کے کھلنے یا بند ہونے پر بدل دیا جاتا ہے؛ سب کو دکھانے کے لیے اس سے بائنڈ کریں۔ *ونڈو > فہرست* (Alt+0) `WindowManager` کمانڈ ہے، جسے ڈیسک ٹاپ چلاتا ہے؛ یہ ہر ونڈو کو [`list_name()`](../../reference/navml/widgets/window/window.md#windowlist_name) سے درج کرتی ہے، جسے ونڈو اووررائیڈ کر سکتی ہے۔

ڈیسک ٹاپ کی اپنی کلیدیں: Ctrl+F5 سائز/منتقلی، Alt+Z بڑا کرنا، F9/Shift+F9 اگلی/پچھلی، Ctrl+F4 بند کرنا، Alt+0 فہرست۔

## بند کرنے سے پہلے پوچھنا

جس ونڈو کے پاس کھونے کو کچھ ہو وہ یہ بات [`must_ask()`](../../reference/navml/widgets/window/window.md#windowmust_ask) میں بتاتی ہے، جو ہم وقت (synchronous) ہے، اور [`ask_to_close()`](../../reference/navml/widgets/window/window.md#windowask_to_close) میں پوچھتی ہے، جو ڈائیلاگ باکس دکھا سکتا ہے۔ بند کرنے کا آئیکن، Ctrl+F4، *سب بند* اور پروگرام سے نکلنا سب انہی سے گزرتے ہیں۔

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

## مارک اپ میں مینو بار

مینو درخت کی شکل میں لکھے جاتے ہیں۔ `SubMenu` ایک باکس کھولتا ہے، `MenuItem` ایک کمانڈ مانگتا ہے، `MenuLine` ایک الگ کرنے والی لکیر ہے۔ ان لائن شکل ہر آئٹم کو ایک لائن پر رکھتی ہے:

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

- جس آئٹم کی کمانڈ ابھی کوئی نہیں چلا سکتا وہ دھندلا ہوتا ہے؛ جس آئٹم کی کوئی `command` نہ ہو وہ ہمیشہ دھندلا ہوتا ہے۔
- `key` صرف اس وقت دکھتی ہے جب کوئی کلیدی جدول کمانڈ کو بائنڈ نہ کرے؛ بائنڈ شدہ کلید بائنڈنگ سے پڑھی جاتی ہے۔
- `tooltip` کھلے مینو کے اوپر دکھتا ہے؛ `help_topic` وہ ہے جو F1 دکھاتا ہے جب آئٹم نمایاں ہو۔
- آئٹم کے ساتھ ✓ کمانڈ کا `checks()` ہے (`commands:` بلاک میں ایک `checked:` لائن)؛ `ticked: True` اسے ہر حال میں نشان لگاتا ہے۔
- ہر ذیلی مینو کو ایک `id` دیں: Python اسی سے اسے ڈھونڈتا ہے (`main_menu.window`)۔

## ونڈو کا اپنا مینو

ونڈو کا `SubMenu` بچہ اس وقت تک بار میں شامل رہتا ہے جب تک وہ ونڈو فعال ہو، اور اس کی جگہ `after`/`before` (بار کا انگریزی کیپشن) طے کرتے ہیں۔ `local_menu` اسی مینو کو اس کا رائٹ کلک اور Shift+F10 مینو بناتا ہے:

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

بار ایسے مینو اس وقت دکھاتا ہے جب اس کا [`context`](../../reference/navml/widgets/menu/menu_bar/menu_bar.md#menubarcontext) وہ ونڈو ہو؛ Navigator اسے ڈیسک ٹاپ کی فعال ونڈو سے بائنڈ کرتا ہے۔

## Python سے مینو

`MenuBar` اور `SubMenu` [`MenuContainer`](../../reference/navml/widgets/menu/sub_menu/sub_menu.md#menucontainer) کے میتھڈز میں شریک ہیں۔ ایک اینکر (`before=`، `after=`، `remove_entry`) ایک آئٹم ہے، یا اس کا انگریزی کیپشن ٹلڈز کے بغیر، یا ایک کمانڈ۔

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

## پاپ اپ مینو

[`PopupMenu`](../../reference/navml/widgets/menu/popup_menu/popup_menu.md#popupmenu) ایک `SubMenu` کہیں بھی دکھاتا ہے اور چنا گیا `MenuItem` لوٹاتا ہے، یا `None`۔ ڈائیلاگ باکس کی طرح اسے `spawn` سے شروع کیا جاتا ہے اور وہیں اس کا انتظار (await) کیا جاتا ہے۔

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

## سیاق و سباق کے مینو

رائٹ کلک، Menu کلید یا Shift+F10 کسی ویجٹ کا سیاق و سباق کا مینو کھولتے ہیں۔ ونڈو کو یہ `local_menu` سے ملتا ہے۔ کوئی بھی دوسرا ویجٹ [`ContextMenuHost`](../../reference/navml/widgets/menu/context_menu/context_menu.md#contextmenuhost) کو مکسن (mixin) کے طور پر شامل کرتا ہے اور ایک [`ContextMenu`](../../reference/navml/widgets/menu/context_menu/context_menu.md#contextmenu) بچہ رکھتا ہے، جو کبھی بار میں شامل نہیں ہوتا:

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

چنی گئی کمانڈ ہوسٹ سے چلتی ہے، اس سے نہیں جس کے پاس کی بورڈ تھا۔ ایسا مینو بنانے کے لیے جو پوائنٹر کے نیچے والی چیز پر منحصر ہو، [`context_menu()`](../../reference/navml/widgets/menu/context_menu/context_menu.md#contextmenuhostcontext_menu) کو اووررائیڈ کریں۔

## کمانڈ پیلیٹ

Alt+Shift+P Navigator کا کمانڈ پیلیٹ کھولتا ہے: ہر فعال یا دھندلا `MenuItem` جس کی کمانڈ ہو، وہاں سے جہاں کی بورڈ تھا، اور ساتھ ہر عنوان والی کمانڈ جسے وہاں کوئی کلیدی جدول بائنڈ کرتا ہو۔ نئی کمانڈ کو ظاہر ہونے کے لیے کچھ اضافی نہیں چاہیے: `title` والا مینو آئٹم یا کلیدی بندش کافی ہے۔
