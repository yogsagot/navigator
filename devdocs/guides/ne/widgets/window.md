<!-- source: 7ab097e11283 -->
# Window

[Desktop](desktop.md) माथिको फ्रेम भएको विन्डो, जसलाई प्रयोगकर्ताले तान्न, आकार बदल्न, ठूलो गर्न र बन्द गर्न सक्छ: Turbo Vision को `TWindow`। विन्डोहरू एकअर्कामाथि खप्टिन्छन्; सबैभन्दा माथिको सक्रिय हुन्छ र किबोर्ड त्यसैसँग हुन्छ।

!["Bookmarks" शीर्षक भएको, सूची राखेको विन्डो](../../en/widgets/shots/window.svg)

## मार्कअपमा

```nml
from navml.commands import CloseWindow
from navml.widgets.dialog.list_viewer import ListViewer
from navml.widgets.window import Window

#: A list of bookmarks, in a window of its own.
BookmarkWindow(Window):
    title: "Bookmarks"
    help_topic: "bookmarks.md"
    x = 10
    y = 3
    width = 40
    height = 12
    min_width: 24
    first_focus: list

    keys:
        escape: CloseWindow

    ListViewer:
        id: list
        framed: False
        anchors:
            fill: 1
```

आयत अवस्था (state) हो: तान्दा, आकार बदल्दा र ठूलो गर्दा `x`, `y`, `width` र `height` मा मान दिइन्छ, त्यसैले तिनलाई बाइन्डिङ होइन, `=` ले सुरुका मान दिनुहोस्।

## Python मा

<!-- shot: 50x12 -->
```python
from navml.widgets.dialog.list_viewer import ListViewer
from navml.widgets.window import Window


def example() -> Window:
    window = Window(title="Bookmarks", x=5, y=1, width=40, height=10, min_width=24)
    places = ListViewer(parent=window, framed=False)
    places.pin_edges(left=1, right=1, top=1, bottom=1)   # markup's `anchors: fill: 1`
    places.items = ["/home/user", "/etc", "/var/log", "/srv/backup", "/tmp"]
    window.first_focus = places
    return window
```

विन्डो डेस्कटपमा खोलेर देखाइन्छ, जसले यसलाई नम्बर दिन्छ, सबैभन्दा माथि राख्छ र किबोर्ड दिन्छ:

```python
from navml.widgets import Desktop, Window

desktop = Desktop()
notes = desktop.open(Window(title="Notes", x=2, y=1, width=30, height=10))
notes.move_to(4, 2)       # kept on the desktop
notes.resize_to(36, 12)   # kept above min_width and min_height
notes.toggle_zoom()       # fill the desktop, or go back
notes.close()             # off the desktop; the next one is activated
```

## प्रोपर्टीहरू

| प्रोपर्टी | पूर्वनिर्धारित | के हो |
|---|---|---|
| `title` | `""` | माथिल्लो किनारामा बीचमा देखाइन्छ। |
| `number` | `0` | Win+1 .. Win+9 र विन्डो पट्टीमा यसको स्थान; डेस्कटपले दिन्छ। |
| `closable` | `True` | `[■]` आइकन पेन्ट हुन्छ र यसलाई बन्द गर्छ कि गर्दैन। |
| `zoomable` | `True` | `[↑]` आइकन पेन्ट हुन्छ र शीर्षकमा डबल-क्लिकले ठूलो गर्छ कि गर्दैन। |
| `resizable` | `True` | तल-दायाँ कुना आकार बदल्ने ग्रिप हो कि होइन। |
| `tileable` | `True` | *विन्डो > छेउछेउ* र *खुड्किलो* ले यसलाई मिलाउँछन् कि मिलाउँदैनन्। |
| `min_width`, `min_height` | `16`, `6` | आकार बदल्दा यो बन्न सक्ने सबैभन्दा सानो आकार। |
| `zoomed` | `False` | पूरै डेस्कटप भर्ने; `toggle_zoom()` ले टगल गर्छ, कहिल्यै बाइन्ड गरिँदैन। |
| `first_focus` | `None` | यो सक्रिय हुँदा हरेक पटक किबोर्ड जाने कन्ट्रोल। |
| `local_menu` | `None` | यसमाथि दायाँ-क्लिक वा Shift+F10 ले खोल्ने मेनु; [ContextMenu](context-menu.md) हेर्नुहोस्। |
| `help_topic` | `""` | यो सक्रिय हुँदा F1 ले के देखाउँछ। |

हराउन सक्ने केही भएको विन्डोले `must_ask()` बाट `True` फर्काउँछ र `ask_to_close()` मा सोध्छ; बन्द गर्ने आइकन, Ctrl+F4, *सबै बन्द* र बाहिरिनु यिनै मार्फत जान्छन्।

## कुञ्जीहरू

डेस्कटपका कुञ्जीहरूले सक्रिय विन्डोमा काम गर्छन्:

| कुञ्जी | के गर्छ |
|---|---|
| Ctrl+F5 | आकार र स्थान: एरोले सार्छन्, Shift+एरोले आकार बदल्छन्, Enter ले राख्छ, Esc ले पूर्ववत् गर्छ |
| Alt+Z | ठूलो गर्छ, वा फिर्ता जान्छ |
| F9, Shift+F9 | अर्को वा अघिल्लो विन्डो |
| Ctrl+F4 | बन्द गर्छ |
| Alt+0 | विन्डोहरूको सूची ([WindowManagerDialog](window-manager-dialog.md)) |
| Alt+Shift+F1 .. F9 | त्यो नम्बरको विन्डो |

शीर्षकमा तान्दा यो सर्छ, ग्रिपमा तान्दा आकार बदलिन्छ, `[■]` मा क्लिक गर्दा बन्द हुन्छ।

## यो पनि हेर्नुहोस्

- [लाइब्रेरी सन्दर्भमा `Window`](../../../reference/navml/widgets/window/window.md#window)
- [Desktop](desktop.md), [WindowStrip](window-strip.md), [WindowManagerDialog](window-manager-dialog.md)
- [विन्डो र मेनुहरू](../10-windows-and-menus.md)
