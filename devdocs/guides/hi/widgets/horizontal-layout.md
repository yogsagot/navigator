<!-- source: c5561b764015 -->
# HorizontalLayout

चाइल्ड अगल-बगल, बाएँ से दाएँ, हर एक लेआउट जितना ऊँचा। लेआउट हर चाइल्ड की चौड़ाई ख़ुद निकालता है, इसलिए उसके चाइल्ड `x`, `width` या `anchors` नहीं लेते: हर एक स्टाइल हिंट `basis` और `grow` से जगह माँगता है। लेआउट ख़ुद कुछ पेंट नहीं करता।

![एक खोज पंक्ति: एक लेबल, बाक़ी जगह लेने वाली इनपुट पंक्ति, और एक बटन](../../en/widgets/shots/horizontal-layout.svg)

## मार्कअप में

```nml
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.input_line import InputLine
from navml.widgets.dialog.label import Label
from navml.widgets.layout.horizontal_layout import HorizontalLayout

#: A search row: the label and the button keep their size, the input line takes the rest.
SearchDialog(Dialog):
    modal_width: 50
    modal_height: 9
    title: "Search"
    buttons: "ok-cancel"

    HorizontalLayout:
        x: 2
        y: 2
        height: 1
        spacing: 1
        anchors:
            right: 2

        Label:
            text: "~F~ind"
            link: pattern
            style:
                basis: 5
                grow: 0

        InputLine:
            id: pattern

        Button:
            text: "~N~ext"
            flat: True
            style:
                basis: 10
                grow: 0
```

संवाद बॉक्स को खींचकर बड़ा करें तो केवल इनपुट पंक्ति बढ़ती है। जो चाइल्ड कुछ नहीं कहता उसका `grow: 1` होता है और वह बची हुई जगह अपने सहोदरों के साथ बराबर बाँटता है। स्टाइलशीट का एक नियम यह पूरी क्लास के लिए एक साथ कहता है: `Dialog Button { basis: 10; grow: 0 }`।

हर चाइल्ड लेआउट जितना ऊँचा है। पंक्ति एक ऊँची है, इसलिए बटन `flat` है, क्योंकि बटन की छाया को दूसरी पंक्ति चाहिए।

## Python में

<!-- shot: 56x11 -->
```python
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.input_line import InputLine
from navml.widgets.dialog.label import Label
from navml.widgets.layout.horizontal_layout import HorizontalLayout


def example() -> Dialog:
    dialog = Dialog(title="Search", modal_width=50, modal_height=9)
    row = HorizontalLayout(parent=dialog, x=2, y=2, width=46, height=1, spacing=1)
    pattern = InputLine(value="*.py")
    Label(parent=row, text="~F~ind", link=pattern, inline_style={"basis": 5, "grow": 0})
    row.add(pattern)
    Button("~N~ext", parent=row, flat=True, inline_style={"basis": 10, "grow": 0})
    return dialog
```

पहले से बने विजेट पर, `merge_style({"basis": 10, "grow": 0})` हिंट उसमें पहले से मौजूद स्टाइल में जोड़ देता है।

## प्रॉपर्टी

| प्रॉपर्टी | डिफ़ॉल्ट | यह क्या है |
|---|---|---|
| `spacing` | `0` | दो दिखने वाले चाइल्ड के बीच के ख़ाली सेल। |
| `justify` | `"start"` | `start`, `center` या `end`: चाइल्ड कहाँ रहते हैं जब उनमें से कोई नहीं बढ़ता और वे पंक्ति नहीं भरते। |

हर चाइल्ड दो स्टाइल हिंट रखता है, जिन्हें लेआउट पढ़ता है:

| हिंट | डिफ़ॉल्ट | यह क्या है |
|---|---|---|
| `basis` | `0` | वे सेल जो चाइल्ड माँगता है, सबसे पहले, क्रम से दिए जाते हैं। |
| `grow` | `1` | हर basis दे दिए जाने के बाद बची जगह में इसका भार; `0` इसे इसके basis पर रखता है। |

छिपे हुए चाइल्ड को न जगह मिलती है न spacing। किसी चाइल्ड की स्टाइल बदलने या उसे छिपाने से बाक़ी फिर से व्यवस्थित होते हैं।

## यह भी देखें

- [लाइब्रेरी संदर्भ में `HorizontalLayout`](../../../reference/navml/widgets/layout/horizontal_layout/horizontal_layout.md#horizontallayout)
- [VerticalLayout](vertical-layout.md), [GridLayout](grid-layout.md), [DockLayout](dock-layout.md), [Field](field.md)
- [संवाद बॉक्स और कंट्रोल](../09-dialogs-and-controls.md#लेआउट)
