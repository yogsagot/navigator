<!-- source: 2693d2f09389 -->
# Timer

एक अदृश्य विजेट जो हर `interval` मिलीसेकंड पर एक `TimerEvent` उठाता है, ताकि जिस विजेट में यह रखा है वह उसे `on_timer` के रूप में संभाले। यह कुछ पेंट नहीं करता और कोई जगह नहीं लेता: इसे किसी ट्री में रखें, और जब तक यह माउंट है, यह टिक करता रहता है।

![एक संवाद बॉक्स जो बताता है कि वह 10 सेकंड में बंद होगा, उसका पाठ एक टाइमर द्वारा अद्यतन रखा जाता है](../../en/widgets/shots/timer.svg)

## मार्कअप में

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

टाइमर एक प्रॉपर्टी बदलता है, और उससे बाइंड किया गया पाठ उसका अनुसरण करता है। मार्कअप में `on_timer:` पंक्ति एक स्टेटमेंट है जो हर टिक पर चलता है; इसके बजाय किसी मेथड का नाम देने के लिए, टाइमर को एक `id` दें और हाथ से लिखे आधे भाग में `on_<id>_timer` लिखें।

## Python में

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

`TimerEvent` किसी भी भेजे गए इवेंट की तरह टाइमर से बाहर की ओर जाता है, इसलिए `on_timer` वाला सबसे नज़दीकी विजेट उसे पाता है; यह बताने के लिए कि वह संभाल लिया गया है, `True` लौटाएँ। टिक इवेंट कतार से पहुँचाया जाता है, इसलिए हैंडलर किसी कुंजी के हैंडलर की तरह एक बैच में चलता है, और वह जो बदलता है वह अगले फ़्रेम में पेंट होता है।

## प्रॉपर्टी

| प्रॉपर्टी | डिफ़ॉल्ट | यह क्या है |
|---|---|---|
| `interval` | `1000` | इवेंट के बीच मिलीसेकंड। `0` या उससे कम इसे रोकता है; बदलाव गिनती फिर से शुरू करता है। |

| इवेंट | हैंडलर | क्या साथ लाता है |
|---|---|---|
| `TimerEvent` | `on_timer` | कुछ नहीं। |

यह केवल माउंट रहते हुए गिनता है: किसी चालू ट्री में शामिल होने से, या पहले से माउंट किए गए ट्री के लिए ऐप्लिकेशन के शुरू होने से, हटाए जाने तक। इसे वापस रखने पर नई गिनती शुरू होती है। इसकी घड़ी ऐप्लिकेशन का `call_every` है; जिस दोहराव को किसी विजेट की ज़रूरत नहीं, उसके लिए सीधे उसी का उपयोग करें।

## यह भी देखें

- [लाइब्रेरी संदर्भ में `Timer`](../../../reference/navml/widgets/timer/timer.md#timer)
- [Spinner](spinner.md), जो उसी घड़ी पर घूमता है
- [इवेंट, कमांड और कुंजियाँ](../05-events-commands-keys.md), भेजा गया इवेंट कैसे यात्रा करता है, इसके लिए
