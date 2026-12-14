<!-- source: ca34f140d756 -->
# MenuBar

स्क्रीन के ऊपर मेनुओं की पंक्ति: Turbo Vision का `TMenuBar`। F10 या Alt+अक्षर कोई मेनू नीचे खोलता है। इसके मेनू [SubMenu](#submenu-menuitem-और-menuline) हैं; हर एक में आइटम, विभाजक और आगे के सबमेनू होते हैं।

![मेनू पट्टी, जिसका File मेनू नीचे खुला है](../../en/widgets/shots/menu-bar.svg)

## मार्कअप में

मेनू एक ट्री के रूप में लिखे जाते हैं। इनलाइन रूप हर प्रविष्टि को एक पंक्ति में रखता है:

```nml
from navml.commands import CascadeWindows, CloseWindow, NextWindow, TileWindows, ZoomWindow
from navml.widgets.menu.menu_bar import MenuBar
from navml.widgets.menu.menu_item import MenuItem
from navml.widgets.menu.menu_line import MenuLine
from navml.widgets.menu.sub_menu import SubMenu

#: The application's menu.
MainMenu(MenuBar):
    SubMenu: text='~F~ile'
        id: file
        MenuItem: text='~O~pen...', key='F3'
        MenuItem: text='~S~ave', key='F2'
        MenuLine:
        MenuItem: text='E~x~it', key='Alt-X'
    SubMenu: text='~W~indow'
        id: window
        tooltip: "Arrange and switch windows"
        MenuItem: text='~Z~oom', command=ZoomWindow
        MenuItem: text='~N~ext', command=NextWindow
        MenuLine:
        MenuItem: text='~T~ile', command=TileWindows
        MenuItem: text='C~a~scade', command=CascadeWindows
        MenuLine:
        MenuItem: text='~C~lose', command=CloseWindow
```

हर सबमेनू को एक `id` दें: Python उसे इसी से ढूँढता है (`main_menu.window`)। File के आइटम अभी किसी कमांड का नाम नहीं लेते, इसलिए वे धूसर दिखते हैं: हर एक को किसी ऐसी कमांड का `command=` दें जिसे आपका ऐप्लिकेशन संभालता है, जैसा नीचे का Python उदाहरण करता है।

## Python में

`MenuBar` और `SubMenu` मेनू बनाने और बदलने के लिए एक जैसे मेथड साझा करते हैं। एंकर (`before=`, `after=`) एक प्रविष्टि है, बिना टिल्ड के उसका अंग्रेज़ी कैप्शन, या कोई कमांड।

<!-- shot: 60x10 -->
```python
from navkit.commands import Command
from navml.commands import NextWindow, ZoomWindow
from navml.widgets.menu.menu_bar import MenuBar


class Open(Command):
    title = "Open"


class Save(Command):
    title = "Save"


class SaveAs(Command):
    title = "Save as"


class Exit(Command):
    title = "Exit"


def example() -> MenuBar:
    bar = MenuBar(width=60, height=1)
    file = bar.add_submenu("~F~ile")
    file.add_item("~O~pen...", Open, key="F3")
    file.add_item("~S~ave", Save, key="F2")
    file.add_line()
    file.add_item("E~x~it", Exit, key="Alt-X")
    file.add_item("Save ~a~s...", SaveAs, after="Save")
    window = bar.add_submenu("~W~indow")
    window.add_item("~Z~oom", ZoomWindow)
    window.add_item("~N~ext", NextWindow)
    return bar
```

कोई आइटम तब तक सक्षम रहता है जब तक ऐप्लिकेशन में कुछ उसकी कमांड चला सकता है: एक `commands:` ब्लॉक, या फ़ोकस वाले विजेट या उसके किसी पैरेंट पर एक `on_<command>` हैंडलर।

ऐप्लिकेशन के चलते समय प्रविष्टियाँ बदली जा सकती हैं:

```python
from navml.widgets.menu.menu_bar import MenuBar

bar = MenuBar()
file = bar.add_submenu("~F~ile")
file.add_item("~O~pen", key="F3")
file.add_item("~Q~uit")
file.entry("Open").disabled = True    # greyed whatever its command says
file.entry("Quit").hidden = True      # left out of the box
file.remove_entry("Open")
```

## SubMenu, MenuItem और MenuLine

| विजेट | यह क्या है | इसकी पंक्तियाँ |
|---|---|---|
| `SubMenu` | एक मेनू बॉक्स, पट्टी पर या किसी दूसरे मेनू के भीतर | `text`, `id`, `tooltip`, `help_topic`; `after`/`before` जब कोई विंडो इसे पट्टी में जोड़ती है |
| `MenuItem` | किसी कमांड को माँगने वाली एक प्रविष्टि | `text`, `command`, `key`, `tooltip`, `help_topic`, `ticked` |
| `MenuLine` | एक विभाजक | कोई नहीं |

- जिस आइटम की कमांड को अभी कुछ नहीं चला सकता, वह धूसर होता है; बिना `command` वाला आइटम मेनू पट्टी में हमेशा धूसर होता है (उसकी जगह [PopupMenu](popup-menu.md) उसका उत्तर देता है)।
- `key` तभी दिखाया जाता है जब कोई कुंजी तालिका कमांड को बाइंड नहीं करती; बाइंड की गई कुंजी बाइंडिंग से पढ़ी जाती है।
- किसी आइटम के बगल में ✓ कमांड का `checks()` है; `ticked: True` उसे हर हाल में टिक करता है।

## कुंजियाँ

| कुंजी | यह क्या करती है |
|---|---|
| F10 | पहला मेनू नीचे खोलें |
| Alt+अक्षर | वह मेनू नीचे खोलें जिसका कैप्शन उस अक्षर को चिह्नित करता है |
| Left, Right | पड़ोसी मेनू |
| Up, Down, Home, End | खुले मेनू में चलें |
| Enter, अक्षर | हाइलाइट किया गया, या चिह्नित, आइटम चलाएँ |
| Esc | मेनू बंद करें |

## यह भी देखें

- [लाइब्रेरी संदर्भ में `MenuBar`](../../../reference/navml/widgets/menu/menu_bar/menu_bar.md#menubar)
- [MenuBox](menu-box.md), [PopupMenu](popup-menu.md), [ContextMenu](context-menu.md)
- [विंडो और मेनू](../10-windows-and-menus.md)
