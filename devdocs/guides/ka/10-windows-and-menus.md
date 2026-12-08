<!-- source: 805c5d2b0d41 -->
# ფანჯრები და მენიუები

ფანჯრები ცხოვრობენ სამუშაო მაგიდაზე [`Desktop`](../../reference/navml/widgets/desktop/desktop.md#desktop), ერთმანეთზე
გადაფარულნი;
თითოეული არის [`Window`](../../reference/navml/widgets/window/window.md#window), რომლის გადათრევა, ზომის შეცვლა,
გადიდება და დახურვა მომხმარებელს შეუძლია. მენიუები უხილავი პუნქტ-ვიჯეტების ხეებია, რომლებსაც
[`MenuBar`](../../reference/navml/widgets/menu/menu_bar/menu_bar.md#menubar) ან
[`PopupMenu`](../../reference/navml/widgets/menu/popup_menu/popup_menu.md#popupmenu) აჩვენებს.

## ფანჯარა მარკირებაში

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

- **მართკუთხედი მდგომარეობაა.** გადათრევა, ზომის შეცვლა და გადიდება ანიჭებს მნიშვნელობებს თვისებებს `x`, `y`, `width` და
  `height`, ამიტომ საწყისი მნიშვნელობები მათ ნიშნით `=` მიეცით და არასოდეს მიბმით.
- `first_focus` ასახელებს მართვის ელემენტს, რომელზეც კლავიატურა გადადის ყოველ ჯერზე, როცა ფანჯარა აქტიური ხდება.
- `zoomable`, `resizable`, `closable` და `tileable` (ყველა ნაგულისხმევად ჩართულია) ფანჯრის ჩარჩოს შესაბამის
  ნაწილებს თიშავს.
- `zoomed = True` ფანჯარას სამუშაო მაგიდის მთელ სივრცეზე ხსნის.

## გახსნა, წინ წამოწევა და დახურვა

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

| გამოძახება | რას აკეთებს |
|---|---|
| [`Desktop.open(window)`](../../reference/navml/widgets/desktop/desktop.md#desktopopen) | ამატებს ზემოდან, ანიჭებს ნომერს, აძლევს კლავიატურას |
| [`Desktop.activate(window)`](../../reference/navml/widgets/desktop/desktop.md#desktopactivate) | წინ წამოწევს და კლავიატურას უბრუნებს მართვის ელემენტს, რომელსაც ის ეკავა |
| [`Window.move_to(x, y)`](../../reference/navml/widgets/window/window.md#windowmove_to), [`resize_to(w, h)`](../../reference/navml/widgets/window/window.md#windowresize_to), [`locate(x, y, w, h)`](../../reference/navml/widgets/window/window.md#windowlocate) | ათავსებს, სამუშაო მაგიდაზე და მინიმალურ ზომაზე არანაკლებს |
| [`Window.toggle_zoom()`](../../reference/navml/widgets/window/window.md#windowtoggle_zoom) | ავსებს სამუშაო მაგიდას, ან უკან ბრუნდება |
| [`Window.begin_move()`](../../reference/navml/widgets/window/window.md#windowbegin_move) | Ctrl+F5: ისრები გადაადგილებს, Shift+ისრები ზომას ცვლის, Enter ინარჩუნებს, Esc აუქმებს |
| [`Desktop.tile()`](../../reference/navml/widgets/desktop/desktop.md#desktoptile), [`cascade()`](../../reference/navml/widgets/desktop/desktop.md#desktopcascade), [`close_all()`](../../reference/navml/widgets/desktop/desktop.md#desktopclose_all) | *ფანჯარა > გვერდიგვერდ*, *კასკადი*, *ყველას დახურვა* |
| [`Window.request_close()`](../../reference/navml/widgets/window/window.md#windowrequest_close) | ხურავს ისე, როგორც მომხმარებელმა მოითხოვა: ჯერ კითხულობს, თუ ფანჯარას ეს სჭირდება |
| [`Window.close()`](../../reference/navml/widgets/window/window.md#windowclose) | ხურავს ახლავე, შეკითხვების გარეშე |

`Desktop.open_windows` ფანჯრების რეაქტიული კორტეჟია, რომელიც იცვლება, როცა რომელიმე იხსნება ან იხურება; ყველას
საჩვენებლად მასზე მიიბით. *ფანჯარა > სია* (Alt+0) არის ბრძანება `WindowManager`, რომელსაც სამუშაო მაგიდა უშვებს;
ის თითოეულ ფანჯარას ჩამოთვლის მეთოდით
[`list_name()`](../../reference/navml/widgets/window/window.md#windowlist_name), რომლის გადაფარვაც ფანჯარას შეუძლია.

სამუშაო მაგიდის საკუთარი ღილაკები: Ctrl+F5 ზომა/გადაადგილება, Alt+Z გადიდება, F9/Shift+F9 შემდეგი/წინა, Ctrl+F4
დახურვა, Alt+0 სია.

## დახურვამდე კითხვა

ფანჯარა, რომელსაც დასაკარგი აქვს, ამას ამბობს მეთოდში
[`must_ask()`](../../reference/navml/widgets/window/window.md#windowmust_ask), რომელიც სინქრონულია, და კითხულობს
მეთოდში [`ask_to_close()`](../../reference/navml/widgets/window/window.md#windowask_to_close), რომელსაც დიალოგის
ჩვენება შეუძლია. დახურვის ხატულა, Ctrl+F4, *ყველას დახურვა* და პროგრამიდან გასვლა — ყველა მათზე გადის.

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

## მენიუს ზოლი მარკირებაში

მენიუები ხედ იწერება. `SubMenu` ხსნის ყუთს, `MenuItem` ბრძანებას ითხოვს, `MenuLine` გამყოფია. ჩაშენებული ფორმა
თითოეულ პუნქტს ერთ ხაზზე ინახავს:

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

- პუნქტი, რომლის ბრძანებასაც ამჟამად ვერაფერი უშვებს, ნაცრისფერია; პუნქტი თვისების `command` გარეშე ყოველთვის
  ნაცრისფერია.
- `key` ჩანს მხოლოდ მანამ, სანამ ბრძანებას არცერთი ღილაკების ცხრილი არ მიანიჭებს; მინიჭებული ღილაკი მინიჭებიდან
  იკითხება.
- `tooltip` ღია მენიუს ზემოთ ჩანს; `help_topic` არის ის, რასაც F1 აჩვენებს, სანამ პუნქტი მონიშნულია.
- ✓ პუნქტის გვერდით ბრძანების მეთოდი `checks()` არის (ხაზი `checked:` ბლოკში `commands:`); `ticked: True` მას ყოველთვის
  მონიშნავს.
- ყოველ ქვემენიუს მიეცით `id`: ასე პოულობს მას Python (`main_menu.window`).

## ფანჯრის საკუთარი მენიუ

ფანჯრის შვილი `SubMenu` ზოლს უერთდება, სანამ ეს ფანჯარა აქტიურია, და მის ადგილს განსაზღვრავს `after`/`before` (ზოლის
ინგლისური წარწერა). `local_menu` იმავე მენიუს მარჯვენა დაწკაპუნებისა და Shift+F10 ღილაკის მენიუდ
აქცევს:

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

ზოლი ასეთ მენიუებს აჩვენებს, როცა მისი [`context`](../../reference/navml/widgets/menu/menu_bar/menu_bar.md#menubarcontext)
ეს ფანჯარაა; Navigator მას სამუშაო მაგიდის აქტიურ ფანჯარაზე მიაბამს.

## მენიუები Python-იდან

`MenuBar` და `SubMenu` იზიარებენ კლასის
[`MenuContainer`](../../reference/navml/widgets/menu/sub_menu/sub_menu.md#menucontainer) მეთოდებს. ღუზა (`before=`, `after=`, `remove_entry`) არის პუნქტი, მისი ინგლისური წარწერა ტილდების გარეშე, ან
ბრძანება.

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

## ამომხტარი მენიუები

[`PopupMenu`](../../reference/navml/widgets/menu/popup_menu/popup_menu.md#popupmenu) ერთ ქვემენიუს `SubMenu` სადმე აჩვენებს და
პასუხად აბრუნებს არჩეულ პუნქტს `MenuItem` ან `None`. დიალოგის მსგავსად, ის იწყება მეთოდით `spawn` და იქ ელოდებიან
(await).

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

## კონტექსტური მენიუები

მარჯვენა დაწკაპუნება, Menu ღილაკი ან Shift+F10 ვიჯეტის კონტექსტურ მენიუს ხსნის. ფანჯარა მას თვისებიდან `local_menu`
იღებს. ნებისმიერი სხვა ვიჯეტი ურევს მიქსინს (mixin)
[`ContextMenuHost`](../../reference/navml/widgets/menu/context_menu/context_menu.md#contextmenuhost) და შეიცავს შვილს [`ContextMenu`](../../reference/navml/widgets/menu/context_menu/context_menu.md#contextmenu), რომელიც
ზოლს არასოდეს უერთდება:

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

არჩეული ბრძანება მასპინძლიდან ეშვება და არა იქიდან, რასაც კლავიატურა ეკავა. გადაფარეთ
[`context_menu()`](../../reference/navml/widgets/menu/context_menu/context_menu.md#contextmenuhostcontext_menu), რომ
ააგოთ მენიუ, რომელიც იმაზეა დამოკიდებული, რა არის მაჩვენებლის ქვეშ.

## ბრძანებების პალიტრა

Alt+Shift+P პროგრამაში Navigator ბრძანებების პალიტრას ხსნის: ყოველი ჩართული ან ნაცრისფერი `MenuItem` ბრძანებით, იქიდან,
სადაც კლავიატურა იყო, და ასევე ყოველი სათაურიანი ბრძანება, რომელსაც იქ ღილაკების ცხრილი ანიჭებს. ახალ ბრძანებას
გამოსაჩენად დამატებით არაფერი სჭირდება: საკმარისია მენიუს პუნქტი ან ღილაკის მინიჭება, რომლის ბრძანებასაც `title` აქვს.
