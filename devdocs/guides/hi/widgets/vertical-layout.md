<!-- source: 61af99a2ba22 -->
# VerticalLayout

चाइल्ड एक के नीचे एक, ऊपर से नीचे, हर एक लेआउट जितना चौड़ा। लेआउट हर चाइल्ड की ऊँचाई ख़ुद निकालता है, इसलिए उसके चाइल्ड `y`, `height` या `anchors` नहीं लेते: हर एक स्टाइल हिंट `basis` और `grow` से जगह माँगता है। लेआउट ख़ुद कुछ पेंट नहीं करता।

![लेबल वाली इनपुट पंक्तियों का एक कॉलम, जिसके नीचे बटनों की एक पंक्ति है](../../en/widgets/shots/vertical-layout.svg)

## मार्कअप में

```nml
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.input_line import InputLine
from navml.widgets.dialog.label import Label
from navml.widgets.layout.horizontal_layout import HorizontalLayout
from navml.widgets.layout.vertical_layout import VerticalLayout

#: A column of captions and lines, then a row of buttons kept at the foot.
ConnectDialog(Dialog):
    modal_width: 40
    modal_height: 12
    title: "Connect"
    buttons: "none"

    VerticalLayout:
        x: 2
        y: 1
        anchors:
            right: 2
            bottom: 1

        Label:
            text: "~H~ost"
            link: host
            style:
                basis: 1
                grow: 0

        InputLine:
            id: host
            style:
                basis: 1
                grow: 0

        Label:
            text: "~U~ser"
            link: user
            style:
                basis: 1
                grow: 0

        InputLine:
            id: user
            style:
                basis: 1
                grow: 0

        #: Nothing in it: it takes the rows left over.
        Label:

        HorizontalLayout:
            spacing: 2
            justify: "center"
            style:
                basis: 2
                grow: 0

            Button:
                text: "~C~onnect"
                default: True
                style:
                    basis: 12
                    grow: 0

            Button:
                text: "Cancel"
                style:
                    basis: 10
                    grow: 0
```

ख़ाली लेबल को छोड़कर हर चाइल्ड का basis तय है और `grow: 0` है; ख़ाली लेबल बची जगह ले लेता है: संवाद बॉक्स को ऊँचा करें तो बटन नीचे ही रहते हैं। लेआउट के भीतर लेआउट ही वह तरीक़ा है जिससे पंक्तियों और कॉलमों से कोई बॉक्स बनाया जाता है।

## Python में

<!-- shot: 46x14 -->
```python
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.input_line import InputLine
from navml.widgets.dialog.label import Label
from navml.widgets.layout.horizontal_layout import HorizontalLayout
from navml.widgets.layout.vertical_layout import VerticalLayout

FIXED = {"basis": 1, "grow": 0}


def example() -> Dialog:
    dialog = Dialog(title="Connect", modal_width=40, modal_height=12, buttons="none")
    column = VerticalLayout(parent=dialog, x=2, y=1, width=36, height=9)
    for caption, value in (("~H~ost", "example.org"), ("~U~ser", "guest")):
        line = InputLine(value=value, inline_style=FIXED)
        Label(parent=column, text=caption, link=line, inline_style=FIXED)
        column.add(line)
    Label(parent=column)                                      # grows: the rest
    buttons = HorizontalLayout(parent=column, spacing=2, justify="center",
                               inline_style={"basis": 2, "grow": 0})
    Button("~C~onnect", parent=buttons, default=True, inline_style={"basis": 12, "grow": 0})
    Button("Cancel", parent=buttons, inline_style={"basis": 10, "grow": 0})
    return dialog
```

## प्रॉपर्टी

| प्रॉपर्टी | डिफ़ॉल्ट | यह क्या है |
|---|---|---|
| `spacing` | `0` | दो दिखने वाले चाइल्ड के बीच की ख़ाली पंक्तियाँ। |
| `justify` | `"start"` | `start`, `center` या `end`: चाइल्ड कहाँ रहते हैं जब उनमें से कोई नहीं बढ़ता और वे कॉलम नहीं भरते। |

हर चाइल्ड दो स्टाइल हिंट रखता है, जिन्हें लेआउट पढ़ता है:

| हिंट | डिफ़ॉल्ट | यह क्या है |
|---|---|---|
| `basis` | `0` | वे पंक्तियाँ जो चाइल्ड माँगता है, सबसे पहले, क्रम से दी जाती हैं। |
| `grow` | `1` | हर basis दे दिए जाने के बाद बची जगह में इसका भार; `0` इसे इसके basis पर रखता है। |

छिपे हुए चाइल्ड को न जगह मिलती है न spacing, इसलिए किसी को छिपाने से ख़ाली जगह भर जाती है। जिस चाइल्ड के लिए कोई पंक्ति नहीं बचती उसे अपने से पहले वालों को दबाने के बजाय शून्य पंक्तियों पर सीमित कर दिया जाता है।

## यह भी देखें

- [लाइब्रेरी संदर्भ में `VerticalLayout`](../../../reference/navml/widgets/layout/vertical_layout/vertical_layout.md#verticallayout)
- [HorizontalLayout](horizontal-layout.md), [GridLayout](grid-layout.md), [DockLayout](dock-layout.md), [StackLayout](stack-layout.md)
- [संवाद बॉक्स और कंट्रोल](../09-dialogs-and-controls.md#लेआउट)
