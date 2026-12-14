<!-- source: ced21dbcbf18 -->
# ScrollBar

हर सिरे पर एक तीर वाली पट्टी और एक थंब (स्क्रॉल बार का सरकने वाला भाग), जो दिखाता है कि कोई व्यू अपने से लंबी किसी चीज़ में कहाँ है: Turbo Vision का `TScrollBar`। यह माउस के लिए है और कभी कीबोर्ड नहीं लेता; कुंजियाँ इसके बगल वाले व्यू के पास होती हैं। [ListViewer](list-viewer.md) में यह पहले से होता है; यह पृष्ठ आपके अपने व्यू के लिए है।

![संवाद बॉक्स में एक खड़ा और एक आड़ा स्क्रॉल बार](../../en/widgets/shots/scroll-bar.svg)

## मार्कअप में

**स्क्रॉल बार खुद हिलने के बजाय इवेंट भेजता है।** क्लिक, खींचना या व्हील माँगे गए मान के साथ `ScrollEvent` उठाता है; मालिक तय करता है, और `value` सेट करके बार (और उसके व्यू) को हिलाता है:

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.scroll_bar import ScrollBar

#: A page of a long text, and the bar beside it.
PageDialog(Dialog):
    modal_width: 40
    modal_height: 12
    title: "Page"

    ScrollBar:
        id: bar
        y: 1
        width: 1
        height: 7
        anchors:
            right: 1
        maximum: 100
        page: 10
        on_scroll: bar.value = event.value
```

बाइंड किया गया `value` (`value: parent.top`) सामान्य रूप है: तब हैंडलर उस चीज़ को हिलाता है जिससे यह बाइंड है।

## Python में

<!-- shot: 44x14 -->
```python
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.scroll_bar import ScrollBar, ScrollEvent


def example() -> Dialog:
    dialog = Dialog(title="Page", modal_width=40, modal_height=12)
    down = ScrollBar(parent=dialog, x=37, y=1, width=1, height=7, maximum=100, value=40, page=10)
    ScrollBar(parent=dialog, x=2, y=5, width=30, height=1, orientation="horizontal", maximum=100, value=75, page=10)

    async def scrolled(event: ScrollEvent) -> bool:
        down.value = event.value      # the owner decides; the bar does not move itself
        return True

    down.on_scroll = scrolled
    return dialog
```

`await bar.scroll_to(value)` कोड से वही माँगता है: यह इवेंट भेजता है, और कुछ नहीं हिलाता।

## प्रॉपर्टी

| प्रॉपर्टी | डिफ़ॉल्ट | यह क्या है |
|---|---|---|
| `orientation` | `"vertical"` | `vertical` या `horizontal`। |
| `value` | `0` | व्यू कहाँ से शुरू होता है, 0 से `maximum` तक। |
| `maximum` | `0` | सबसे बड़ा `value`। शून्य: स्क्रॉल करने को कुछ नहीं, पूरा ट्रैक और कोई थंब नहीं। |
| `page` | `1` | ट्रैक पर क्लिक कितना हिलाता है, और थंब कितना लंबा बनाया जाता है। |
| `step` | `1` | तीर पर क्लिक कितना हिलाता है। |

| स्टाइल प्रॉपर्टी | डिफ़ॉल्ट | यह क्या है |
|---|---|---|
| `chars` | टर्मिनल के | तीर, ट्रैक और थंब किन वर्णों से बनाए जाते हैं। |

इसके पार्ट `arrow` और `thumb` हैं, ताकि स्टाइलशीट उन्हें ट्रैक से अलग रंग दे सके।

## इवेंट और माउस

| इवेंट | क्या साथ लाता है | कब |
|---|---|---|
| `ScrollEvent` (`on_scroll`) | `value`: उपयोगकर्ता ने कहाँ जाने को कहा | क्लिक, थंब को खींचना, व्हील |

- तीर पर दबाने से `step` जितना, ट्रैक पर `page` जितना हिलता है, और दबाए गए भाग पर पकड़े रहने तक दोनों दोहराते रहते हैं।
- थंब पर दबाने से वह खिंचता है: छोड़ने तक बार माउस अपने पास रखता है।
- व्हील हर खाँचे पर तीन स्टेप हिलाता है।

## यह भी देखें

- [लाइब्रेरी संदर्भ में `ScrollBar`](../../../reference/navml/widgets/dialog/scroll_bar/scroll_bar.md#scrollbar)
- [ListViewer](list-viewer.md), [TreeView](tree-view.md)
- [इवेंट, कमांड और कुंजियाँ](../05-events-commands-keys.md)
