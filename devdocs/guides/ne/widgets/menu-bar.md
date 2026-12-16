<!-- source: ca34f140d756 -->
# MenuBar

स्क्रिनको माथिपट्टि रहने मेनुहरूको पङ्क्ति: Turbo Vision को `TMenuBar`। F10 वा Alt+अक्षरले मेनु तल तान्छ। यसका मेनुहरू [SubMenu](#submenu-menuitem-र-menuline) हुन्; हरेकमा वस्तुहरू, विभाजकहरू र थप सबमेनुहरू हुन्छन्।

![File मेनु तल तानिएको मेनु पट्टी](../../en/widgets/shots/menu-bar.svg)

## मार्कअपमा

मेनुहरू रूखका रूपमा लेखिन्छन्। इनलाइन रूपले हरेक प्रविष्टिलाई एउटै लाइनमा राख्छ:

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

हरेक सबमेनुलाई `id` दिनुहोस्: Python ले यसलाई त्यसैबाट भेट्टाउँछ (`main_menu.window`)। File का वस्तुहरूले अहिलेसम्म कुनै आदेशको नाम दिँदैनन्, त्यसैले तिनीहरू धमिला देखिन्छन्: तल Python उदाहरणले जस्तै, हरेकलाई तपाईंको एप्लिकेसनले सम्हाल्ने आदेशको `command=` दिनुहोस्।

## Python मा

`MenuBar` र `SubMenu` ले मेनुहरू बनाउने र बदल्ने उही मेथडहरू साझा गर्छन्। एङ्कर (`before=`, `after=`) एउटा प्रविष्टि, टिल्डाबिनाको यसको अङ्ग्रेजी क्याप्सन, वा एउटा आदेश हो।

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

एप्लिकेसनमा कुनै कुराले यसको आदेश चलाउन सकेसम्म वस्तु सक्षम रहन्छ: `commands:` ब्लक, वा फोकस भएको विजेट वा त्यसको कुनै पेरेन्टमा `on_<command>` ह्यान्डलर।

एप्लिकेसन चलिरहँदा प्रविष्टिहरू बदल्न सकिन्छ:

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

## SubMenu, MenuItem र MenuLine

| विजेट | के हो | यसका लाइनहरू |
|---|---|---|
| `SubMenu` | पट्टीमा वा अर्को मेनुभित्रको मेनु बाकस | `text`, `id`, `tooltip`, `help_topic`; विन्डोले यसलाई पट्टीमा थप्दा `after`/`before` |
| `MenuItem` | आदेश माग्ने एउटा प्रविष्टि | `text`, `command`, `key`, `tooltip`, `help_topic`, `ticked` |
| `MenuLine` | विभाजक | कुनै पनि होइन |

- जुन वस्तुको आदेश अहिले कुनै कुराले चलाउन सक्दैन, त्यो धमिलो हुन्छ; `command` नभएको वस्तु मेनु पट्टीमा सधैँ धमिलो हुन्छ (बरु [PopupMenu](popup-menu.md) ले त्यसको जवाफ दिन्छ)।
- `key` कुनै कुञ्जी तालिकाले आदेश बाइन्ड नगरेसम्म मात्र देखाइन्छ; बाइन्ड गरिएको कुञ्जी बाइन्डिङबाटै पढिन्छ।
- वस्तुको छेउको ✓ आदेशको `checks()` हो; `ticked: True` ले जे भए पनि यसमा चिनो लगाउँछ।

## कुञ्जीहरू

| कुञ्जी | के गर्छ |
|---|---|
| F10 | पहिलो मेनु तल तान्छ |
| Alt+अक्षर | क्याप्सनले त्यो अक्षर चिन्ह लगाएको मेनु तल तान्छ |
| Left, Right | छिमेकी मेनु |
| Up, Down, Home, End | खुला मेनुमा सर्छ |
| Enter, अक्षर | हाइलाइट गरिएको, वा चिन्ह लगाइएको, वस्तु चलाउँछ |
| Esc | मेनु बन्द गर्छ |

## यो पनि हेर्नुहोस्

- [लाइब्रेरी सन्दर्भमा `MenuBar`](../../../reference/navml/widgets/menu/menu_bar/menu_bar.md#menubar)
- [MenuBox](menu-box.md), [PopupMenu](popup-menu.md), [ContextMenu](context-menu.md)
- [विन्डो र मेनुहरू](../10-windows-and-menus.md)
