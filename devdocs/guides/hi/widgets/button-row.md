<!-- source: ae6b7e0dd26f -->
# ButtonRow

संवाद बॉक्स के अपने बटनों की पंक्ति: हर बटन की चौड़ाई एक जैसी, दो सेल की दूरी पर, बीच में रखे गए। यह एक [HorizontalLayout](horizontal-layout.md) है, जो वे बटन रखता है जिन्हें संवाद बॉक्स को अन्यथा हाथ से रखना पड़ता।

![संवाद बॉक्स जिसमें उसके अपने तीन बटनों की पंक्ति है: Replace, Skip और Cancel](../../en/widgets/shots/button-row.svg)

## मार्कअप में

```nml
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.button_row import ButtonRow
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.static_text import StaticText

#: Ask what to do with a file that is already there.
OverwriteDialog(Dialog):
    modal_width: 50
    modal_height: 8
    title: "Copy"
    buttons: "none"
    buttons_row: (replace, skip, abandon)

    StaticText:
        x: 2
        y: 2
        anchors:
            right: 2
        text: "readme.txt is already there."

    ButtonRow:
        anchors:
            left: 0
            right: 0
            bottom: 2
        Button:
            id: replace
            text: "~R~eplace"
            default: True
            on_click: root.close("replace")
        Button:
            id: skip
            text: "~S~kip"
            on_click: root.close("skip")
        Button:
            id: abandon
            text: "Cancel"
            on_click: root.close(None)
```

`buttons: "none"` संवाद बॉक्स के अपने OK और Cancel हटा देता है; `buttons_row` उनकी जगह इन्हें सूचीबद्ध करता है, ताकि ये टैब क्रम में सबसे अंत में आएँ, जैसे संवाद बॉक्स के अपने बटन आते।

## Python में

<!-- shot: 56x10 -->
```python
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.button_row import ButtonRow
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.static_text import StaticText


def example() -> Dialog:
    dialog = Dialog(title="Copy", buttons="none", modal_width=50, modal_height=8)
    StaticText(parent=dialog, x=2, y=2, width=46, text="readme.txt is already there.")
    row = ButtonRow(parent=dialog, x=0, y=4, width=50)
    Button("~R~eplace", parent=row, default=True)
    Button("~S~kip", parent=row)
    Button("Cancel", parent=row)
    return dialog
```

## प्रॉपर्टी

| प्रॉपर्टी | डिफ़ॉल्ट | यह क्या है |
|---|---|---|
| `button_width` | `11` | हर बटन को मिलने वाले सेल (नौ सतह और चिह्नों के, एक छाया का, एक खाली जगह का); `0` हर बटन को उसके कैप्शन के अनुसार आकार देता है। |
| `spacing` | `2` | दो बटनों के बीच के सेल। |
| `justify` | `"center"` | पंक्ति कहाँ खड़ी होती है; कुछ भी नहीं बढ़ता, इसलिए बटन बीच में ही रहते हैं। |

जब तक पंक्ति कुछ और न कहे, वह दो पंक्तियाँ ऊँची होती है। किसी चाइल्ड के `style:` में उसका अपना `basis` (और `grow`) `button_width` पर भारी पड़ता है, और छिपा हुआ बटन अपना स्थान छोड़ देता है ताकि बाकी बीच में रहें।

## यह भी देखें

- [लाइब्रेरी संदर्भ में `ButtonRow`](../../../reference/navml/widgets/dialog/button_row/button_row.md#buttonrow)
- [Button](button.md), [Dialog](dialog.md), [HorizontalLayout](horizontal-layout.md)
- [संवाद बॉक्स और कंट्रोल](../09-dialogs-and-controls.md)
