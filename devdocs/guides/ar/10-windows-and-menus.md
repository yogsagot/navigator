<!-- source: 805c5d2b0d41 -->
# النوافذ والقوائم

تعيش النوافذ على [`Desktop`](../../reference/navml/widgets/desktop/desktop.md#desktop) متراكبة، وكل منها [`Window`](../../reference/navml/widgets/window/window.md#window) يستطيع المستخدم سحبه وتغيير حجمه وتكبيره وإغلاقه. والقوائم أشجار من ويدجتات (عناصر واجهة) غير مرئية تمثّل الإدخالات، يعرضها [`MenuBar`](../../reference/navml/widgets/menu/menu_bar/menu_bar.md#menubar) أو [`PopupMenu`](../../reference/navml/widgets/menu/popup_menu/popup_menu.md#popupmenu).

## نافذة في الترميز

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

- **المستطيل حالة.** السحب وتغيير الحجم والتكبير تُسند `x` و`y` و`width` و`height`، فأعطها قيما ابتدائية بـ `=`، لا ربطا أبدا.
- يسمّي `first_focus` عنصر التحكم الذي تذهب إليه لوحة المفاتيح كلما صارت النافذة نشطة.
- تُطفئ `zoomable` و`resizable` و`closable` و`tileable` (كلها مفعّلة افتراضيا) أجزاء الإطار.
- يفتحها `zoomed = True` مالئة سطح المكتب.

## الفتح والرفع والإغلاق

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

| الاستدعاء | ما يفعله |
|---|---|
| [`Desktop.open(window)`](../../reference/navml/widgets/desktop/desktop.md#desktopopen) | يضيفها في الأعلى، ويرقّمها، ويعطيها لوحة المفاتيح |
| [`Desktop.activate(window)`](../../reference/navml/widgets/desktop/desktop.md#desktopactivate) | يرفعها ويعيد لوحة المفاتيح إلى عنصر التحكم الذي كانت عنده |
| [`Window.move_to(x, y)`](../../reference/navml/widgets/window/window.md#windowmove_to)، [`resize_to(w, h)`](../../reference/navml/widgets/window/window.md#windowresize_to)، [`locate(x, y, w, h)`](../../reference/navml/widgets/window/window.md#windowlocate) | يضعها، مع إبقائها على سطح المكتب وفوق حجمها الأدنى |
| [`Window.toggle_zoom()`](../../reference/navml/widgets/window/window.md#windowtoggle_zoom) | يملأ بها سطح المكتب، أو يعيدها |
| [`Window.begin_move()`](../../reference/navml/widgets/window/window.md#windowbegin_move) | Ctrl+F5: الأسهم تحرّك، وShift مع الأسهم يغيّر الحجم، وEnter يُبقي، وEsc يتراجع |
| [`Desktop.tile()`](../../reference/navml/widgets/desktop/desktop.md#desktoptile)، [`cascade()`](../../reference/navml/widgets/desktop/desktop.md#desktopcascade)، [`close_all()`](../../reference/navml/widgets/desktop/desktop.md#desktopclose_all) | *نافذة > رصف*، *متتالية*، *إغلاق الكل* |
| [`Window.request_close()`](../../reference/navml/widgets/window/window.md#windowrequest_close) | يغلقها كما طلب المستخدم: يسأل أولا إن كان على النافذة أن تسأل |
| [`Window.close()`](../../reference/navml/widgets/window/window.md#windowclose) | يغلقها الآن، دون أسئلة |

`Desktop.open_windows` صفّ (tuple) تفاعلي من النوافذ، يُستبدل عند فتح إحداها أو إغلاقها؛ اربط به لعرضها كلها. و*نافذة > قائمة* (Alt+0) هو الأمر `WindowManager` الذي ينفّذه سطح المكتب؛ وهو يسرد كل نافذة باسم [`list_name()`](../../reference/navml/widgets/window/window.md#windowlist_name)، الذي يجوز للنافذة أن تعيد تعريفه.

مفاتيح سطح المكتب نفسه: Ctrl+F5 للحجم والنقل، وAlt+Z للتكبير، وF9/Shift+F9 للتالية والسابقة، وCtrl+F4 للإغلاق، وAlt+0 للقائمة.

## السؤال قبل الإغلاق

النافذة التي لديها ما قد يضيع تقول ذلك في [`must_ask()`](../../reference/navml/widgets/window/window.md#windowmust_ask)، وهو متزامن، وتسأل في [`ask_to_close()`](../../reference/navml/widgets/window/window.md#windowask_to_close)، الذي قد يعرض مربع حوار. أيقونة الإغلاق وCtrl+F4 و*إغلاق الكل* والخروج من البرنامج كلها تمر بهما.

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

## شريط القوائم في الترميز

تُكتب القوائم شجرةً. يفتح `SubMenu` مربعا، ويطلب `MenuItem` أمرا، و`MenuLine` فاصل. والصيغة المضمّنة تُبقي كل إدخال في سطر واحد:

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

- الإدخال الذي لا يستطيع شيء تنفيذ أمره الآن يكون رماديا؛ والإدخال الذي لا `command` له رمادي دائما.
- لا يظهر `key` إلا ما دام لا يوجد جدول مفاتيح يربط الأمر؛ أما المفتاح المربوط فيُقرأ من الربط.
- يظهر `tooltip` فوق القائمة المفتوحة؛ و`help_topic` هو ما يعرضه F1 ما دام الإدخال مظلَّلا.
- علامة ✓ بجانب الإدخال هي `checks()` الخاص بالأمر (سطر `checked:` في كتلة `commands:`)؛ و`ticked: True` يضعها في كل الأحوال.
- أعطِ كل قائمة فرعية `id`: فبه يجدها Python (`main_menu.window`).

## قائمة النافذة الخاصة

الابن `SubMenu` للنافذة ينضم إلى الشريط ما دامت تلك النافذة نشطة، في الموضع الذي يحدده `after`/`before` (عنوان إنجليزي في الشريط). ويجعل `local_menu` القائمة نفسها قائمةَ النقر بالزر الأيمن وShift+F10:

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

يعرض الشريط هذه القوائم حين يكون [`context`](../../reference/navml/widgets/menu/menu_bar/menu_bar.md#menubarcontext) الخاص به هو النافذة؛ ويربطه Navigator بالنافذة النشطة في سطح المكتب.

## القوائم من Python

يتشارك `MenuBar` و`SubMenu` توابع [`MenuContainer`](../../reference/navml/widgets/menu/sub_menu/sub_menu.md#menucontainer). والمرساة (`before=`، `after=`، `remove_entry`) إما إدخال، أو عنوانه الإنجليزي بلا علامات تيلدا، أو أمر.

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

## القوائم المنبثقة

يعرض [`PopupMenu`](../../reference/navml/widgets/menu/popup_menu/popup_menu.md#popupmenu) قائمة `SubMenu` واحدة في أي مكان، ويعيد الـ `MenuItem` المختار أو `None`. وهو، مثل مربع الحوار، يُبدأ بـ `spawn` ويُنتظر هناك.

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

## قوائم السياق

النقر بالزر الأيمن أو مفتاح Menu أو Shift+F10 يفتح قائمة السياق للويدجت. تحصل النافذة على قائمتها من `local_menu`. وأي ويدجت آخر يخلط [`ContextMenuHost`](../../reference/navml/widgets/menu/context_menu/context_menu.md#contextmenuhost) ويحمل ابنا [`ContextMenu`](../../reference/navml/widgets/menu/context_menu/context_menu.md#contextmenu) لا ينضم إلى الشريط أبدا:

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

الأمر المختار يُنفَّذ من المضيف، لا مما كانت عنده لوحة المفاتيح. أعد تعريف [`context_menu()`](../../reference/navml/widgets/menu/context_menu/context_menu.md#contextmenuhostcontext_menu) لبناء قائمة تعتمد على ما تحت المؤشر.

## لوحة الأوامر

يفتح Alt+Shift+P لوحة أوامر Navigator: كل `MenuItem` له أمر، مفعّلا كان أو رماديا، من حيث كانت لوحة المفاتيح، إضافة إلى كل أمر ذي عنوان يربطه جدول مفاتيح هناك. لا يحتاج الأمر الجديد إلى شيء إضافي ليظهر: يكفي إدخال قائمة أو ربط مفتاح مع `title`.
