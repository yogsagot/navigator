<!-- source: ae6b7e0dd26f -->
# ButtonRow

संवाद बाकसको आफ्नै बटन पङ्क्ति: हरेक बटन एउटै चौडाइको, दुई सेलको दूरीमा, बीचमा मिलाइएको। एउटा [HorizontalLayout](horizontal-layout.md), जसले संवाद बाकसले अन्यथा हातैले राख्नुपर्ने बटनहरू राखिदिन्छ।

![आफ्नै तीन बटनको पङ्क्ति भएको संवाद बाकस: Replace, Skip र Cancel](../../en/widgets/shots/button-row.svg)

## मार्कअपमा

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

`buttons: "none"` ले संवाद बाकसका आफ्नै OK र Cancel हटाउँछ; बरु `buttons_row` ले यिनलाई सूचीबद्ध गर्छ, त्यसैले संवाद बाकसका आफ्नै बटनहरू जस्तै यी ट्याब क्रममा अन्तिममा आउँछन्।

## Python मा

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

## प्रोपर्टीहरू

| प्रोपर्टी | पूर्वनिर्धारित | के हो |
|---|---|---|
| `button_width` | `11` | हरेक बटनले पाउने सेलहरू (नौ अनुहार र चिन्हका, एउटा छायाँको, एउटा खाली ठाउँको); `0` ले हरेकलाई त्यसको क्याप्सनअनुसार आकार दिन्छ। |
| `spacing` | `2` | दुई बटनबीचका सेलहरू। |
| `justify` | `"center"` | पङ्क्ति कहाँ उभिन्छ; केही पनि बढ्दैन, त्यसैले बटनहरू बीचमै रहन्छन्। |

पङ्क्तिले अर्को कुरा नभनेसम्म यो दुई पङ्क्ति अग्लो हुन्छ। चाइल्डको आफ्नै `style:` मा भएको `basis` (र `grow`) ले `button_width` लाई जित्छ, र लुकाइएको बटनले आफ्नो ठाउँ छाडिदिन्छ ताकि बाँकी बीचमै रहून्।

## यो पनि हेर्नुहोस्

- [लाइब्रेरी सन्दर्भमा `ButtonRow`](../../../reference/navml/widgets/dialog/button_row/button_row.md#buttonrow)
- [Button](button.md), [Dialog](dialog.md), [HorizontalLayout](horizontal-layout.md)
- [संवाद बाकस र कन्ट्रोलहरू](../09-dialogs-and-controls.md)
