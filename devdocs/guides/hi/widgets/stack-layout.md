<!-- source: 420e7b47ef62 -->
# StackLayout

हर चाइल्ड पूरे क्षेत्र पर, एक के ऊपर एक। चाइल्ड का क्रम ही बताता है कि वे कैसे एक के ऊपर एक रखे जाते हैं: पहला सबसे पहले पेंट होता है। यह स्वयं कुछ पेंट नहीं करता। दूसरों का `visible` बाइंड करके एक समय में एक परत दिखाएँ; यहाँ रेडियो बटन चुनते हैं कि स्टैक कौन-सी सूची दिखाए।

![एक सूची के ऊपर दो रेडियो बटन वाला संवाद बॉक्स: स्टैक वह सूची दिखाता है जिसे पहला बटन चुनता है](../../en/widgets/shots/stack-layout.svg)

## मार्कअप में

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

## Python में

`bind` वही है जिसमें `visible: view.value == 0` जैसी मार्कअप पंक्ति कंपाइल होती है:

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

छिपी हुई परत पेंट से बाहर और टैब क्रम से बाहर होती है, इसलिए कीबोर्ड कभी केवल दिखाई गई परत तक ही पहुँचता है।

## प्रॉपर्टी

लेआउट की अपनी कोई प्रॉपर्टी नहीं है, और इसके चाइल्ड के `basis` और `grow` हिंट अनदेखे किए जाते हैं: किसी परत के पास माँगने के लिए कोई हिस्सा नहीं होता। हर दिखाई देने वाले चाइल्ड को लेआउट का पूरा आयत मिलता है।

## यह भी देखें

- [लाइब्रेरी संदर्भ में `StackLayout`](../../../reference/navml/widgets/layout/stack_layout/stack_layout.md#stacklayout)
- [TabView](tab-view.md), जो टैब के पीछे एक समय में एक पृष्ठ दिखाता है
- [DockLayout](dock-layout.md), [GridLayout](grid-layout.md), [HorizontalLayout](horizontal-layout.md)
- [रिएक्टिव मान](../04-reactive.md)
