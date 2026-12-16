<!-- source: 2693d2f09389 -->
# Timer

हरेक `interval` मिलिसेकेन्डमा `TimerEvent` उठाउने अदृश्य विजेट, जुन यो भएको ठाउँले `on_timer` का रूपमा ह्यान्डल गर्छ। यसले केही पेन्ट गर्दैन र कुनै ठाउँ लिँदैन: यसलाई ट्रीमा राख्नुहोस्, र माउन्ट भइरहुन्जेल यो टिक गर्छ।

![10 सेकेन्डमा बन्द हुन्छ भन्ने संवाद बाकस, यसको पाठ टाइमरले अद्यावधिक राखेको](../../en/widgets/shots/timer.svg)

## मार्कअपमा

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.static_text import StaticText
from navml.widgets.timer import Timer

#: Says it is closing, and counts down to it.
ClosingSoon(Dialog):
    modal_width: 36
    modal_height: 8
    title: "Update"
    buttons: "ok"

    #: Seconds before it goes.
    property left: 10

    StaticText:
        y: 2
        anchors:
            left: 2
            right: 2
        align: "center"
        text: "Closing in %d seconds" % root.left

    Timer:
        interval: 1000
        on_timer: root.left = max(0, root.left - 1)
```

टाइमरले एउटा प्रोपर्टी बदल्छ, र त्यसमा बाइन्ड गरिएको पाठले पछ्याउँछ। मार्कअपको `on_timer:` लाइन हरेक टिकमा चलाइने एउटा स्टेटमेन्ट हो; बरु कुनै मेथडको नाम दिन, टाइमरलाई `id` दिनुहोस् र हातले लेखिएको आधा भागमा `on_<id>_timer` लेख्नुहोस्।

## Python मा

<!-- shot: 42x10 -->
```python
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.static_text import StaticText
from navml.widgets.timer import Timer


class ClosingSoon(Dialog):
    def __init__(self, seconds: int = 10, **kwargs):
        super().__init__(title="Update", buttons="ok", modal_width=36, modal_height=8, **kwargs)
        self.left = seconds
        self.line = StaticText(parent=self, x=2, y=2, width=32, align="center")
        self.timer = Timer(parent=self)
        self.show()

    def show(self) -> None:
        self.line.text = f"Closing in {self.left} seconds"

    async def on_timer(self, event) -> bool:
        self.left = max(0, self.left - 1)
        self.show()
        return True


def example() -> ClosingSoon:
    return ClosingSoon()
```

`TimerEvent` जुनसुकै emit गरिएको इभेन्टजस्तै टाइमरबाट बाहिरतिर जान्छ, त्यसैले `on_timer` भएको सबैभन्दा नजिकको विजेटले यो पाउँछ; ह्यान्डल भयो भन्न `True` फर्काउनुहोस्। टिक इभेन्ट क्यू (queue) बाट पुर्‍याइन्छ, त्यसैले ह्यान्डलर कुञ्जीको जस्तै एउटा ब्याचमा चल्छ, र यसले बदलेको कुरा अर्को फ्रेममा पेन्ट हुन्छ।

## प्रोपर्टीहरू

| प्रोपर्टी | पूर्वनिर्धारित | के हो |
|---|---|---|
| `interval` | `1000` | इभेन्टहरूबीचका मिलिसेकेन्ड। `0` वा कम भए यो रोकिन्छ; बदल्दा गन्ती फेरि सुरु हुन्छ। |

| इभेन्ट | ह्यान्डलर | साथमा के बोक्छ |
|---|---|---|
| `TimerEvent` | `on_timer` | केही होइन। |

यो माउन्ट भएको बेला मात्र गन्छ: जीवित ट्रीमा जोडिएदेखि, वा पहिले नै माउन्ट भएको ट्रीका लागि एप्लिकेसन सुरु भएदेखि, हटाइँदासम्म। फेरि राख्दा नयाँ गन्ती सुरु हुन्छ। यसको घडी एप्लिकेसनको `call_every` हो; विजेट नचाहिने दोहोरोका लागि त्यसैलाई सीधै प्रयोग गर्नुहोस्।

## यो पनि हेर्नुहोस्

- [लाइब्रेरी सन्दर्भमा `Timer`](../../../reference/navml/widgets/timer/timer.md#timer)
- [Spinner](spinner.md), जुन उही घडीमा घुम्छ
- emit गरिएको इभेन्ट कसरी यात्रा गर्छ भन्ने जान्न [इभेन्ट, आदेश र कुञ्जी](../05-events-commands-keys.md)
