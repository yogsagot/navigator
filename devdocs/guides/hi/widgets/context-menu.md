<!-- source: cb0792a55b81 -->
# ContextMenu

किसी विजेट का अपना मेनू, जो वहीं खुलता है जहाँ उपयोगकर्ता उसकी ओर इशारा करता है: दायाँ क्लिक, Menu कुंजी या Shift+F10। यह मूल से हटकर है: DOS Navigator और Turbo Vision में ऐसा कुछ नहीं था। इसके दो हिस्से हैं: `ContextMenu`, एक [SubMenu](menu-bar.md#submenu-menuitem-और-menuline) जो उस विजेट के चाइल्ड के रूप में घोषित होता है जिसका वह है, और जो कभी मेनू पट्टी में शामिल नहीं होता; और `ContextMenuHost`, वह मिक्सिन (mixin) जो इसे एक [PopupMenu](popup-menu.md) में खोलता है और चुनी गई कमांड को होस्ट से चलाता है।

![एक विंडो में एक सूची, जिसका संदर्भ मेनू एक पंक्ति के ऊपर खुला है](../../en/widgets/shots/context-menu.svg)

## मार्कअप में

[Window](window.md) को किसी मिक्सिन की ज़रूरत नहीं: इसका `local_menu` वही मेनू है जिसे यह खोलता है। वहाँ एक `ContextMenu` चाइल्ड का नाम दें, या एक `SubMenu` का जिसे मेनू पट्टी भी दिखाती है, ताकि दोनों एक ही सूची हों:

```nml
from navml.commands import CloseWindow, NextWindow, ZoomWindow
from navml.widgets.menu.context_menu import ContextMenu
from navml.widgets.menu.menu_item import MenuItem
from navml.widgets.menu.menu_line import MenuLine
from navml.widgets.window import Window

#: A window whose right click offers its own commands.
NotesWindow(Window):
    title: "Notes"
    local_menu: notes_menu

    ContextMenu:
        id: notes_menu
        MenuItem: text='~Z~oom', command=ZoomWindow
        MenuItem: text='~N~ext', command=NextWindow
        MenuLine:
        MenuItem: text='~C~lose', command=CloseWindow
```

[InputLine](input-line.md) के अपने *काटें*, *कॉपी करें*, *चिपकाएँ*, *साफ़ करें* और *सब चुनें* होते हैं।

## Python में

कोई भी दूसरा विजेट `ContextMenuHost` को मिलाता है और एक `ContextMenu` चाइल्ड रखता है:

<!-- shot: 46x12 -->
```python
from navml.widgets import ContextMenu, ContextMenuHost, ListViewer, Window
from navml.widgets.dialog.commands import ClipboardCopy, SelectAll


class FileList(ContextMenuHost, ListViewer):
    def __init__(self, **kwargs) -> None:
        super().__init__(**kwargs)
        menu = ContextMenu(parent=self)
        menu.add_item("~C~opy", ClipboardCopy, "Ctrl-Ins")
        menu.add_line()
        menu.add_item("Select ~a~ll", SelectAll)

    def prepare_context(self, x: int, y: int) -> None:
        index = self.index_at(x, y)          # move to the row clicked first
        if index is not None:
            self.cursor = index


def example() -> Window:
    window = Window(title="Files", x=2, y=1, width=36, height=10)
    files = FileList(parent=window, framed=False)
    files.pin_edges(left=1, right=1, top=1, bottom=1)
    files.items = ["notes.txt", "report.pdf", "photo.jpg", "backup.tar"]
    window.first_focus = files
    return window
```

चुनी गई कमांड होस्ट से चलती है, न कि उससे जिसके पास कीबोर्ड था, इसलिए होस्ट के `on_*` हैंडलर और `commands:` उसका उत्तर देते हैं।

## हुक

होस्ट इन्हें ओवरराइड कर सकता है; हर एक का एक डिफ़ॉल्ट है।

| मेथड | डिफ़ॉल्ट | यह क्या है |
|---|---|---|
| `context_menu()` | पहला दिखाई देने वाला `ContextMenu` चाइल्ड | अभी दिखाने वाला मेनू, या कोई नहीं तो None। पॉइंटर के नीचे जो है उस पर निर्भर मेनू बनाने के लिए इसे ओवरराइड करें। |
| `prepare_context(x, y)` | कुछ नहीं | बॉक्स खुलने से पहले होस्ट के अपने कर्सर को क्लिक की जगह ले जाता है। |
| `context_point()` | कैरेट के नीचे, नहीं तो `(1, 1)` | कीबोर्ड बॉक्स को कहाँ खोलता है। |
| `context_focus` | `True` | क्या मेनू खोलने से होस्ट को कीबोर्ड मिलता है। |

जो होस्ट दाएँ बटन को कोई और अर्थ देता है, वह क्लिक के लिए `context_menu()` से None लौटाता है।

दूसरा कोड `contribute(HostClass, add)` से किसी क्लास के हर होस्ट में प्रविष्टियाँ जोड़ता है, जहाँ `add(host, menu)` उन्हें जोड़ता है; बॉक्स बंद होने पर वे फिर निकाल दी जाती हैं, और `withdraw()` योगदान वापस ले लेता है।

## कुंजियाँ

| कुंजी | यह क्या करती है |
|---|---|
| दायाँ क्लिक | पॉइंटर पर तैयारी करता है, फिर वहीं मेनू खोलता है |
| Menu, Shift+F10 | `ShowContextMenu` कमांड: इसे `context_point()` पर खोलती है |

बॉक्स में कुंजियाँ [PopupMenu](popup-menu.md) की होती हैं, और दायाँ बटन भी चुनता है।

## यह भी देखें

- [लाइब्रेरी संदर्भ में `ContextMenu`](../../../reference/navml/widgets/menu/context_menu/context_menu.md#contextmenu), [`ContextMenuHost`](../../../reference/navml/widgets/menu/context_menu/context_menu.md#contextmenuhost)
- [PopupMenu](popup-menu.md), [MenuBox](menu-box.md), [Window](window.md)
- [विंडो और मेनू](../10-windows-and-menus.md)
