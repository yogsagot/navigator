<!-- source: ca7062c22550 -->
# MenuBox

एउटा खुला मेनु: प्रविष्टिहरूको फ्रेम भएको स्तम्भ, जसमध्ये एउटा चयन गरिएको हुन्छ, Turbo Vision को `TMenuBox.Draw` ले जसरी पेन्ट गर्छ त्यसरी नै पेन्ट गरिएको। [MenuBar](menu-bar.md) ले आफ्नो क्याप्सनमुनि एउटा ड्रप गर्छ र [PopupMenu](popup-menu.md) ले जहाँ पनि एउटा खोल्छ; `MenuBox` तिनीहरूले पेन्ट गर्ने कुरा हो, र यसले आफ्ना कुनै कुञ्जी लिँदैन।

!["Edit" शीर्षक भएको मेनु बाकस, दोस्रो प्रविष्टि चयन गरिएको र एउटा धमिलो](../../en/widgets/shots/menu-box.svg)

एप्लिकेसनले विरलै बाकस आफैँ बनाउँछ: यसले [SubMenu](menu-bar.md#submenu-menuitem-र-menuline) लेख्छ र पट्टी वा पपअपलाई त्यो खोल्न दिन्छ। किबोर्ड नलिने मेनु, जस्तै पूर्वावलोकन, पेन्ट गर्न सिधै एउटा बनाउनुहोस्।

## मार्कअपमा

बाकसले देखाउने कुरा `SubMenu` का प्रविष्टिहरू हुन्; बाकस आफैँ त्यसलाई खोल्नेले बनाउँछ:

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

## Python मा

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

`MenuBox.measure(menu)` *menu* का लागि बाकसले लिने `(width, height)` हो: सबैभन्दा चौडा प्रविष्टि जोड छ, यसको कुञ्जी र दुई खाली ठाउँ, दसभन्दा कहिल्यै कम होइन; एउटा प्रविष्टिका लागि एउटा पङ्क्ति र फ्रेमका लागि दुई। त्योभन्दा छोटो खोलिएको बाकस स्क्रोल हुन्छ, प्रविष्टिहरू लुकेका ठाउँमा यसको फ्रेममा `▲` र `▼` सहित।

## प्रोपर्टीहरू

| नाम | पूर्वनिर्धारित | के हो |
|---|---|---|
| `menu` | `None` | देखाइएको `SubMenu`; कन्स्ट्रक्टरको पहिलो आर्गुमेन्ट। |
| `current` | `-1` | चयन गरिएको प्रविष्टि, `entries()` भित्रको इन्डेक्स; कुनै नभए -1। |
| `title` | `""` | माथिल्लो फ्रेमको बीचमा राखिने क्याप्सन; यसलाई अटाउन बाकस चौडा हुन्छ। |
| `footer` | `""` | तल्लो फ्रेमको बीचमा राखिने क्याप्सन। |
| `behind` | `None` | कुन प्रविष्टिहरू सक्षम छन् भनी जसको दृष्टिकोणले निर्णय गर्छ, त्यो विजेट। |
| `shadow` | `True` | यसले Turbo Vision को छाया पार्छ। |

प्रविष्टि `disabled` हुँदा वा `behind` बाट कुनै कुराले यसको आदेश चलाउन नसक्दा धमिलो हुन्छ; खुला टगलमा `√` चिनो लाग्छ। स्टाइलसिटका लागि यसका पार्टहरू: `MenuBox::item` र `MenuBox::hotkey`, हरेक `:selected` र `:disabled` सहित।

## कुञ्जीहरू

कुनै पनि होइन: यसलाई खोल्ने पट्टी वा पपअपले `current` सार्छ र छान्छ। `step(delta)`, `move(delta)` र `page(delta)` तिनीहरूले यसलाई सार्ने तरिका हुन्, लाइनहरू छोड्दै।

## यो पनि हेर्नुहोस्

- [लाइब्रेरी सन्दर्भमा `MenuBox`](../../../reference/navml/widgets/menu/menu_box/menu_box.md#menubox)
- [MenuBar](menu-bar.md), [PopupMenu](popup-menu.md), [ContextMenu](context-menu.md)
- [विन्डो र मेनुहरू](../10-windows-and-menus.md)
