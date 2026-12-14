<!-- source: 5b7e60cc24ee -->
# ListViewer

कर्सर वाली स्क्रॉल होने वाली सूची, अपने ही फ़्रेम के भीतर: Turbo Vision का `TListViewer`। यह अपनी पंक्तियाँ स्वयं पेंट करती है, इसलिए पंक्ति कोई भी मान हो सकती है, विजेट कभी नहीं; सूची अपनी पंक्तियों से लंबी होते ही दाएँ फ़्रेम पर स्क्रॉल बार दिखाई देता है। [TreeView](tree-view.md), [FileList](file-list.md) और [HistoryList](history-list.md) इसी तरह की सूचियाँ हैं।

![संवाद बॉक्स में रंग योजनाओं की सूची, कर्सर "nord" पर](../../en/widgets/shots/list-viewer.svg)

## मार्कअप में

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.label import Label
from navml.widgets.dialog.list_viewer import ListViewer

#: Pick a colour scheme.
SchemeDialog(Dialog):
    modal_width: 36
    modal_height: 14
    title: "Colour scheme"

    Label:
        x: 2
        y: 2
        width: 20
        text: "~S~chemes"
        link: schemes

    ListViewer:
        id: schemes
        framed: False
        x: 3
        y: 3
        height: 6
        anchors:
            right: 3
        items: ["default", "dark", "norton", "nord", "gruvbox", "paper", "phosphor", "sepia"]
```

संवाद बॉक्स में सूची अपने फ़्रेम के बिना (`framed: False`) होती है, जैसे DOS Navigator में थी: संवाद बॉक्स का फ़्रेम काफ़ी है, और स्क्रॉल बार अंतिम कॉलम ले लेता है। `items` और `cursor` को शुरुआती मान दिया जाता है, कभी बाइंड नहीं किया जाता: सूची कर्सर स्वयं चलाती है, और बदला हुआ माने जाने के लिए सूची को जगह पर बदला नहीं, बदल कर नई दी जाती है (`schemes.items = [*schemes.items, "ember"]`)।

## Python में

<!-- shot: 42x16 -->
```python
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.label import Label
from navml.widgets.dialog.list_viewer import ListViewer

SCHEMES = ["default", "dark", "norton", "nord", "gruvbox", "paper", "phosphor", "sepia"]


def example() -> Dialog:
    dialog = Dialog(title="Colour scheme", modal_width=36, modal_height=14)
    schemes = ListViewer(parent=dialog, x=3, y=3, width=30, height=6, framed=False, items=SCHEMES, cursor=3)
    Label(parent=dialog, x=2, y=2, width=20, text="~S~chemes", link=schemes)
    schemes.focus()
    return dialog
```

`selected` कर्सर के नीचे का आइटम है (`schemes.selected == "nord"`), या खाली सूची में `None`।

पंक्ति क्या कहती है, फ़्रेम के कैप्शन और Enter का अर्थ ओवरराइड करने वाले मेथड हैं:

```python
from typing import Any

from navml.widgets.dialog.list_viewer import ListViewer


class SchemeList(ListViewer):
    def row_text(self, index: int, item: Any) -> str:
        return f" {index + 1}. {item}"       # str(item) by default

    def title_text(self) -> str:
        return "Schemes"                     # written into the top frame

    def footer_text(self) -> str:
        return f"{len(self.items)} schemes"  # written into the bottom frame

    async def choose(self) -> bool:
        """Enter, or a double click on a row: close the dialog with it."""
        self.parent.close(self.selected)
        return True
```

## प्रॉपर्टी

| प्रॉपर्टी | डिफ़ॉल्ट | यह क्या है |
|---|---|---|
| `items` | `[]` | जो सूचीबद्ध है। शुरुआती मान दिया जाता है, कभी बाइंड नहीं; बदलने के लिए इसे नई सूची से बदलें। |
| `cursor` | `0` | वह पंक्ति जिस पर कर्सर है। शुरुआती मान दिया जाता है, कभी बाइंड नहीं। |
| `scroll` | `0` | दिखाई गई पहली पंक्ति; यह अपने-आप कर्सर के पीछे चलती है। |
| `header` | `0` | ऊपरी फ़्रेम के नीचे रखी गई पंक्तियाँ, कॉलम शीर्षकों के लिए। |
| `framed` | `True` | क्या सूची अपना फ़्रेम बनाती है; बंद होने पर स्क्रॉल बार अंतिम कॉलम ले लेता है। |
| `tooltips` | `[]` | हर आइटम का एक टूलटिप, आइटमों के क्रम में। |
| `page_keys` | `True` | क्या PgUp और PgDn सूची को पेज-दर-पेज चलाते हैं; बंद होने पर वे बाहर की ओर (किसी टैब व्यू तक) आगे जाते हैं। |
| `error` | `None` | पंक्तियों की जगह दिखाया जाने वाला संदेश। |

कर्सर वाली पंक्ति तभी दिखती है जब कीबोर्ड सूची के पास हो।

## कुंजियाँ

| कुंजी | यह क्या करती है |
|---|---|
| Up, Down | पिछली या अगली पंक्ति |
| PgUp, PgDn | एक पेज ऊपर या नीचे |
| Home, End | पहली या अंतिम पंक्ति |
| Enter | `choose()`: कुछ नहीं, जब तक कोई सबक्लास न कहे |

क्लिक कर्सर को ले जाता है और दबाया हुआ बटन उसे खींचता है, किनारों के पार स्क्रॉल करते हुए; डबल क्लिक `choose()` है; माउस व्हील तीन पंक्तियाँ स्क्रॉल करता है।

## यह भी देखें

- [लाइब्रेरी संदर्भ में `ListViewer`](../../../reference/navml/widgets/dialog/list_viewer/list_viewer.md#listviewer)
- [TreeView](tree-view.md), [FileList](file-list.md), [HistoryList](history-list.md), [ScrollBar](scroll-bar.md)
- [संवाद बॉक्स और कंट्रोल](../09-dialogs-and-controls.md)
