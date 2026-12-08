<!-- source: 805c5d2b0d41 -->
# חלונות ותפריטים

חלונות נמצאים על [`Desktop`](../../reference/navml/widgets/desktop/desktop.md#desktop) וחופפים זה את זה; כל אחד מהם הוא [`Window`](../../reference/navml/widgets/window/window.md#window) שהמשתמש יכול לגרור, לשנות את גודלו, להגדיל ולסגור. תפריטים הם עצים של ווידג'טים בלתי נראים של פריטים, ש-[`MenuBar`](../../reference/navml/widgets/menu/menu_bar/menu_bar.md#menubar) או [`PopupMenu`](../../reference/navml/widgets/menu/popup_menu/popup_menu.md#popupmenu) מציגים.

## חלון בסימון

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

- **המלבן הוא מצב.** גרירה, שינוי גודל והגדלה מבצעים השמה ל-`x`, `y`, `width` ו-`height`, לכן תנו להם ערכי התחלה עם `=`, אף פעם לא קישור.
- `first_focus` מציין את הפקד שהמקלדת עוברת אליו בכל פעם שהחלון נעשה פעיל.
- `zoomable`, `resizable`, `closable` ו-`tileable` (כולם פעילים כברירת מחדל) מכבים את החלקים של המסגרת.
- `zoomed = True` פותח אותו כשהוא ממלא את שולחן העבודה.

## פתיחה, הבאה לחזית וסגירה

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

| קריאה | מה היא עושה |
|---|---|
| [`Desktop.open(window)`](../../reference/navml/widgets/desktop/desktop.md#desktopopen) | מוסיפה אותו למעלה, נותנת לו מספר ומעבירה אליו את המקלדת |
| [`Desktop.activate(window)`](../../reference/navml/widgets/desktop/desktop.md#desktopactivate) | מביאה אותו לחזית ומחזירה את המקלדת לפקד שהחזיק בה |
| [`Window.move_to(x, y)`](../../reference/navml/widgets/window/window.md#windowmove_to), [`resize_to(w, h)`](../../reference/navml/widgets/window/window.md#windowresize_to), [`locate(x, y, w, h)`](../../reference/navml/widgets/window/window.md#windowlocate) | ממקמות אותו, בתוך שולחן העבודה ולא מתחת לגודל המינימלי שלו |
| [`Window.toggle_zoom()`](../../reference/navml/widgets/window/window.md#windowtoggle_zoom) | ממלאת את שולחן העבודה, או חוזרת |
| [`Window.begin_move()`](../../reference/navml/widgets/window/window.md#windowbegin_move) | Ctrl+F5: חיצים מזיזים, Shift+חיצים משנים גודל, Enter משאיר, Esc מבטל |
| [`Desktop.tile()`](../../reference/navml/widgets/desktop/desktop.md#desktoptile), [`cascade()`](../../reference/navml/widgets/desktop/desktop.md#desktopcascade), [`close_all()`](../../reference/navml/widgets/desktop/desktop.md#desktopclose_all) | *חלון > פרוש*, *מדרג*, *סגור הכול* |
| [`Window.request_close()`](../../reference/navml/widgets/window/window.md#windowrequest_close) | סוגרת כפי שהמשתמש ביקש: שואלת קודם אם החלון חייב |
| [`Window.close()`](../../reference/navml/widgets/window/window.md#windowclose) | סוגרת מיד, בלי שאלות |

`Desktop.open_windows` הוא tuple ריאקטיבי של החלונות, שמוחלף כשחלון נפתח או נסגר; קשרו אליו כדי להציג את כולם. *חלון > רשימה* (Alt+0) היא הפקודה `WindowManager`, ששולחן העבודה מריץ; היא מציגה כל חלון לפי [`list_name()`](../../reference/navml/widgets/window/window.md#windowlist_name), שחלון רשאי לדרוס.

המקשים של שולחן העבודה עצמו: Ctrl+F5 גודל/הזזה, Alt+Z הגדלה, F9/Shift+F9 הבא/הקודם, Ctrl+F4 סגירה, Alt+0 הרשימה.

## שאלה לפני סגירה

חלון שיש לו מה להפסיד אומר זאת ב-[`must_ask()`](../../reference/navml/widgets/window/window.md#windowmust_ask), שהיא סינכרונית, ושואל ב-[`ask_to_close()`](../../reference/navml/widgets/window/window.md#windowask_to_close), שרשאית להציג תיבת דו-שיח. סמל הסגירה, Ctrl+F4, *סגור הכול* והיציאה מהתוכנית עוברים כולם דרכן.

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

## שורת התפריטים בסימון

תפריטים נכתבים כעץ. `SubMenu` פותח תיבה, `MenuItem` מבקש פקודה, `MenuLine` הוא קו מפריד. הצורה המוטבעת משאירה כל פריט בשורה אחת:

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

- פריט שאף אחד לא יכול להריץ את הפקודה שלו כרגע מוצג באפור; פריט בלי `command` תמיד אפור.
- `key` מוצג רק כל עוד אף טבלת מקשים לא קושרת את הפקודה; מקש קשור נקרא מתוך הקישור.
- `tooltip` מוצג מעל התפריט הפתוח; `help_topic` הוא מה ש-F1 מציג כשהפריט מודגש.
- ✓ ליד פריט הוא `checks()` של הפקודה (שורת `checked:` בבלוק `commands:`); `ticked: True` מסמן אותו בכל מקרה.
- תנו לכל תת-תפריט `id`: כך Python מוצא אותו (`main_menu.window`).

## התפריט של חלון

`SubMenu` שהוא ילד של חלון מצטרף לשורת התפריטים כל עוד החלון הזה פעיל, במקום שנקבע ב-`after`/`before` (כיתוב באנגלית של השורה). `local_menu` הופך את אותו תפריט לתפריט של הלחצן הימני ושל Shift+F10:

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

שורת התפריטים מציגה תפריטים כאלה כשה-[`context`](../../reference/navml/widgets/menu/menu_bar/menu_bar.md#menubarcontext) שלה הוא החלון; Navigator קושר אותו לחלון הפעיל של שולחן העבודה.

## תפריטים מ-Python

`MenuBar` ו-`SubMenu` חולקים את המתודות של [`MenuContainer`](../../reference/navml/widgets/menu/sub_menu/sub_menu.md#menucontainer). עוגן (`before=`, `after=`, `remove_entry`) הוא פריט, הכיתוב שלו באנגלית בלי טילדות, או פקודה.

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

## תפריטים קופצים

[`PopupMenu`](../../reference/navml/widgets/menu/popup_menu/popup_menu.md#popupmenu) מציג `SubMenu` אחד בכל מקום ועונה ב-`MenuItem` שנבחר, או `None`. כמו תיבת דו-שיח, מתחילים אותו עם `spawn` וממתינים לו שם.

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

## תפריטי הקשר

לחיצה ימנית, מקש Menu או Shift+F10 פותחים את תפריט ההקשר של ווידג'ט. חלון מקבל תפריט כזה מ-`local_menu`. כל ווידג'ט אחר משלב את [`ContextMenuHost`](../../reference/navml/widgets/menu/context_menu/context_menu.md#contextmenuhost) ומחזיק ילד [`ContextMenu`](../../reference/navml/widgets/menu/context_menu/context_menu.md#contextmenu), שאף פעם לא מצטרף לשורת התפריטים:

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

הפקודה שנבחרה רצה מהמארח, לא ממה שהחזיק במקלדת. דרסו את [`context_menu()`](../../reference/navml/widgets/menu/context_menu/context_menu.md#contextmenuhostcontext_menu) כדי לבנות תפריט שתלוי במה שנמצא מתחת לסמן העכבר.

## לוח הפקודות

Alt+Shift+P פותח את לוח הפקודות של Navigator: כל `MenuItem` עם פקודה, זמין או אפור, מהמקום שבו הייתה המקלדת, ועוד כל פקודה עם כותרת שטבלת מקשים קושרת שם. פקודה חדשה לא צריכה שום דבר נוסף כדי להופיע: פריט תפריט או הקצאת מקש עם `title` מספיקים.
