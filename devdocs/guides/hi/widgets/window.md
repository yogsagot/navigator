<!-- source: 7ab097e11283 -->
# Window

[Desktop](desktop.md) पर एक फ़्रेम वाली विंडो, जिसे उपयोगकर्ता खींच सकता है, उसका आकार बदल सकता है, ज़ूम कर सकता है और बंद कर सकता है: Turbo Vision का `TWindow`। विंडो एक-दूसरे पर चढ़ी होती हैं; सबसे ऊपर वाली सक्रिय होती है और उसके पास कीबोर्ड होता है।

!["Bookmarks" शीर्षक वाली एक विंडो, जिसमें एक सूची है](../../en/widgets/shots/window.svg)

## मार्कअप में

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

आयत एक स्थिति (state) है: खींचना, आकार बदलना और ज़ूम `x`, `y`, `width` और `height` को मान असाइन करते हैं, इसलिए उन्हें `=` से शुरुआती मान दें, बाइंडिंग कभी नहीं।

## Python में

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

विंडो को डेस्कटॉप पर खोलकर दिखाया जाता है, जो उसे एक संख्या देता है, सबसे ऊपर रखता है और उसे कीबोर्ड देता है:

```python
from navml.widgets import Desktop, Window

desktop = Desktop()
notes = desktop.open(Window(title="Notes", x=2, y=1, width=30, height=10))
notes.move_to(4, 2)       # kept on the desktop
notes.resize_to(36, 12)   # kept above min_width and min_height
notes.toggle_zoom()       # fill the desktop, or go back
notes.close()             # off the desktop; the next one is activated
```

## प्रॉपर्टी

| प्रॉपर्टी | डिफ़ॉल्ट | यह क्या है |
|---|---|---|
| `title` | `""` | ऊपरी किनारे के बीच में दिखाया जाता है। |
| `number` | `0` | Win+1 .. Win+9 और विंडो पट्टी में इसका स्थान; डेस्कटॉप इसे देता है। |
| `closable` | `True` | क्या `[■]` आइकन पेंट होता है और इसे बंद करता है। |
| `zoomable` | `True` | क्या `[↑]` आइकन पेंट होता है और शीर्षक पर डबल क्लिक ज़ूम करता है। |
| `resizable` | `True` | क्या नीचे-दायाँ कोना आकार बदलने का हैंडल है। |
| `tileable` | `True` | क्या *विंडो > टाइल* और *कैस्केड* इसे व्यवस्थित करते हैं। |
| `min_width`, `min_height` | `16`, `6` | आकार बदलने से यह कम से कम कितनी छोटी हो सकती है। |
| `zoomed` | `False` | पूरा डेस्कटॉप भर रही है; `toggle_zoom()` से टॉगल होती है, कभी बाइंड नहीं होती। |
| `first_focus` | `None` | वह कंट्रोल जिस पर कीबोर्ड जाता है जब भी यह सक्रिय होती है। |
| `local_menu` | `None` | वह मेनू जो इसके ऊपर दायाँ क्लिक या Shift+F10 खोलता है; देखें [ContextMenu](context-menu.md)। |
| `help_topic` | `""` | जब यह सक्रिय हो, तब F1 क्या दिखाता है। |

जिस विंडो के पास खोने को कुछ है, वह `must_ask()` से `True` लौटाती है और `ask_to_close()` में पूछती है; बंद करने का आइकन, Ctrl+F4, *सब बंद करें* और बाहर निकलना इन्हीं से होकर जाते हैं।

## कुंजियाँ

डेस्कटॉप की कुंजियाँ सक्रिय विंडो पर काम करती हैं:

| कुंजी | यह क्या करती है |
|---|---|
| Ctrl+F5 | आकार और स्थान: तीर कुंजियाँ हिलाती हैं, Shift+तीर आकार बदलते हैं, Enter रखती है, Esc पहले जैसा करती है |
| Alt+Z | ज़ूम करती है, या वापस जाती है |
| F9, Shift+F9 | अगली या पिछली विंडो |
| Ctrl+F4 | बंद करती है |
| Alt+0 | विंडो सूची ([WindowManagerDialog](window-manager-dialog.md)) |
| Alt+Shift+F1 .. F9 | उस संख्या वाली विंडो |

शीर्षक पर खींचने से यह हिलती है, हैंडल पर खींचने से इसका आकार बदलता है, `[■]` पर क्लिक इसे बंद करता है।

## यह भी देखें

- [लाइब्रेरी संदर्भ में `Window`](../../../reference/navml/widgets/window/window.md#window)
- [Desktop](desktop.md), [WindowStrip](window-strip.md), [WindowManagerDialog](window-manager-dialog.md)
- [विंडो और मेनू](../10-windows-and-menus.md)
