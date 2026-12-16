<!-- source: 579f523063ca -->
# GridLayout

बराबर सेलहरूमा चाइल्डहरू, निश्चित सङ्ख्याका स्तम्भ चौडा, पङ्क्ति-पङ्क्ति गरी भरिने। यसले आफैँ केही पेन्ट गर्दैन: यसले आफ्ना चाइल्डहरूलाई मात्र राख्छ, त्यसैले यहाँ यसलाई संवाद बाकसमा बटनहरूको किप्याड राखेको देखाइएको छ।

![तीन-गुणा-तीन ग्रिडमा नौ बटन भएको संवाद बाकस](../../en/widgets/shots/grid-layout.svg)

## मार्कअपमा

चाइल्डहरूले कुनै `x`, `y` वा आकार लिँदैनन्: लेआउटले हरेकलाई एउटा सेल दिन्छ। लेआउट आफैँ संवाद बाकसको अरू जुनसुकै चाइल्डजस्तै राखिन्छ।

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

## Python मा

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

पछि थपिएको चाइल्ड (`keys.add(...)`) वा लुकाइएको चाइल्ड (`button.visible = False`) ले बाँकीलाई फेरि मिलाउँछ: लुकाइएको चाइल्डले कुनै सेल पाउँदैन।

## प्रोपर्टीहरू

| प्रोपर्टी | पूर्वनिर्धारित | के हो |
|---|---|---|
| `columns` | `1` | एक पङ्क्तिमा कति सेल। देखिने चाइल्डहरूलाई जति चाहिन्छ उति पङ्क्ति हुन्छन्। |
| `spacing` | `0` | दुई स्तम्भबीच, र दुई पङ्क्तिबीचका खाली सेलहरू। |

हरेक स्तम्भ अरू हरेकजत्तिकै चौडा र हरेक पङ्क्ति अरूजत्तिकै अग्लो हुन्छ; भागबाट बाँकी रहेका सेलहरू अन्तिम स्तम्भ र पङ्क्तिहरूमा जान्छन्। कुनै स्प्यान र स्तम्भअनुसारको आकार हुँदैन, र चाइल्डहरूका `basis` र `grow` सङ्केतहरू बेवास्ता गरिन्छन्।

## यो पनि हेर्नुहोस्

- [लाइब्रेरी सन्दर्भमा `GridLayout`](../../../reference/navml/widgets/layout/grid_layout/grid_layout.md#gridlayout)
- [HorizontalLayout](horizontal-layout.md), [VerticalLayout](vertical-layout.md), [DockLayout](dock-layout.md), [StackLayout](stack-layout.md)
- [संवाद बाकस र कन्ट्रोलहरू](../09-dialogs-and-controls.md#लेआउटहरू)
