<!-- source: 2dc25dfcc489 -->
# PopupMenu

आफैँ, जहाँ पनि खोलिने मेनु बाकस, जसले छानिएको प्रविष्टिसहित जवाफ दिन्छ: Turbo Vision को `TMenuPopup`, जुन DOS Navigator ले प्यानलमाथि ड्राइभ अक्षरहरू प्रस्ताव गर्न चलाउँथ्यो। यो संवाद बाकसजस्तै चल्छ: `execute()` ले छानिएको `MenuItem`, वा Esc का लागि None फर्काउँछ।

![Recent सबमेनु छेउमा खुला भएको "Go to" शीर्षकको पपअप](../../en/widgets/shots/popup-menu.svg)

यसका प्रविष्टिहरूलाई कुनै आदेश चाहिँदैन: पपअपले वस्तुसहित जवाफ दिन्छ, र कल गर्नेले त्यसमाथि काम गर्छ। आदेशको नाम दिने वस्तु भने त्यसलाई कुनै कुराले चलाउन नसकेसम्म धमिलो रहन्छ।

## मार्कअपमा

प्रविष्टिहरू एउटा `SubMenu` हुन्, अरू जुनसुकै मेनुजस्तै घोषणा गरिएको; पपअप Python बाट बनाइन्छ र चलाइन्छ:

```nml
from navml.widgets.menu.menu_item import MenuItem
from navml.widgets.menu.menu_line import MenuLine
from navml.widgets.menu.sub_menu import SubMenu

#: Where Go to can take a panel.
GoToMenu(SubMenu):
    text: "Go to"
    footer: "Ins add"
    MenuItem: text='~1~ /home/user'
    MenuItem: text='~2~ /etc'
    MenuItem: text='~3~ /var/log'
    MenuLine:
    SubMenu: text='~R~ecent'
        id: recent
        MenuItem: text='/srv/backup'
        MenuItem: text='/tmp'
```

## Python मा

<!-- shot: 50x12 -->
```python
from navml.widgets.menu.popup_menu import PopupMenu
from navml.widgets.menu.sub_menu import SubMenu


def example() -> PopupMenu:
    menu = SubMenu()
    for key, path in enumerate(("/home/user", "/etc", "/var/log"), 1):
        menu.add_item(f"~{key}~ {path}")
    menu.add_line()
    recent = menu.add_submenu("~R~ecent")
    recent.add_item("/srv/backup")
    recent.add_item("/tmp")
    # The box's corner at 4, 1; Recent (entry 4) opened, its first entry selected.
    return PopupMenu(menu, 4, 1, title="Go to", submenu=(4, 0))
```

यसलाई ह्यान्डलरले सुरु गर्ने टास्कबाट चलाउनुहोस्, ह्यान्डलरभित्र कहिल्यै await नगरी, र जवाफ पढ्नुहोस्:

```python
from navml.widgets.menu.popup_menu import PopupMenu


async def go_to(app, menu, panel) -> None:
    popup = PopupMenu(menu, 4, 1, title="Go to", keys=("insert",))
    chosen = await popup.execute(app)
    if popup.pressed == "insert":
        ...                                    # Ins closed it on popup.selected
    elif chosen is not None:
        panel.path = chosen.text.split(" ", 1)[-1]
```

## प्रोपर्टीहरू

सबै कन्स्ट्रक्टरकै हुन्: `PopupMenu(menu, x, y, *, ...)`।

| आर्गुमेन्ट | पूर्वनिर्धारित | के हो |
|---|---|---|
| `menu` | खाली `SubMenu` | प्रविष्टिहरू। |
| `x`, `y` | `0`, `0` | स्क्रिनमा बाकसको माथिल्लो-बायाँ कुना; नअटाउने भए स्क्रिनभित्रै फर्काइन्छ। |
| `current` | `-1` | खुल्दा चयन गरिने प्रविष्टि; -1 भए चयन हुन सक्ने पहिलो। |
| `title`, `footer` | `""` | बाकसको माथिल्लो र तल्लो फ्रेममा क्याप्सनहरू। |
| `behind` | `None` | प्रविष्टिको आदेश सक्षम छ कि छैन भनी जसको दृष्टिकोणले निर्णय गर्छ, त्यो विजेट। |
| `keys` | `()` | चयन गरिएको प्रविष्टिमा बाकस बन्द गर्ने कुञ्जीहरू; `pressed` ले कुन भन्छ, `selected` ले कहाँ। |
| `buttons` | `("left",)` | छान्ने माउस बटनहरू; सन्दर्भ मेनुले `"right"` थप्छ। |
| `submenu` | `None` | `(index, current)`: पहिलो बाकसको तुरुन्तै खोलिने सबमेनु, र चयन गरिने यसको प्रविष्टि। |
| `hints` | `()` | यो खुला रहँदा कुञ्जी पट्टीले भन्ने कुरा, `(label, caption)` जोडीहरूका रूपमा। |
| `help_topic` | `""` | चयन गरिएको प्रविष्टिले कुनै विषयको नाम नदिँदा F1 ले देखाउने कुरा। |

बन्द भएपछि, `selected` चयन गरिएको प्रविष्टिको इन्डेक्स हो र `pressed` चाहिँ `keys` मध्ये यसलाई बन्द गर्ने कुञ्जी, वा None। स्क्रिनभन्दा अग्लो बाकस स्क्रिनसम्म काटिन्छ र स्क्रोल हुन्छ।

## कुञ्जीहरू

| कुञ्जी | के गर्छ |
|---|---|
| Up, Down, Home, End | सर्छ, लाइनहरू छोड्दै र घुमेर फेरि सुरुमा पुग्दै |
| PgUp, PgDn | बाकस स्क्रोल हुँदा, यसको उचाइ बराबर |
| Enter, चिन्ह लगाइएको अक्षर | छान्छ; सबमेनु आफ्नो प्रविष्टिको छेउमा खुल्छ |
| Right, Left | चयन गरिएको सबमेनु खोल्छ; माथिल्लो बाकस बन्द गर्छ |
| Esc | माथिल्लो बाकस बन्द गर्छ; अन्तिमले None जवाफ दिन्छ |
| F1 | मद्दत: चयन गरिएको प्रविष्टिको `help_topic` |

क्लिकले जुन कुरामाथि छोडिन्छ त्यो छान्छ; हरेक बाकसभन्दा बाहिरको थिचाइले पपअप बन्द गर्छ।

## यो पनि हेर्नुहोस्

- [लाइब्रेरी सन्दर्भमा `PopupMenu`](../../../reference/navml/widgets/menu/popup_menu/popup_menu.md#popupmenu)
- [MenuBox](menu-box.md), [ContextMenu](context-menu.md), [MenuBar](menu-bar.md)
- [विन्डो र मेनुहरू](../10-windows-and-menus.md)
