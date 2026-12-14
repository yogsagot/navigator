<!-- source: 579f523063ca -->
# GridLayout

बराबर सेलों में चाइल्ड, एक तय संख्या के कॉलम चौड़े, पंक्ति-दर-पंक्ति भरे हुए। यह स्वयं कुछ पेंट नहीं करता: यह केवल अपने चाइल्ड को रखता है, इसलिए यहाँ इसे एक संवाद बॉक्स में बटनों का कीपैड लिए दिखाया गया है।

![तीन-गुणा-तीन ग्रिड में नौ बटनों वाला संवाद बॉक्स](../../en/widgets/shots/grid-layout.svg)

## मार्कअप में

चाइल्ड न `x`, न `y` और न आकार लेते हैं: लेआउट हर एक को एक सेल देता है। लेआउट स्वयं संवाद बॉक्स के किसी भी दूसरे चाइल्ड की तरह रखा जाता है।

```nml
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.layout.grid_layout import GridLayout

#: A keypad.
KeypadDialog(Dialog):
    modal_width: 34
    modal_height: 14
    title: "Keypad"
    buttons: "ok"

    GridLayout:
        id: keys
        x: 2
        y: 2
        width: 30
        height: 8
        columns: 3
        spacing: 1

        Button:
            text: "~7~"
        Button:
            text: "~8~"
        Button:
            text: "~9~"
        Button:
            text: "~4~"
        Button:
            text: "~5~"
        Button:
            text: "~6~"
        Button:
            text: "~1~"
        Button:
            text: "~2~"
        Button:
            text: "~3~"
```

## Python में

<!-- shot: 40x16 -->
```python
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.layout.grid_layout import GridLayout


def example() -> Dialog:
    dialog = Dialog(title="Keypad", buttons="ok", modal_width=34, modal_height=14)
    keys = GridLayout(parent=dialog, x=2, y=2, width=30, height=8, columns=3, spacing=1)
    for digit in "789456123":
        Button(f"~{digit}~", parent=keys)
    return dialog
```

बाद में जोड़ा गया चाइल्ड (`keys.add(...)`) या छिपाया गया चाइल्ड (`button.visible = False`) बाकियों को फिर से व्यवस्थित करता है: छिपे हुए चाइल्ड को कोई सेल नहीं मिलता।

## प्रॉपर्टी

| प्रॉपर्टी | डिफ़ॉल्ट | यह क्या है |
|---|---|---|
| `columns` | `1` | एक पंक्ति में कितने सेल। पंक्तियाँ उतनी होती हैं जितनी दिखाई देने वाले चाइल्ड को चाहिए। |
| `spacing` | `0` | दो कॉलमों के बीच, और दो पंक्तियों के बीच खाली सेल। |

हर कॉलम हर दूसरे कॉलम जितना चौड़ा होता है और हर पंक्ति उतनी ही ऊँची; भाग देने से बचे सेल अंतिम कॉलमों और पंक्तियों को मिलते हैं। कोई स्पैन नहीं है और कॉलम-दर-कॉलम आकार नहीं हैं, और चाइल्ड के `basis` और `grow` हिंट अनदेखे किए जाते हैं।

## यह भी देखें

- [लाइब्रेरी संदर्भ में `GridLayout`](../../../reference/navml/widgets/layout/grid_layout/grid_layout.md#gridlayout)
- [HorizontalLayout](horizontal-layout.md), [VerticalLayout](vertical-layout.md), [DockLayout](dock-layout.md), [StackLayout](stack-layout.md)
- [संवाद बॉक्स और कंट्रोल](../09-dialogs-and-controls.md#लेआउट)
