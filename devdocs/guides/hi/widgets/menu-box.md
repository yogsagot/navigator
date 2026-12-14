<!-- source: ca7062c22550 -->
# MenuBox

एक खुला मेनू: प्रविष्टियों का फ़्रेम वाला कॉलम, जिसमें से एक चुनी हुई है, ठीक वैसे पेंट किया गया जैसे Turbo Vision का `TMenuBox.Draw` पेंट करता है। [MenuBar](menu-bar.md) इसे अपने कैप्शन के नीचे खोलती है और [PopupMenu](popup-menu.md) इसे कहीं भी खोलता है; `MenuBox` वही है जिसे वे पेंट करते हैं, और इसकी अपनी कोई कुंजी नहीं होती।

![मेनू बॉक्स जिसका शीर्षक "Edit" है, दूसरी प्रविष्टि चुनी हुई और एक धूसर](../../en/widgets/shots/menu-box.svg)

ऐप्लिकेशन शायद ही कभी स्वयं बॉक्स बनाता है: वह [SubMenu](menu-bar.md#submenu-menuitem-और-menuline) लिखता है और किसी पट्टी या पॉपअप को उसे खोलने देता है। ऐसा मेनू पेंट करने के लिए सीधे एक बॉक्स बनाएँ जो कीबोर्ड नहीं लेता, जैसे कोई पूर्वावलोकन।

## मार्कअप में

बॉक्स जो दिखाता है वह किसी `SubMenu` की प्रविष्टियाँ हैं; बॉक्स स्वयं वह बनाता है जो उसे खोलता है:

```nml
from navml.widgets.dialog.commands import ClipboardCopy, ClipboardCut, ClipboardPaste
from navml.widgets.menu.menu_item import MenuItem
from navml.widgets.menu.menu_line import MenuLine
from navml.widgets.menu.sub_menu import SubMenu

#: The entries an Edit box shows.
EditMenu(SubMenu):
    text: "~E~dit"
    MenuItem: text='Cu~t~', command=ClipboardCut
    MenuItem: text='~C~opy', command=ClipboardCopy
    MenuItem: text='~P~aste', command=ClipboardPaste
```

## Python में

<!-- shot: 32x10 -->
```python
from navml.widgets.dialog.commands import ClipboardCopy, ClipboardCut, ClipboardPaste, SelectAll
from navml.widgets.menu.menu_box import MenuBox
from navml.widgets.menu.sub_menu import SubMenu


def example() -> MenuBox:
    menu = SubMenu(text="~E~dit")
    menu.add_item("Cu~t~", ClipboardCut, key="Shift-Del")
    menu.add_item("~C~opy", ClipboardCopy, key="Ctrl-Ins")
    menu.add_item("~P~aste", ClipboardPaste, key="Shift-Ins").disabled = True
    menu.add_line()
    menu.add_item("Select ~a~ll", SelectAll)
    box = MenuBox(menu, title="Edit")
    width, height = MenuBox.measure(menu, title="Edit")
    box.pin_rect(2, 1, width, height)    # a box keeps the size it is opened with
    box.current = 1
    return box
```

`MenuBox.measure(menu)` वह `(width, height)` है जो *menu* के लिए बॉक्स लेता है: सबसे चौड़ी प्रविष्टि जमा छह, उसकी कुंजी और दो रिक्त स्थान, कभी दस से कम नहीं; हर प्रविष्टि की एक पंक्ति और फ़्रेम की दो। इससे छोटा खोला गया बॉक्स स्क्रॉल होता है, और जहाँ प्रविष्टियाँ छिपी हैं वहाँ उसके फ़्रेम पर `▲` और `▼` होते हैं।

## प्रॉपर्टी

| नाम | डिफ़ॉल्ट | यह क्या है |
|---|---|---|
| `menu` | `None` | दिखाया गया `SubMenu`; कंस्ट्रक्टर का पहला आर्ग्युमेंट। |
| `current` | `-1` | चुनी हुई प्रविष्टि, `entries()` में एक इंडेक्स; किसी के लिए नहीं तो -1। |
| `title` | `""` | ऊपरी फ़्रेम में बीच में रखा कैप्शन; उसे समाने के लिए बॉक्स चौड़ा हो जाता है। |
| `footer` | `""` | निचले फ़्रेम में बीच में रखा कैप्शन। |
| `behind` | `None` | वह विजेट जिसके दृष्टिकोण से तय होता है कि कौन-सी प्रविष्टियाँ सक्षम हैं। |
| `shadow` | `True` | यह Turbo Vision की छाया डालता है। |

प्रविष्टि तब धूसर होती है जब वह `disabled` हो या `behind` से कुछ भी उसकी कमांड न चला सके; चालू टॉगल पर `√` का टिक लगता है। स्टाइलशीट के लिए इसके पार्ट: `MenuBox::item` और `MenuBox::hotkey`, हर एक `:selected` और `:disabled` के साथ।

## कुंजियाँ

कोई नहीं: जिस पट्टी या पॉपअप ने इसे खोला, वही `current` को चलाता है और चुनता है। `step(delta)`, `move(delta)` और `page(delta)` से वे इसे चलाते हैं, विभाजक छोड़ते हुए।

## यह भी देखें

- [लाइब्रेरी संदर्भ में `MenuBox`](../../../reference/navml/widgets/menu/menu_box/menu_box.md#menubox)
- [MenuBar](menu-bar.md), [PopupMenu](popup-menu.md), [ContextMenu](context-menu.md)
- [विंडो और मेनू](../10-windows-and-menus.md)
