<!-- source: ced21dbcbf18 -->
# ScrollBar

दुवै छेउमा एरो र एउटा थम्ब भएको पट्टी, जसले आफूभन्दा लामो कुनै कुरामा दृश्य कहाँ छ भनेर देखाउँछ: Turbo Vision को `TScrollBar`। यो माउसका लागि हो र कहिल्यै किबोर्ड लिँदैन; यसको छेउको दृश्यसँग कुञ्जीहरू हुन्छन्। [ListViewer](list-viewer.md) मा पहिल्यै एउटा हुन्छ; यो पृष्ठ तपाईंको आफ्नै दृश्यका लागि हो।

![संवाद बाकसमा ठाडो र तेर्सो स्क्रोल पट्टी](../../en/widgets/shots/scroll-bar.svg)

## मार्कअपमा

**स्क्रोल पट्टी आफैँ सर्नुको सट्टा emit गर्छ।** क्लिक, ड्र्याग वा व्हिलले मागिएको मान बोकेको `ScrollEvent` उठाउँछ; मालिकले निर्णय गर्छ, र `value` सेट गरेर पट्टी (र त्यसको दृश्य) सार्छ:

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

बाइन्ड गरिएको `value` (`value: parent.top`) सामान्य रूप हो: ह्यान्डलरले बरु त्यो जुन कुरामा बाइन्ड छ त्यसलाई सार्छ।

## Python मा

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

`await bar.scroll_to(value)` ले कोडबाट त्यही माग्छ: यसले emit गर्छ, र केही सार्दैन।

## प्रोपर्टीहरू

| प्रोपर्टी | पूर्वनिर्धारित | के हो |
|---|---|---|
| `orientation` | `"vertical"` | `vertical` वा `horizontal`। |
| `value` | `0` | दृश्य कहाँबाट सुरु हुन्छ, 0 देखि `maximum` सम्म। |
| `maximum` | `0` | सबैभन्दा ठूलो `value`। शून्य: स्क्रोल गर्ने केही छैन, पूरा ट्र्याक र थम्ब छैन। |
| `page` | `1` | ट्र्याकमा क्लिकले कति सार्छ, र थम्ब कति लामो कोरिन्छ। |
| `step` | `1` | एरोमा क्लिकले कति सार्छ। |

| स्टाइल प्रोपर्टी | पूर्वनिर्धारित | के हो |
|---|---|---|
| `chars` | टर्मिनलको | एरो, ट्र्याक र थम्ब कुन अक्षरहरूबाट कोरिन्छन्। |

यसका पार्टहरू `arrow` र `thumb` हुन्, स्टाइलसिटले ट्र्याकभन्दा अलग रङ दिन।

## इभेन्ट र माउस

| इभेन्ट | साथमा के बोक्छ | कहिले |
|---|---|---|
| `ScrollEvent` (`on_scroll`) | `value`: प्रयोगकर्ताले कहाँ जान माग्यो | क्लिक, थम्बको ड्र्याग, व्हिल |

- एरोमा थिच्दा `step` ले, ट्र्याकमा `page` ले सर्छ, र थिचिएको भागमाथि थिचिरहँदा दुवै दोहोरिन्छन्।
- थम्बमा थिच्दा त्यो ड्र्याग हुन्छ: छाड्दासम्म पट्टीले माउस लिन्छ।
- व्हिलको एक खटकाले तीन कदम सार्छ।

## यो पनि हेर्नुहोस्

- [लाइब्रेरी सन्दर्भमा `ScrollBar`](../../../reference/navml/widgets/dialog/scroll_bar/scroll_bar.md#scrollbar)
- [ListViewer](list-viewer.md), [TreeView](tree-view.md)
- [इभेन्ट, आदेश र कुञ्जी](../05-events-commands-keys.md)
