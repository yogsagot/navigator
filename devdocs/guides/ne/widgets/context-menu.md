<!-- source: cb0792a55b81 -->
# ContextMenu

विजेटको आफ्नै मेनु, प्रयोगकर्ताले त्यसलाई देखाएकै ठाउँमा खुल्ने: दायाँ-क्लिक, Menu कुञ्जी वा Shift+F10 ले। यो मौलिकबाट विचलन हो: DOS Navigator र Turbo Vision मा यस्तो थिएन। दुई भाग: `ContextMenu`, जुन विजेटको चाइल्डका रूपमा घोषणा गरिएको एउटा [SubMenu](menu-bar.md#submenu-menuitem-र-menuline) हो र कहिल्यै मेनु पट्टीमा जोडिँदैन; र `ContextMenuHost`, जुन मिक्सिनले यसलाई [PopupMenu](popup-menu.md) मा खोल्छ र छानिएको आदेश होस्टबाट चलाउँछ।

![विन्डोभित्रको सूची, एउटा पङ्क्तिमाथि यसको सन्दर्भ मेनु खुलेको](../../en/widgets/shots/context-menu.svg)

## मार्कअपमा

[Window](window.md) लाई कुनै मिक्सिन चाहिँदैन: यसको `local_menu` नै यसले खोल्ने मेनु हो। त्यहाँ एउटा `ContextMenu` चाइल्डको नाम दिनुहोस्, वा मेनु पट्टीले पनि देखाउने `SubMenu` को, ताकि दुवै एउटै सूची होऊन्:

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

[InputLine](input-line.md) सँग आफ्नै *काट्नुहोस्*, *प्रतिलिपि*, *टाँस्नुहोस्*, *खाली गर्नुहोस्* र *सबै छान्नुहोस्* हुन्छन्।

## Python मा

अरू कुनै पनि विजेटले `ContextMenuHost` मिक्सिन मिसाउँछ र एउटा `ContextMenu` चाइल्ड राख्छ:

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

छानिएको आदेश किबोर्ड भएको जुनसुकै विजेटबाट होइन, होस्टबाट चल्छ, त्यसैले होस्टका `on_*` ह्यान्डलरहरू र `commands:` ले यसको जवाफ दिन्छन्।

## हुकहरू

होस्टले यिनलाई ओभरराइड गर्न सक्छ; हरेकको पूर्वनिर्धारित हुन्छ।

| मेथड | पूर्वनिर्धारित | के हो |
|---|---|---|
| `context_menu()` | पहिलो देखिने `ContextMenu` चाइल्ड | अहिले देखाउने मेनु, वा कुनै नभए None। पोइन्टरमुनि के छ भन्नेमा भर पर्ने मेनु बनाउन यसलाई ओभरराइड गर्नुहोस्। |
| `prepare_context(x, y)` | केही होइन | बाकस खुल्नुअघि होस्टको आफ्नै कर्सरलाई क्लिकमा सार्छ। |
| `context_point()` | क्यारेटमुनि, नत्र `(1, 1)` | किबोर्डले बाकस कहाँ खोल्छ। |
| `context_focus` | `True` | मेनु खोल्दा होस्टलाई किबोर्ड दिने कि नदिने। |

दायाँ बटनलाई अर्कै अर्थ दिने होस्टले क्लिकका लागि `context_menu()` बाट None फर्काउँछ।

अरू कोडले `contribute(HostClass, add)` ले कुनै क्लासका हरेक होस्टमा प्रविष्टिहरू थप्छ, जहाँ `add(host, menu)` ले तिनलाई थप्छ; बाकस बन्द हुँदा तिनलाई फेरि हटाइन्छ, र `withdraw()` ले त्यो योगदान फिर्ता लिन्छ।

## कुञ्जीहरू

| कुञ्जी | के गर्छ |
|---|---|
| दायाँ-क्लिक | पोइन्टरमा तयारी गर्छ, अनि मेनु त्यहीँ खोल्छ |
| Menu, Shift+F10 | `ShowContextMenu` आदेश: मेनु `context_point()` मा खोल्छ |

बाकसभित्र कुञ्जीहरू [PopupMenu](popup-menu.md) का हुन्, र दायाँ बटनले पनि छान्छ।

## यो पनि हेर्नुहोस्

- [लाइब्रेरी सन्दर्भमा `ContextMenu`](../../../reference/navml/widgets/menu/context_menu/context_menu.md#contextmenu), [`ContextMenuHost`](../../../reference/navml/widgets/menu/context_menu/context_menu.md#contextmenuhost)
- [PopupMenu](popup-menu.md), [MenuBox](menu-box.md), [Window](window.md)
- [विन्डो र मेनुहरू](../10-windows-and-menus.md)
