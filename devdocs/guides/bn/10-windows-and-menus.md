<!-- source: 805c5d2b0d41 -->
# উইন্ডো ও মেনু

উইন্ডোগুলো একটি [`Desktop`](../../reference/navml/widgets/desktop/desktop.md#desktop)-এ একটির উপর আরেকটি থাকে, প্রতিটি একটি [`Window`](../../reference/navml/widgets/window/window.md#window), যা ব্যবহারকারী টেনে সরাতে, আকার বদলাতে, জুম করতে ও বন্ধ করতে পারেন। মেনু হলো অদৃশ্য এন্ট্রি উইজেটের ট্রি, যা একটি [`MenuBar`](../../reference/navml/widgets/menu/menu_bar/menu_bar.md#menubar) বা একটি [`PopupMenu`](../../reference/navml/widgets/menu/popup_menu/popup_menu.md#popupmenu) দেখায়।

## মার্কআপে একটি উইন্ডো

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

- **আয়তক্ষেত্রটি অবস্থা (state)।** টেনে সরানো, আকার বদলানো ও জুম `x`, `y`, `width` ও `height`-এ মান বসায়, তাই এদের শুরুর মান `=` দিয়ে দিন, কখনো বাইন্ডিং দিয়ে নয়।
- `first_focus` সেই কন্ট্রোলের নাম দেয়, উইন্ডোটি যখনই সক্রিয় হয় কীবোর্ড যেখানে যায়।
- `zoomable`, `resizable`, `closable` ও `tileable` (সবগুলো ডিফল্টভাবে চালু) উইন্ডোর ফ্রেমের অংশগুলো বন্ধ করে।
- `zoomed = True` দিলে এটি পুরো ডেস্কটপ জুড়ে খোলে।

## খোলা, সামনে আনা ও বন্ধ করা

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

| কল | কী করে |
|---|---|
| [`Desktop.open(window)`](../../reference/navml/widgets/desktop/desktop.md#desktopopen) | সবার উপরে যোগ করে, নম্বর দেয়, কীবোর্ড দেয় |
| [`Desktop.activate(window)`](../../reference/navml/widgets/desktop/desktop.md#desktopactivate) | সামনে আনে এবং কীবোর্ড যে কন্ট্রোলে ছিল সেটি ফিরিয়ে দেয় |
| [`Window.move_to(x, y)`](../../reference/navml/widgets/window/window.md#windowmove_to), [`resize_to(w, h)`](../../reference/navml/widgets/window/window.md#windowresize_to), [`locate(x, y, w, h)`](../../reference/navml/widgets/window/window.md#windowlocate) | বসায়, ডেস্কটপের ভেতরে ও ন্যূনতম আকারের উপরে রেখে |
| [`Window.toggle_zoom()`](../../reference/navml/widgets/window/window.md#windowtoggle_zoom) | ডেস্কটপ ভরে দেয়, বা আগের অবস্থায় ফেরে |
| [`Window.begin_move()`](../../reference/navml/widgets/window/window.md#windowbegin_move) | Ctrl+F5: তীর কী সরায়, Shift+তীর কী আকার বদলায়, Enter রাখে, Esc ফিরিয়ে আনে |
| [`Desktop.tile()`](../../reference/navml/widgets/desktop/desktop.md#desktoptile), [`cascade()`](../../reference/navml/widgets/desktop/desktop.md#desktopcascade), [`close_all()`](../../reference/navml/widgets/desktop/desktop.md#desktopclose_all) | *উইন্ডো > টাইল*, *ক্যাসকেড*, *সব বন্ধ* |
| [`Window.request_close()`](../../reference/navml/widgets/window/window.md#windowrequest_close) | ব্যবহারকারী যেভাবে চেয়েছেন সেভাবে বন্ধ করে: উইন্ডোর প্রয়োজন হলে আগে জিজ্ঞাসা করে |
| [`Window.close()`](../../reference/navml/widgets/window/window.md#windowclose) | এখনই বন্ধ করে, কোনো প্রশ্ন ছাড়া |

`Desktop.open_windows` হলো উইন্ডোগুলোর একটি রিঅ্যাক্টিভ টাপল, কোনো উইন্ডো খুললে বা বন্ধ হলে যা বদলে দেওয়া হয়; সবগুলো দেখাতে এতে বাইন্ড করুন। *উইন্ডো > তালিকা* (Alt+0) হলো `WindowManager` কমান্ড, যা ডেস্কটপ চালায়; এটি প্রতিটি উইন্ডোকে [`list_name()`](../../reference/navml/widgets/window/window.md#windowlist_name) দিয়ে তালিকাভুক্ত করে, যা একটি উইন্ডো ওভাররাইড করতে পারে।

ডেস্কটপের নিজস্ব কী: Ctrl+F5 আকার/সরানো, Alt+Z জুম, F9/Shift+F9 পরের/আগের, Ctrl+F4 বন্ধ, Alt+0 তালিকা।

## বন্ধ করার আগে জিজ্ঞাসা

যে উইন্ডোর কিছু হারানোর আছে, সেটি তা জানায় [`must_ask()`](../../reference/navml/widgets/window/window.md#windowmust_ask)-এ, যা সিঙ্ক্রোনাস, এবং জিজ্ঞাসা করে [`ask_to_close()`](../../reference/navml/widgets/window/window.md#windowask_to_close)-এ, যা একটি ডায়ালগ দেখাতে পারে। বন্ধ করার আইকন, Ctrl+F4, *সব বন্ধ* ও প্রোগ্রাম থেকে বেরোনো সবই এদের মধ্য দিয়ে যায়।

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

## মার্কআপে মেনু বার

মেনু একটি ট্রি হিসেবে লেখা হয়। `SubMenu` একটি বক্স খোলে, `MenuItem` একটি কমান্ড চায়, `MenuLine` একটি বিভাজক। ইনলাইন রূপে প্রতিটি এন্ট্রি এক লাইনে থাকে:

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

- যে আইটেমের কমান্ড এই মুহূর্তে কিছুই চালাতে পারে না, সেটি ধূসর হয়; `command` ছাড়া একটি আইটেম সবসময় ধূসর।
- `key` কেবল তখনই দেখানো হয় যখন কোনো কী টেবিল কমান্ডটি বাইন্ড করে না; বাইন্ড করা কী বাইন্ডিং থেকে পড়া হয়।
- `tooltip` খোলা মেনুর উপরে দেখা যায়; এন্ট্রিটি হাইলাইট থাকার সময় F1 যা দেখায় তা হলো `help_topic`।
- একটি আইটেমের পাশে ✓ হলো কমান্ডের `checks()` (একটি `commands:` ব্লকে একটি `checked:` লাইন); `ticked: True` যাই হোক তাতে টিক দেয়।
- প্রতিটি সাবমেনুকে একটি `id` দিন: Python এভাবেই সেটি খুঁজে পায় (`main_menu.window`)।

## একটি উইন্ডোর নিজস্ব মেনু

একটি উইন্ডোর চাইল্ড `SubMenu` ওই উইন্ডো সক্রিয় থাকার সময় বারে যোগ হয়, `after`/`before` (বারের একটি ইংরেজি ক্যাপশন) অনুযায়ী বসানো। `local_menu` একই মেনুকে তার রাইট-ক্লিক ও Shift+F10 মেনু বানায়:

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

বারটি এমন মেনু দেখায় যখন তার [`context`](../../reference/navml/widgets/menu/menu_bar/menu_bar.md#menubarcontext) উইন্ডোটি হয়; Navigator এটিকে ডেস্কটপের সক্রিয় উইন্ডোর সাথে বাইন্ড করে।

## Python থেকে মেনু

`MenuBar` ও `SubMenu` [`MenuContainer`](../../reference/navml/widgets/menu/sub_menu/sub_menu.md#menucontainer)-এর মেথডগুলো ভাগ করে নেয়। একটি অ্যাঙ্কর (`before=`, `after=`, `remove_entry`) হলো একটি এন্ট্রি, টিল্ডা ছাড়া তার ইংরেজি ক্যাপশন, বা একটি কমান্ড।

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

## পপআপ মেনু

একটি [`PopupMenu`](../../reference/navml/widgets/menu/popup_menu/popup_menu.md#popupmenu) একটি `SubMenu` যেকোনো জায়গায় দেখায় এবং বেছে নেওয়া `MenuItem`, বা `None`, উত্তর দেয়। একটি ডায়ালগের মতোই, এটি `spawn` দিয়ে শুরু করা হয় এবং সেখানে await করা হয়।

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

## কনটেক্সট মেনু

রাইট ক্লিক, Menu কী বা Shift+F10 একটি উইজেটের কনটেক্সট মেনু খোলে। একটি উইন্ডো `local_menu` থেকে এটি পায়। অন্য যেকোনো উইজেট [`ContextMenuHost`](../../reference/navml/widgets/menu/context_menu/context_menu.md#contextmenuhost) মিক্সিন যোগ করে এবং একটি [`ContextMenu`](../../reference/navml/widgets/menu/context_menu/context_menu.md#contextmenu) চাইল্ড রাখে, যা কখনো বারে যোগ হয় না:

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

বেছে নেওয়া কমান্ড হোস্ট থেকে চলে, কীবোর্ড যার কাছে ছিল তার থেকে নয়। পয়েন্টারের নিচে কী আছে তার উপর নির্ভর করে এমন মেনু তৈরি করতে [`context_menu()`](../../reference/navml/widgets/menu/context_menu/context_menu.md#contextmenuhostcontext_menu) ওভাররাইড করুন।

## কমান্ড প্যালেট

Alt+Shift+P Navigator-এর কমান্ড প্যালেট খোলে: কীবোর্ড যেখানে ছিল সেখান থেকে কমান্ডযুক্ত প্রতিটি `MenuItem`, সক্রিয় হোক বা ধূসর, এবং সেখানে একটি কী টেবিল যে শিরোনামযুক্ত কমান্ডগুলো বাইন্ড করে তার সবগুলো। একটি নতুন কমান্ড সেখানে আসতে বাড়তি কিছু লাগে না: `title` থাকা একটি মেনু আইটেম বা একটি কী বাইন্ডিংই যথেষ্ট।
