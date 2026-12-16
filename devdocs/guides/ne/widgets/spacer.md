<!-- source: 150e2eb92d86 -->
# Spacer

खाली ठाउँ: आफ्नो क्षेत्रलाई आफ्नो पृष्ठभूमिले मात्र भर्ने विजेट। लेआउटमा यसले बाँकी रहेको ठाउँ लिन्छ र छिमेकीहरूलाई टाढा धकेल्छ। यहाँ यसले बटनहरूको पङ्क्तिमा *Help* लाई बायाँ र *OK* र *Cancel* लाई दायाँ राख्छ।

![बटनहरू टाढाटाढा रहेको संवाद बाकस: Help बायाँ, OK र Cancel दायाँ](../../en/widgets/shots/spacer.svg)

## मार्कअपमा

बटनहरूले आफ्नो चौडाइ (`basis`) माग्छन् र बाँकीको कुनै भाग माग्दैनन् (`grow: 0`); स्पेसरले केही भन्दैन, त्यसैले यो बढ्छ।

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

## Python मा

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

## प्रोपर्टीहरू

आफ्नै कुनै छैन। यो आफ्नो निर्धारित स्टाइलको पृष्ठभूमिमा पेन्ट हुन्छ, त्यसैले सिटको नियम वा `inline_style` ले यसलाई रङ दिन सक्छ; लेआउटमा यसले कुनै पनि चाइल्डले लिने `basis` र `grow` सङ्केतहरू लिन्छ (अर्को कुरा नभनेसम्म `grow` 1 हुन्छ)।

`Spacer` Python मा मात्र लेखिएको छ: `render` भएको साधारण `Widget` सबक्लास, मार्कअप आधा भागबिना। यो Python मात्र भएको कम्पोनेन्टको सबैभन्दा सानो उदाहरण हो।

## यो पनि हेर्नुहोस्

- [लाइब्रेरी सन्दर्भमा `Spacer`](../../../reference/navml/widgets/spacer/spacer.md#spacer)
- [HorizontalLayout](horizontal-layout.md), [VerticalLayout](vertical-layout.md), [ButtonRow](button-row.md)
- [कम्पोनेन्ट](../08-components.md)
