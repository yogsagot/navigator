<!-- source: 78e589ee2582 -->
# ProgressBar

एक पट्टी जो काम होने के साथ भरती जाती है: `total` में से `value`, DOS Navigator के गेज अक्षरों से बनी, पूरे हुए भाग के लिए `█` और बाक़ी के लिए `▒`। यह उतनी ही लंबी होती है जितना इसे रखने वाला कहता है; इसके बगल में प्रतिशत या गिनती लिखना आपका काम है।

![फ़ाइलें कॉपी करता एक संवाद बॉक्स, उसकी पट्टी दो-पाँचवाँ भरी हुई और उसके नीचे 40%](../../en/widgets/shots/progress-bar.svg)

## मार्कअप में

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.static_text import StaticText
from navml.widgets.progress_bar import ProgressBar

#: How far a copy has got.
CopyProgress(Dialog):
    modal_width: 40
    modal_height: 8
    title: "Copying"
    buttons: "none"

    #: Bytes copied so far, and how many there are.
    property done: 0
    property size: 0

    StaticText:
        y: 2
        anchors:
            left: 2
            right: 2
        text: "readme.txt"

    ProgressBar:
        id: bar
        y: 4
        anchors:
            left: 2
            right: 2
        value: root.done
        total: root.size

    StaticText:
        y: 5
        anchors:
            left: 2
            right: 2
        align: "center"
        text: "%d%%" % bar.percent
```

`value` और `total` को उससे बाइंड करें जो काम गिनता है; इनमें से कोई भी बदलने पर पट्टी फिर से पेंट होती है।

## Python में

<!-- shot: 46x12 -->
```python
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.static_text import StaticText
from navml.widgets.progress_bar import ProgressBar


def example() -> Dialog:
    dialog = Dialog(title="Copying", buttons="none", modal_width=40, modal_height=8)
    StaticText(parent=dialog, x=2, y=2, width=36, text="readme.txt")
    bar = ProgressBar(parent=dialog, x=2, y=4, width=36)
    bar.total = 2_000_000                     # its own values are assigned, not passed
    bar.value = 800_000                       # from the worker's progress, as it goes
    StaticText(parent=dialog, x=2, y=5, width=36, align="center", text=f"{bar.percent}%")
    return dialog
```

थ्रेड पर हुआ काम साधारण फ़ील्ड में रिपोर्ट करता है; उन्हें लूप पर `value` में कॉपी करें (टाइमर से, या भेजे गए इवेंट से), थ्रेड से ख़ुद कभी नहीं।

## प्रॉपर्टी

| प्रॉपर्टी | डिफ़ॉल्ट | यह क्या है |
|---|---|---|
| `value` | `0` | काम कितना आगे बढ़ा है। |
| `total` | `0` | काम कहाँ तक जाता है। `0` या उससे कम का अर्थ है ऐसा काम जिसमें कुछ नहीं है, पूरा दिखाया जाता है। |
| `fraction` | कंप्यूटेड | कितना पूरा हुआ, 0 से 1 तक। |
| `percent` | कंप्यूटेड | पूरे प्रतिशत, नीचे की ओर पूर्णांकित: 100 केवल समाप्त होने पर। |

| स्टाइल प्रॉपर्टी | डिफ़ॉल्ट | यह क्या है |
|---|---|---|
| `chars` | `dos` | अक्षर: `dos` (`█▒`) या `ascii` (`#.`)। |
| `::done` पार्ट | विजेट की स्टाइल | पूरा हुआ भाग, ताकि स्टाइलशीट उसे बाक़ी से अलग रंग दे सके। |

इसकी ऊँचाई डिफ़ॉल्ट रूप से एक पंक्ति है। जब इसका अपना कोई `tooltip` न हो, तो इस पर माउस रोकने से ठीक-ठीक दिखता है कि कितना पूरा हुआ, कितने में से, और कितना बाक़ी है।

## यह भी देखें

- [लाइब्रेरी संदर्भ में `ProgressBar`](../../../reference/navml/widgets/progress_bar/progress_bar.md#progressbar)
- ऐसे काम के लिए [Spinner](spinner.md) जिसका अंत बताया नहीं जा सकता
- थ्रेड से रिपोर्ट करने के लिए [इवेंट लूप](../02-event-loop.md)
