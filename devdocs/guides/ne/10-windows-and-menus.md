<!-- source: 805c5d2b0d41 -->
# विन्डो र मेनुहरू

विन्डोहरू [`Desktop`](../../reference/navml/widgets/desktop/desktop.md#desktop) मा एकअर्कामाथि खप्टिएर रहन्छन्, प्रत्येक एउटा [`Window`](../../reference/navml/widgets/window/window.md#window), जसलाई प्रयोगकर्ताले तान्न, आकार बदल्न, जुम गर्न र बन्द गर्न सक्छ। मेनुहरू अदृश्य प्रविष्टि विजेटहरूका ट्री हुन्, जसलाई [`MenuBar`](../../reference/navml/widgets/menu/menu_bar/menu_bar.md#menubar) वा [`PopupMenu`](../../reference/navml/widgets/menu/popup_menu/popup_menu.md#popupmenu) ले देखाउँछ।

## मार्कअपमा विन्डो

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

- **आयत स्टेट हो।** तान्दा, आकार बदल्दा र जुम गर्दा `x`, `y`, `width` र `height` मा मान दिइन्छ, त्यसैले तिनलाई `=` ले सुरुको मान दिनुहोस्, कहिल्यै बाइन्डिङ होइन।
- `first_focus` ले त्यो कन्ट्रोल जनाउँछ जहाँ विन्डो सक्रिय हुँदा हरेकपटक किबोर्ड जान्छ।
- `zoomable`, `resizable`, `closable` र `tileable` (सबै पूर्वनिर्धारित रूपमा अन) ले फ्रेमका भागहरू बन्द गर्छन्।
- `zoomed = True` ले यसलाई डेस्कटप भरेर खोल्छ।

## खोल्ने, अगाडि ल्याउने र बन्द गर्ने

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

| कल | के गर्छ |
|---|---|
| [`Desktop.open(window)`](../../reference/navml/widgets/desktop/desktop.md#desktopopen) | सबैभन्दा माथि थप्छ, नम्बर दिन्छ, किबोर्ड दिन्छ |
| [`Desktop.activate(window)`](../../reference/navml/widgets/desktop/desktop.md#desktopactivate) | अगाडि ल्याउँछ र किबोर्ड भएको कन्ट्रोललाई फेरि किबोर्ड दिन्छ |
| [`Window.move_to(x, y)`](../../reference/navml/widgets/window/window.md#windowmove_to), [`resize_to(w, h)`](../../reference/navml/widgets/window/window.md#windowresize_to), [`locate(x, y, w, h)`](../../reference/navml/widgets/window/window.md#windowlocate) | राख्छ, डेस्कटपभित्र र न्यूनतम आकारभन्दा माथि राखेर |
| [`Window.toggle_zoom()`](../../reference/navml/widgets/window/window.md#windowtoggle_zoom) | डेस्कटप भर्छ, वा फर्कन्छ |
| [`Window.begin_move()`](../../reference/navml/widgets/window/window.md#windowbegin_move) | Ctrl+F5: तीरले सार्छ, Shift+तीरले आकार दिन्छ, Enter ले राख्छ, Esc ले फर्काउँछ |
| [`Desktop.tile()`](../../reference/navml/widgets/desktop/desktop.md#desktoptile), [`cascade()`](../../reference/navml/widgets/desktop/desktop.md#desktopcascade), [`close_all()`](../../reference/navml/widgets/desktop/desktop.md#desktopclose_all) | विन्डो > छेउछेउ, खुड्किलो, सबै बन्द |
| [`Window.request_close()`](../../reference/navml/widgets/window/window.md#windowrequest_close) | प्रयोगकर्ताले भनेझैँ बन्द गर्छ: विन्डोले सोध्नुपर्ने भए पहिले सोध्छ |
| [`Window.close()`](../../reference/navml/widgets/window/window.md#windowclose) | अहिल्यै बन्द गर्छ, कुनै प्रश्न बिना |

`Desktop.open_windows` विन्डोहरूको रियाक्टिभ टुपल हो, जुन कुनै विन्डो खुल्दा वा बन्द हुँदा बदलिन्छ; सबै देखाउन यसमा बाइन्ड गर्नुहोस्। विन्डो > सूची (Alt+0) `WindowManager` आदेश हो, जुन डेस्कटपले चलाउँछ; यसले प्रत्येक विन्डोलाई [`list_name()`](../../reference/navml/widgets/window/window.md#windowlist_name) ले सूचीबद्ध गर्छ, जसलाई विन्डोले ओभरराइड गर्न सक्छ।

डेस्कटपका आफ्नै कुञ्जीहरू: Ctrl+F5 आकार/सार्ने, Alt+Z जुम, F9/Shift+F9 अर्को/अघिल्लो, Ctrl+F4 बन्द, Alt+0 सूची।

## बन्द गर्नुअघि सोध्ने

गुमाउन सक्ने केही भएको विन्डोले त्यो कुरा [`must_ask()`](../../reference/navml/widgets/window/window.md#windowmust_ask) मा भन्छ, जुन सिन्क्रोनस हुन्छ, र [`ask_to_close()`](../../reference/navml/widgets/window/window.md#windowask_to_close) मा सोध्छ, जसले संवाद बाकस देखाउन सक्छ। बन्द गर्ने आइकन, Ctrl+F4, सबै बन्द र बाहिर निस्कने सबै तिनैबाट जान्छन्।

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

## मार्कअपमा मेनु पट्टी

मेनुहरू ट्रीका रूपमा लेखिन्छन्। `SubMenu` ले बाकस खोल्छ, `MenuItem` ले आदेश माग्छ, `MenuLine` विभाजक हो। इनलाइन रूपले प्रत्येक प्रविष्टिलाई एउटै लाइनमा राख्छ:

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

- अहिले कसैले चलाउन नसक्ने आदेश भएको वस्तु खरानी हुन्छ; `command` नभएको वस्तु सधैँ खरानी हुन्छ।
- `key` कुनै कुञ्जी तालिकाले आदेश बाइन्ड नगरेसम्म मात्र देखाइन्छ; बाइन्ड गरिएको कुञ्जी बाइन्डिङबाटै पढिन्छ।
- `tooltip` खुला मेनुमाथि देखिन्छ; `help_topic` प्रविष्टि हाइलाइट भएको बेला F1 ले देखाउने कुरा हो।
- वस्तुको छेउको ✓ आदेशको `checks()` हो (`commands:` ब्लकमा `checked:` लाइन); `ticked: True` ले जे भए पनि चिन्ह लगाउँछ।
- हरेक सबमेनुलाई `id` दिनुहोस्: Python ले यसलाई यसैबाट भेट्छ (`main_menu.window`)।

## विन्डोको आफ्नै मेनु

विन्डोको चाइल्ड `SubMenu` त्यो विन्डो सक्रिय रहेसम्म पट्टीमा जोडिन्छ, `after`/`before` (पट्टीको अङ्ग्रेजी क्याप्सन) ले राखिएको ठाउँमा। `local_menu` ले उही मेनुलाई यसको दायाँ-क्लिक र Shift+F10 मेनु बनाउँछ:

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

पट्टीको [`context`](../../reference/navml/widgets/menu/menu_bar/menu_bar.md#menubarcontext) त्यो विन्डो हुँदा पट्टीले त्यस्ता मेनुहरू देखाउँछ; Navigator ले यसलाई डेस्कटपको सक्रिय विन्डोमा बाइन्ड गर्छ।

## Python बाट मेनुहरू

`MenuBar` र `SubMenu` ले [`MenuContainer`](../../reference/navml/widgets/menu/sub_menu/sub_menu.md#menucontainer) का मेथडहरू साझा गर्छन्। एङ्कर (`before=`, `after=`, `remove_entry`) एउटा प्रविष्टि, टिल्डेबिनाको यसको अङ्ग्रेजी क्याप्सन, वा आदेश हो।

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

## पपअप मेनुहरू

[`PopupMenu`](../../reference/navml/widgets/menu/popup_menu/popup_menu.md#popupmenu) ले एउटा `SubMenu` जहाँसुकै देखाउँछ र छानिएको `MenuItem`, वा `None`, जवाफ दिन्छ। संवाद बाकसझैँ, यसलाई `spawn` ले सुरु गरिन्छ र त्यहीँ await गरिन्छ।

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

## सन्दर्भ मेनुहरू

दायाँ क्लिक, Menu कुञ्जी वा Shift+F10 ले विजेटको सन्दर्भ मेनु खोल्छ। विन्डोले यो `local_menu` बाट पाउँछ। अरू कुनै पनि विजेटले [`ContextMenuHost`](../../reference/navml/widgets/menu/context_menu/context_menu.md#contextmenuhost) मिक्सिन गर्छ र [`ContextMenu`](../../reference/navml/widgets/menu/context_menu/context_menu.md#contextmenu) चाइल्ड राख्छ, जुन कहिल्यै पट्टीमा जोडिँदैन:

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

छानिएको आदेश किबोर्ड भएको विजेटबाट होइन, होस्टबाट चल्छ। पोइन्टरमुनि के छ भन्नेमा भर पर्ने मेनु बनाउन [`context_menu()`](../../reference/navml/widgets/menu/context_menu/context_menu.md#contextmenuhostcontext_menu) ओभरराइड गर्नुहोस्।

## आदेश प्यालेट

Alt+Shift+P ले Navigator को आदेश प्यालेट खोल्छ: किबोर्ड जहाँ थियो त्यहाँबाट आदेश भएका सबै सक्षम वा खरानी `MenuItem`, साथै त्यहाँ कुञ्जी तालिकाले बाइन्ड गरेका शीर्षक भएका सबै आदेश। नयाँ आदेश देखिन थप केही चाहिँदैन: `title` भएको मेनु वस्तु वा कुञ्जी बाइन्डिङ नै पर्याप्त हुन्छ।
