<!-- source: 4d80a046ef86 -->
# WindowList

पङ्क्तिहरू विन्डोहरू भएको सूची: DOS Navigator को `TWindowList`, [विन्डो व्यवस्थापक](window-manager-dialog.md) भित्रको सूची। हरेक पङ्क्ति विन्डोको नम्बर र यसको `list_name()` हो; कर्सर काम गर्नुपर्ने विन्डोमा हुन्छ, त्यसैले मेल खाने कुनै समानान्तर सूची राखिँदैन।

![संवाद बाकसमा तीनवटा विन्डोको सूची, हरेक आफ्नो नम्बरसहित](../../en/widgets/shots/window-list.svg)

## मार्कअपमा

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

सूची Python बाट भरिन्छ: `dialog.windows.show(desktop.windows())`।

## Python मा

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

`show(windows)` ले तिनलाई सूचीमा राख्छ, हरेक नयाँ विन्डोसँग एक पटक मात्र यसको `list_name()` सोधेर; नाम खाली भएको विन्डो छोडिन्छ। `selected` भनेको कर्सरमुनिको विन्डो हो।

## प्रोपर्टीहरू

`WindowList` एउटा [ListViewer](list-viewer.md) हो; यसका `items` विन्डोहरू हुन्।

| प्रोपर्टी | पूर्वनिर्धारित | के हो |
|---|---|---|
| `items` | `[]` | सूचीमा भएका विन्डोहरू; `show()` मार्फत सेट गरिन्छ। |
| `cursor` | `0` | कर्सर भएको पङ्क्ति। |
| `selected` | | कर्सरमुनिको विन्डो, वा None। |

## इभेन्ट र कुञ्जीहरू

| कुञ्जी | के गर्छ |
|---|---|
| Up, Down, PgUp, PgDn, Home, End | कर्सर सार्छ |
| Enter, डबल-क्लिक | `ChosenEvent` emit गर्छ, जसको `node` त्यो विन्डो हो |
| 1 .. 9 | त्यो नम्बरको विन्डो सीधै छान्छ |

## यो पनि हेर्नुहोस्

- [लाइब्रेरी सन्दर्भमा `WindowList`](../../../reference/navml/widgets/window_list/window_list.md#windowlist)
- [WindowManagerDialog](window-manager-dialog.md), [ListViewer](list-viewer.md), [Window](window.md)
- [विन्डो र मेनुहरू](../10-windows-and-menus.md)
