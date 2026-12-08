<!-- source: 805c5d2b0d41 -->
# विंडो और मेनू

विंडो एक [`Desktop`](../../reference/navml/widgets/desktop/desktop.md#desktop) पर रहती हैं, एक-दूसरे पर चढ़ी हुई; हर एक [`Window`](../../reference/navml/widgets/window/window.md#window) है, जिसे उपयोगकर्ता खींच सकता है, उसका आकार बदल सकता है, ज़ूम कर सकता है और बंद कर सकता है। मेनू अदृश्य आइटम विजेटों के ट्री हैं, जिन्हें एक [`MenuBar`](../../reference/navml/widgets/menu/menu_bar/menu_bar.md#menubar) या [`PopupMenu`](../../reference/navml/widgets/menu/popup_menu/popup_menu.md#popupmenu) दिखाता है।

## मार्कअप में विंडो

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

- **आयत स्टेट है।** खींचना, आकार बदलना और ज़ूम करना `x`, `y`, `width` और `height` असाइन करते हैं, इसलिए उन्हें `=` से शुरुआती मान दें, बाइंडिंग कभी नहीं।
- `first_focus` उस कंट्रोल का नाम देता है जिस पर कीबोर्ड तब जाता है जब भी विंडो सक्रिय होती है।
- `zoomable`, `resizable`, `closable` और `tileable` (सभी डिफ़ॉल्ट रूप से चालू) फ़्रेम के हिस्सों को बंद करते हैं।
- `zoomed = True` उसे पूरे डेस्कटॉप में फैली हुई खोलता है।

## खोलना, आगे लाना और बंद करना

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

| कॉल | क्या करता है |
|---|---|
| [`Desktop.open(window)`](../../reference/navml/widgets/desktop/desktop.md#desktopopen) | सबसे ऊपर जोड़ता है, उसे नंबर देता है, कीबोर्ड उसे देता है |
| [`Desktop.activate(window)`](../../reference/navml/widgets/desktop/desktop.md#desktopactivate) | उसे आगे लाता है और कीबोर्ड उसी कंट्रोल को लौटाता है जिसके पास पहले था |
| [`Window.move_to(x, y)`](../../reference/navml/widgets/window/window.md#windowmove_to), [`resize_to(w, h)`](../../reference/navml/widgets/window/window.md#windowresize_to), [`locate(x, y, w, h)`](../../reference/navml/widgets/window/window.md#windowlocate) | उसे रखता है, डेस्कटॉप के अंदर और न्यूनतम आकार से बड़ा |
| [`Window.toggle_zoom()`](../../reference/navml/widgets/window/window.md#windowtoggle_zoom) | डेस्कटॉप भर देता है, या वापस आता है |
| [`Window.begin_move()`](../../reference/navml/widgets/window/window.md#windowbegin_move) | Ctrl+F5: तीर खिसकाते हैं, Shift+तीर आकार बदलते हैं, Enter रखता है, Esc पूर्ववत करता है |
| [`Desktop.tile()`](../../reference/navml/widgets/desktop/desktop.md#desktoptile), [`cascade()`](../../reference/navml/widgets/desktop/desktop.md#desktopcascade), [`close_all()`](../../reference/navml/widgets/desktop/desktop.md#desktopclose_all) | *विंडो > टाइल*, *कैस्केड*, *सब बंद करें* |
| [`Window.request_close()`](../../reference/navml/widgets/window/window.md#windowrequest_close) | वैसे बंद करता है जैसे उपयोगकर्ता ने कहा: अगर विंडो को पूछना हो तो पहले पूछता है |
| [`Window.close()`](../../reference/navml/widgets/window/window.md#windowclose) | अभी बंद करता है, बिना कुछ पूछे |

`Desktop.open_windows` विंडो का एक रिएक्टिव tuple है, जो कोई विंडो खुलने या बंद होने पर बदल दिया जाता है; सभी विंडो दिखाने के लिए उससे बाइंड करें। *विंडो > सूची* (Alt+0) `WindowManager` कमांड है, जिसे डेस्कटॉप चलाता है; वह हर विंडो को [`list_name()`](../../reference/navml/widgets/window/window.md#windowlist_name) से सूचीबद्ध करता है, जिसे कोई विंडो ओवरराइड कर सकती है।

डेस्कटॉप की अपनी कुंजियाँ: Ctrl+F5 आकार/खिसकाना, Alt+Z ज़ूम, F9/Shift+F9 अगली/पिछली, Ctrl+F4 बंद करना, Alt+0 सूची।

## बंद करने से पहले पूछना

जिस विंडो में कुछ खोने लायक हो, वह यह बात [`must_ask()`](../../reference/navml/widgets/window/window.md#windowmust_ask) में बताती है, जो सिंक्रोनस है, और [`ask_to_close()`](../../reference/navml/widgets/window/window.md#windowask_to_close) में पूछती है, जो संवाद बॉक्स दिखा सकता है। बंद करने का आइकन, Ctrl+F4, *सब बंद करें* और प्रोग्राम से बाहर निकलना, सभी इन्हीं से होकर जाते हैं।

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

## मार्कअप में मेनू पट्टी

मेनू एक ट्री के रूप में लिखे जाते हैं। `SubMenu` एक बॉक्स खोलता है, `MenuItem` एक कमांड माँगता है, `MenuLine` एक विभाजक है। इनलाइन रूप हर आइटम को एक ही पंक्ति में रखता है:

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

- जिस आइटम की कमांड को अभी कोई नहीं चला सकता, वह धूसर होता है; बिना `command` वाला आइटम हमेशा धूसर होता है।
- `key` तभी दिखती है जब तक कोई कुंजी तालिका उस कमांड को बाइंड नहीं करती; बाउंड कुंजी बाइंडिंग से पढ़ी जाती है।
- `tooltip` खुले मेनू के ऊपर दिखता है; `help_topic` वह है जो F1 तब दिखाता है जब आइटम हाइलाइट हो।
- आइटम के बगल में ✓ कमांड का `checks()` है (`commands:` ब्लॉक में एक `checked:` पंक्ति); `ticked: True` उसे हर हाल में टिक करता है।
- हर सबमेनू को एक `id` दें: Python उसे इसी से ढूँढता है (`main_menu.window`)।

## विंडो का अपना मेनू

विंडो का चाइल्ड `SubMenu` तब तक मेनू पट्टी में जुड़ा रहता है जब तक वह विंडो सक्रिय है; उसकी जगह `after`/`before` (पट्टी का एक अंग्रेज़ी कैप्शन) तय करते हैं। `local_menu` उसी मेनू को विंडो का राइट-क्लिक और Shift+F10 मेनू बनाता है:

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

पट्टी ऐसे मेनू तब दिखाती है जब उसका [`context`](../../reference/navml/widgets/menu/menu_bar/menu_bar.md#menubarcontext) वह विंडो हो; Navigator उसे डेस्कटॉप की सक्रिय विंडो से बाइंड करता है।

## Python से मेनू

`MenuBar` और `SubMenu` [`MenuContainer`](../../reference/navml/widgets/menu/sub_menu/sub_menu.md#menucontainer) के मेथड साझा करते हैं। एंकर (`before=`, `after=`, `remove_entry`) एक आइटम, टिल्ड के बिना उसका अंग्रेज़ी कैप्शन, या एक कमांड होता है।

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

## पॉपअप मेनू

[`PopupMenu`](../../reference/navml/widgets/menu/popup_menu/popup_menu.md#popupmenu) एक `SubMenu` को कहीं भी दिखाता है और चुना गया `MenuItem` उत्तर में देता है, या `None`। संवाद बॉक्स की तरह, उसे `spawn` से शुरू किया जाता है और वहीं उसका await किया जाता है।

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

## संदर्भ मेनू

राइट क्लिक, Menu कुंजी या Shift+F10 किसी विजेट का संदर्भ मेनू खोलता है। विंडो को यह `local_menu` से मिलता है। कोई और विजेट [`ContextMenuHost`](../../reference/navml/widgets/menu/context_menu/context_menu.md#contextmenuhost) को मिक्सिन के रूप में जोड़ता है और एक [`ContextMenu`](../../reference/navml/widgets/menu/context_menu/context_menu.md#contextmenu) चाइल्ड रखता है, जो मेनू पट्टी में कभी नहीं जुड़ता:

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

चुनी गई कमांड होस्ट से चलती है, न कि उससे जिसके पास कीबोर्ड था। पॉइंटर के नीचे जो है उस पर निर्भर मेनू बनाने के लिए [`context_menu()`](../../reference/navml/widgets/menu/context_menu/context_menu.md#contextmenuhostcontext_menu) को ओवरराइड करें।

## कमांड पैलेट

Alt+Shift+P Navigator का कमांड पैलेट खोलता है: कमांड वाला हर `MenuItem`, सक्षम हो या धूसर, उस जगह से जहाँ कीबोर्ड था, और साथ में हर शीर्षक वाली कमांड जिसे वहाँ कोई कुंजी तालिका बाइंड करती है। किसी नई कमांड को इसमें दिखने के लिए कुछ अतिरिक्त नहीं चाहिए: `title` वाला मेनू आइटम या कुंजी बाइंडिंग काफ़ी है।
