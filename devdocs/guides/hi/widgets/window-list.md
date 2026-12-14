<!-- source: 4d80a046ef86 -->
# WindowList

एक सूची जिसकी पंक्तियाँ विंडो हैं: DOS Navigator का `TWindowList`, [विंडो प्रबंधक](window-manager-dialog.md) के भीतर की सूची। हर पंक्ति विंडो की संख्या और उसका `list_name()` है; कर्सर उस विंडो पर होता है जिस पर काम करना है, इसलिए साथ-साथ कोई समानांतर सूची नहीं रखी जाती।

![एक संवाद बॉक्स में तीन विंडो की सूची, हर एक अपनी संख्या के साथ](../../en/widgets/shots/window-list.svg)

## मार्कअप में

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.window_list import WindowList

#: Pick one of the open windows.
PickWindowDialog(Dialog):
    modal_width: 40
    modal_height: 12
    title: "Go to window"

    WindowList:
        id: windows
        x: 2
        y: 2
        height: 5
        anchors:
            right: 2
        on_chosen: root.close(event.node)
```

सूची Python से भरी जाती है: `dialog.windows.show(desktop.windows())`।

## Python में

<!-- shot: 46x14 -->
```python
from navml.widgets import Desktop, Window
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.window_list import WindowList


def example() -> Dialog:
    desktop = Desktop(width=80, height=23)
    for title in ("Notes", "Log", "Bookmarks"):
        desktop.open(Window(title=title, width=30, height=8))
    dialog = Dialog(title="Go to window", modal_width=40, modal_height=12)
    windows = WindowList(parent=dialog, x=2, y=2, width=36, height=5)
    windows.show(list(reversed(desktop.windows())))   # top first
    return dialog
```

`show(windows)` उन्हें सूचीबद्ध करता है, हर नई विंडो से एक बार उसका `list_name()` पूछकर; जिस विंडो का नाम ख़ाली हो, वह छोड़ दी जाती है। `selected` कर्सर के नीचे वाली विंडो है।

## प्रॉपर्टी

`WindowList` एक [ListViewer](list-viewer.md) है; इसके `items` विंडो हैं।

| प्रॉपर्टी | डिफ़ॉल्ट | यह क्या है |
|---|---|---|
| `items` | `[]` | सूचीबद्ध विंडो; `show()` से सेट की जाती हैं। |
| `cursor` | `0` | वह पंक्ति जिस पर कर्सर है। |
| `selected` | | कर्सर के नीचे वाली विंडो, या None। |

## इवेंट और कुंजियाँ

| कुंजी | यह क्या करती है |
|---|---|
| Up, Down, PgUp, PgDn, Home, End | कर्सर चलाती है |
| Enter, डबल क्लिक | `ChosenEvent` भेजती है, जिसका `node` विंडो है |
| 1 .. 9 | उस संख्या वाली विंडो सीधे चुनती है |

## यह भी देखें

- [लाइब्रेरी संदर्भ में `WindowList`](../../../reference/navml/widgets/window_list/window_list.md#windowlist)
- [WindowManagerDialog](window-manager-dialog.md), [ListViewer](list-viewer.md), [Window](window.md)
- [विंडो और मेनू](../10-windows-and-menus.md)
