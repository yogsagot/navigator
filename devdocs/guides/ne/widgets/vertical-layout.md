<!-- source: 61af99a2ba22 -->
# VerticalLayout

चाइल्डहरू एकमुनि अर्को, माथिदेखि तल, हरेक लेआउट जत्तिकै चौडा। लेआउटले हरेक चाइल्डको उचाइ निकाल्छ, त्यसैले यसका चाइल्डहरूले `y`, `height` वा `anchors` लिँदैनन्: हरेकले स्टाइल सङ्केत `basis` र `grow` सँग ठाउँ माग्छ। लेआउटले आफैं केही पेन्ट गर्दैन।

![लेबल भएका इनपुट लाइनहरूको स्तम्भ, यसको फेदमा बटनहरूको पङ्क्तिसहित](../../en/widgets/shots/vertical-layout.svg)

## मार्कअपमा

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

खाली लेबलबाहेक हरेक चाइल्डको निश्चित basis र `grow: 0` छ; खाली लेबलले बाँकी ठाउँ लिन्छ: संवाद बाकस अग्लो बनाउनुहोस्, र बटनहरू फेदमै रहन्छन्। लेआउटभित्रको लेआउट नै पङ्क्ति र स्तम्भहरूबाट बाकस बनाउने तरिका हो।

## Python मा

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

## प्रोपर्टीहरू

| प्रोपर्टी | पूर्वनिर्धारित | के हो |
|---|---|---|
| `spacing` | `0` | दुई देखिने चाइल्डबीचका खाली पङ्क्तिहरू। |
| `justify` | `"start"` | `start`, `center` वा `end`: कुनै पनि चाइल्ड नबढ्दा र तिनले स्तम्भ नभर्दा चाइल्डहरू कहाँ बस्छन्। |

हरेक चाइल्डले दुई स्टाइल सङ्केत बोक्छ, जुन लेआउटले पढ्छ:

| सङ्केत | पूर्वनिर्धारित | के हो |
|---|---|---|
| `basis` | `0` | चाइल्डले माग्ने पङ्क्तिहरू, पहिले र क्रमैसँग दिइन्छन्। |
| `grow` | `1` | हरेक basis दिइसकेपछि बाँकी रहेकोमा यसको भार; `0` ले यसलाई यसको basis मै राख्छ। |

लुकाइएको चाइल्डले न ठाउँ पाउँछ न spacing, त्यसैले एउटा लुकाउँदा खाली ठाउँ बन्द हुन्छ। कुनै पङ्क्ति नबाँकी रहेको चाइल्डलाई अघिल्लाहरूलाई खुम्च्याउनुको सट्टा शून्य पङ्क्तिमा सीमित गरिन्छ।

## यो पनि हेर्नुहोस्

- [लाइब्रेरी सन्दर्भमा `VerticalLayout`](../../../reference/navml/widgets/layout/vertical_layout/vertical_layout.md#verticallayout)
- [HorizontalLayout](horizontal-layout.md), [GridLayout](grid-layout.md), [DockLayout](dock-layout.md), [StackLayout](stack-layout.md)
- [संवाद बाकस र कन्ट्रोलहरू](../09-dialogs-and-controls.md#लेआउटहरू)
