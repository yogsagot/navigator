<!-- source: 150e2eb92d86 -->
# Spacer

खाली जगह: एक विजेट जो अपने क्षेत्र को अपनी पृष्ठभूमि से भरता है और कुछ नहीं। लेआउट में यह बची हुई जगह ले लेता है और अपने पड़ोसियों को एक-दूसरे से दूर धकेलता है। यहाँ यह बटनों की पंक्ति में *Help* को बाईं ओर और *OK* व *Cancel* को दाईं ओर रखता है।

![संवाद बॉक्स जिसके बटन अलग-अलग खड़े हैं: Help बाईं ओर, OK और Cancel दाईं ओर](../../en/widgets/shots/spacer.svg)

## मार्कअप में

बटन अपनी चौड़ाई (`basis`) माँगते हैं और बाकी जगह में कोई हिस्सा नहीं (`grow: 0`); स्पेसर कुछ नहीं कहता, इसलिए वह बढ़ता है।

```nml
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.static_text import StaticText
from navml.widgets.layout.horizontal_layout import HorizontalLayout
from navml.widgets.spacer import Spacer

#: Buttons of its own, apart.
SaveDialog(Dialog):
    modal_width: 50
    modal_height: 8
    title: "Save"
    buttons: "none"

    StaticText:
        x: 2
        y: 2
        width: 46
        text: "Save the changes to readme.txt?"

    HorizontalLayout:
        x: 2
        y: 4
        width: 46
        height: 2
        spacing: 1

        Button:
            text: "~H~elp"
            style:
                basis: 10
                grow: 0
        Spacer:
        Button:
            text: "~O~K"
            default: True
            style:
                basis: 10
                grow: 0
        Button:
            text: "~C~ancel"
            style:
                basis: 10
                grow: 0
```

## Python में

<!-- shot: 56x10 -->
```python
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.static_text import StaticText
from navml.widgets.layout.horizontal_layout import HorizontalLayout
from navml.widgets.spacer import Spacer


def example() -> Dialog:
    dialog = Dialog(title="Save", buttons="none", modal_width=50, modal_height=8)
    StaticText(parent=dialog, x=2, y=2, width=46, text="Save the changes to readme.txt?")
    row = HorizontalLayout(parent=dialog, x=2, y=4, width=46, height=2, spacing=1)
    for caption in ("~H~elp", None, "~O~K", "~C~ancel"):
        if caption is None:
            Spacer(parent=row)                       # grows: the room between
        else:
            button = Button(caption, parent=row, default=caption == "~O~K")
            button.merge_style({"basis": 10, "grow": 0})
    return dialog
```

## प्रॉपर्टी

इसकी अपनी कोई नहीं। यह अपनी निर्धारित स्टाइल की पृष्ठभूमि में पेंट होता है, इसलिए स्टाइलशीट का कोई नियम या `inline_style` इसे रंग दे सकता है; लेआउट में यह वे `basis` और `grow` हिंट लेता है जो कोई भी चाइल्ड लेता है (`grow` 1 होता है, जब तक यह कुछ और न कहे)।

`Spacer` केवल Python में लिखा गया है: `render` वाली एक साधारण `Widget` सबक्लास, बिना मार्कअप आधे भाग के। यह ऐसे कंपोनेंट का सबसे छोटा उदाहरण है जो केवल Python है।

## यह भी देखें

- [लाइब्रेरी संदर्भ में `Spacer`](../../../reference/navml/widgets/spacer/spacer.md#spacer)
- [HorizontalLayout](horizontal-layout.md), [VerticalLayout](vertical-layout.md), [ButtonRow](button-row.md)
- [कंपोनेंट](../08-components.md)
