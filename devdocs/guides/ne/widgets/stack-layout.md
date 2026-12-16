<!-- source: 420e7b47ef62 -->
# StackLayout

हरेक चाइल्ड पूरै क्षेत्रमा, एकमाथि अर्को। चाइल्डहरूको क्रम नै तिनको थाक्ने क्रम हो: पहिलो सबैभन्दा पहिले पेन्ट हुन्छ। यसले आफैँ केही पेन्ट गर्दैन। अरूको `visible` बाइन्ड गरेर एक पटकमा एउटा तह देखाउनुहोस्; यहाँ रेडियो बटनहरूले स्ट्याकले कुन सूची देखाउने भनेर छान्छन्।

![सूचीमाथि दुईवटा रेडियो बटन भएको संवाद बाकस: स्ट्याकले पहिलो बटनले छानेको सूची देखाउँछ](../../en/widgets/shots/stack-layout.svg)

## मार्कअपमा

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.list_viewer import ListViewer
from navml.widgets.dialog.radio_buttons import RadioButtons
from navml.widgets.layout.stack_layout import StackLayout

#: One list or the other, in the same place.
ViewDialog(Dialog):
    modal_width: 40
    modal_height: 14
    title: "View"
    buttons: "ok"

    RadioButtons:
        id: view
        x: 2
        y: 2
        width: 36
        height: 1
        items: ["~F~olders", "F~i~les"]

    StackLayout:
        x: 2
        y: 4
        width: 36
        height: 5

        ListViewer:
            items: ["bin", "docs", "src"]
            visible: view.value == 0

        ListViewer:
            items: ["LICENSE", "Makefile", "README.md"]
            visible: view.value == 1
```

## Python मा

`visible: view.value == 0` जस्तो मार्कअप लाइन कम्पाइल भएर `bind` बन्छ:

<!-- shot: 46x16 -->
```python
from navkit.reactive import bind
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.list_viewer import ListViewer
from navml.widgets.dialog.radio_buttons import RadioButtons
from navml.widgets.layout.stack_layout import StackLayout


def example() -> Dialog:
    dialog = Dialog(title="View", buttons="ok", modal_width=40, modal_height=14)
    view = RadioButtons(parent=dialog, x=2, y=2, width=36, height=1, items=["~F~olders", "F~i~les"])
    stack = StackLayout(parent=dialog, x=2, y=4, width=36, height=5)
    folders = ListViewer(parent=stack, items=["bin", "docs", "src"])
    files = ListViewer(parent=stack, items=["LICENSE", "Makefile", "README.md"])
    folders.visible = bind(lambda w: view.value == 0)
    files.visible = bind(lambda w: view.value == 1)
    return dialog
```

लुकेको तह पेन्टबाट र ट्याब क्रमबाट बाहिर हुन्छ, त्यसैले किबोर्ड सधैँ देखाइएको तहमा मात्र पुग्छ।

## प्रोपर्टीहरू

लेआउटका आफ्नै प्रोपर्टी छैनन्, र यसका चाइल्डहरूका `basis` र `grow` सङ्केतहरू बेवास्ता गरिन्छन्: तहले माग्ने कुनै हिस्सा हुँदैन। हरेक देखिने चाइल्डलाई लेआउटको पूरै आयत दिइन्छ।

## यो पनि हेर्नुहोस्

- [लाइब्रेरी सन्दर्भमा `StackLayout`](../../../reference/navml/widgets/layout/stack_layout/stack_layout.md#stacklayout)
- [TabView](tab-view.md), जसले ट्याबहरूपछाडि एक पटकमा एउटा पृष्ठ देखाउँछ
- [DockLayout](dock-layout.md), [GridLayout](grid-layout.md), [HorizontalLayout](horizontal-layout.md)
- [रियाक्टिभ मानहरू](../04-reactive.md)
