<!-- source: c47ab470ac06 -->
# DockLayout

किनारों से सटे चाइल्ड, और बीच में जो बचता है वह भरा हुआ। हर चाइल्ड अपने `dock` स्टाइल हिंट से बताता है कि कहाँ, और अपने `basis` से कितना मोटा। यह खुद कुछ पेंट नहीं करता; यहाँ यह एक संवाद बॉक्स में दो सूचियाँ और पाठ की दो पंक्तियाँ रखता है।

![संवाद बॉक्स जिसमें एक पंक्ति ऊपर सटी है, एक नीचे, एक सूची बाईं ओर और एक सूची बाकी जगह भरती है](../../en/widgets/shots/dock-layout.svg)

## मार्कअप में

हिंट चाइल्ड के `style:` ब्लॉक में जाते हैं। किनारे वाले चाइल्ड जिस क्रम में आते हैं, उसी क्रम में बची हुई जगह से अपनी पट्टियाँ काटते हैं, इसलिए पहला `top` सबसे ऊपर होता है और उसके बाद आने वाला `left` उसके नीचे से शुरू होता है।

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.list_viewer import ListViewer
from navml.widgets.dialog.static_text import StaticText
from navml.widgets.layout.dock_layout import DockLayout

#: A browser: folders on the left, their files filling the rest.
BrowseDialog(Dialog):
    modal_width: 50
    modal_height: 15
    title: "Browse"
    buttons: "ok"

    DockLayout:
        x: 2
        y: 2
        width: 46
        height: 8

        StaticText:
            text: "/home/user"
            style:
                dock: top
                basis: 1

        StaticText:
            text: "3 folders, 4 files"
            style:
                dock: bottom
                basis: 1

        ListViewer:
            id: folders
            items: ["bin", "docs", "src"]
            style:
                dock: left
                basis: 14

        ListViewer:
            id: files
            items: ["LICENSE", "Makefile", "README.md", "setup.cfg"]
```

## Python में

वही हिंट `merge_style` से दिए जाते हैं, एक मैपिंग या एक डिक्लेरेशन स्ट्रिंग के रूप में:

<!-- shot: 56x17 -->
```python
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.list_viewer import ListViewer
from navml.widgets.dialog.static_text import StaticText
from navml.widgets.layout.dock_layout import DockLayout


def example() -> Dialog:
    dialog = Dialog(title="Browse", buttons="ok", modal_width=50, modal_height=15)
    dock = DockLayout(parent=dialog, x=2, y=2, width=46, height=8)
    path = StaticText(parent=dock, text="/home/user")
    path.merge_style({"dock": "top", "basis": 1})
    count = StaticText(parent=dock, text="3 folders, 4 files")
    count.merge_style("dock: bottom; basis: 1")
    folders = ListViewer(parent=dock, items=["bin", "docs", "src"])
    folders.merge_style({"dock": "left", "basis": 14})
    ListViewer(parent=dock, items=["LICENSE", "Makefile", "README.md", "setup.cfg"])  # fills the rest
    return dialog
```

## हिंट, हर चाइल्ड से पढ़े गए

| हिंट | डिफ़ॉल्ट | यह क्या है |
|---|---|---|
| `dock` | `fill` | `top`, `bottom`, `left`, `right`, `fill` या `none`। |
| `basis` | `0` | अपने किनारे के सापेक्ष चाइल्ड की मोटाई: `top` और `bottom` के लिए पंक्तियाँ, `left` और `right` के लिए कॉलम। |

- हर `fill` चाइल्ड को बची हुई जगह का **एक ही** आयत मिलता है, इसलिए ऐसे कई चाइल्ड परतें बन जाते हैं, बाद वाला पहले वाले के ऊपर पेंट होता है; उन्हें हर किनारे के बाद रखा जाता है, चाहे वे चाइल्ड के बीच कहीं भी आएँ।
- `none` चाइल्ड की ज्यामिति को नहीं छूता: बाकी के ऊपर तैरती किसी चीज़ के लिए।
- छिपे हुए चाइल्ड को कोई पट्टी नहीं मिलती, और बाकी उसकी जगह ले लेते हैं।

लेआउट की अपनी कोई प्रॉपर्टी नहीं है।

## यह भी देखें

- [लाइब्रेरी संदर्भ में `DockLayout`](../../../reference/navml/widgets/layout/dock_layout/dock_layout.md#docklayout)
- [StackLayout](stack-layout.md), [HorizontalLayout](horizontal-layout.md), [VerticalLayout](vertical-layout.md), [GridLayout](grid-layout.md)
- [संवाद बॉक्स और कंट्रोल](../09-dialogs-and-controls.md#लेआउट)
