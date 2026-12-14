<!-- source: 2dc25dfcc489 -->
# PopupMenu

अपने-आप में, कहीं भी खोला गया मेनू बॉक्स, जो चुनी गई प्रविष्टि का उत्तर देता है: Turbo Vision का `TMenuPopup`, जिसे DOS Navigator पैनल के ऊपर ड्राइव अक्षर देने के लिए चलाता था। यह संवाद बॉक्स की तरह चलता है: `execute()` चुना गया `MenuItem` लौटाता है, या Esc पर None।

![पॉपअप जिसका शीर्षक "Go to" है, बगल में उसका Recent सबमेनू खुला](../../en/widgets/shots/popup-menu.svg)

इसकी प्रविष्टियों को किसी कमांड की ज़रूरत नहीं: पॉपअप आइटम का उत्तर देता है, और कॉल करने वाला उस पर कार्रवाई करता है। जो आइटम किसी कमांड का नाम लेता है, वह तब तक धूसर रहता है जब तक कुछ उसे चला न सके।

## मार्कअप में

प्रविष्टियाँ एक `SubMenu` हैं, किसी भी मेनू की तरह घोषित; पॉपअप Python से बनाया और चलाया जाता है:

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

## Python में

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

इसे उस टास्क से चलाएँ जिसे हैंडलर शुरू करता है, हैंडलर के भीतर कभी await न करें, और उत्तर पढ़ें:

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

## प्रॉपर्टी

सब कंस्ट्रक्टर के हैं: `PopupMenu(menu, x, y, *, ...)`।

| आर्ग्युमेंट | डिफ़ॉल्ट | यह क्या है |
|---|---|---|
| `menu` | एक खाली `SubMenu` | प्रविष्टियाँ। |
| `x`, `y` | `0`, `0` | स्क्रीन पर बॉक्स का ऊपरी बायाँ कोना; न समाने पर वापस स्क्रीन पर ले आया जाता है। |
| `current` | `-1` | खुलते समय चुनी हुई प्रविष्टि; पहली चुनी जा सकने वाली के लिए -1। |
| `title`, `footer` | `""` | बॉक्स के ऊपरी और निचले फ़्रेम में कैप्शन। |
| `behind` | `None` | वह विजेट जिसके दृष्टिकोण से तय होता है कि प्रविष्टि की कमांड सक्षम है या नहीं। |
| `keys` | `()` | वे कुंजियाँ जो चुनी हुई प्रविष्टि पर बॉक्स बंद करती हैं; `pressed` बताता है कौन-सी, `selected` कहाँ। |
| `buttons` | `("left",)` | माउस के वे बटन जो चुनते हैं; संदर्भ मेनू `"right"` जोड़ता है। |
| `submenu` | `None` | `(index, current)`: पहले बॉक्स का एक सबमेनू जो तुरंत खुले, और उसकी चुनी जाने वाली प्रविष्टि। |
| `hints` | `()` | इसके खुले रहते कुंजी पट्टी क्या कहती है, `(label, caption)` जोड़ों के रूप में। |
| `help_topic` | `""` | जब चुनी हुई प्रविष्टि किसी विषय का नाम नहीं लेती, तब F1 क्या दिखाता है। |

बंद होने के बाद `selected` उस प्रविष्टि का इंडेक्स है जो चुनी हुई थी और `pressed` `keys` की वह कुंजी जिसने इसे बंद किया, या None। स्क्रीन से ऊँचा बॉक्स स्क्रीन तक काट दिया जाता है और स्क्रॉल होता है।

## कुंजियाँ

| कुंजी | यह क्या करती है |
|---|---|
| Up, Down, Home, End | चलें, विभाजक छोड़ते हुए और छोर से घूमकर |
| PgUp, PgDn | बॉक्स की ऊँचाई भर, जब वह स्क्रॉल होता है |
| Enter, चिह्नित अक्षर | चुनें; सबमेनू अपनी प्रविष्टि के बगल में खुलता है |
| Right, Left | चुना हुआ सबमेनू खोलें; सबसे ऊपर का बॉक्स बंद करें |
| Esc | सबसे ऊपर का बॉक्स बंद करें; अंतिम बॉक्स None उत्तर देता है |
| F1 | सहायता: चुनी हुई प्रविष्टि का `help_topic` |

क्लिक उसे चुनता है जिस पर बटन छोड़ा जाता है; हर बॉक्स के बाहर दबाने से पॉपअप बंद हो जाता है।

## यह भी देखें

- [लाइब्रेरी संदर्भ में `PopupMenu`](../../../reference/navml/widgets/menu/popup_menu/popup_menu.md#popupmenu)
- [MenuBox](menu-box.md), [ContextMenu](context-menu.md), [MenuBar](menu-bar.md)
- [विंडो और मेनू](../10-windows-and-menus.md)
