<!-- source: c5561b764015 -->
# HorizontalLayout

चाइल्डहरू छेउछेउमा, बायाँबाट दायाँ, हरेक लेआउट जत्तिकै अग्लो। लेआउटले हरेक चाइल्डको चौडाइ निकाल्छ, त्यसैले यसका चाइल्डहरूले `x`, `width` वा `anchors` लिँदैनन्: हरेकले स्टाइल सङ्केत `basis` र `grow` सँग ठाउँ माग्छ। लेआउटले आफैं केही पेन्ट गर्दैन।

![खोजी पङ्क्ति: एउटा लेबल, बाँकी ठाउँ लिने इनपुट लाइन, र एउटा बटन](../../en/widgets/shots/horizontal-layout.svg)

## मार्कअपमा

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

संवाद बाकस तन्काउनुहोस्, र इनपुट लाइन मात्र बढ्छ। केही नभन्ने चाइल्डको `grow: 1` हुन्छ र बाँकी ठाउँ आफ्ना सहोदरहरूसँग बराबर बाँड्छ। स्टाइलसिटको नियमले यो कुरा पूरै क्लासका लागि एकैपटक भन्छ: `Dialog Button { basis: 10; grow: 0 }`।

हरेक चाइल्ड लेआउट जत्तिकै अग्लो हुन्छ। पङ्क्ति एक लाइन अग्लो छ, त्यसैले बटन `flat` छ, किनभने बटनको छायाँलाई दोस्रो पङ्क्ति चाहिन्छ।

## Python मा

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

पहिले नै बनिसकेको विजेटमा, `merge_style({"basis": 10, "grow": 0})` ले यसमा भएकोमा सङ्केतहरू थप्छ।

## प्रोपर्टीहरू

| प्रोपर्टी | पूर्वनिर्धारित | के हो |
|---|---|---|
| `spacing` | `0` | दुई देखिने चाइल्डबीचका खाली सेलहरू। |
| `justify` | `"start"` | `start`, `center` वा `end`: कुनै पनि चाइल्ड नबढ्दा र तिनले पङ्क्ति नभर्दा चाइल्डहरू कहाँ बस्छन्। |

हरेक चाइल्डले दुई स्टाइल सङ्केत बोक्छ, जुन लेआउटले पढ्छ:

| सङ्केत | पूर्वनिर्धारित | के हो |
|---|---|---|
| `basis` | `0` | चाइल्डले माग्ने सेलहरू, पहिले र क्रमैसँग दिइन्छन्। |
| `grow` | `1` | हरेक basis दिइसकेपछि बाँकी रहेकोमा यसको भार; `0` ले यसलाई यसको basis मै राख्छ। |

लुकाइएको चाइल्डले न ठाउँ पाउँछ न spacing। चाइल्डको स्टाइल बदल्दा वा त्यसलाई लुकाउँदा बाँकीलाई फेरि मिलाइन्छ।

## यो पनि हेर्नुहोस्

- [लाइब्रेरी सन्दर्भमा `HorizontalLayout`](../../../reference/navml/widgets/layout/horizontal_layout/horizontal_layout.md#horizontallayout)
- [VerticalLayout](vertical-layout.md), [GridLayout](grid-layout.md), [DockLayout](dock-layout.md), [Field](field.md)
- [संवाद बाकस र कन्ट्रोलहरू](../09-dialogs-and-controls.md#लेआउटहरू)
