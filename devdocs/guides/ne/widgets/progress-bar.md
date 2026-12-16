<!-- source: 78e589ee2582 -->
# ProgressBar

काम हुँदै जाँदा भरिने पट्टी: `total` मध्ये `value`, DOS Navigator का गेज अक्षरहरूले कोरिएको, सकिएको भागका लागि `█` र बाँकीका लागि `▒`। यसलाई राख्नेले जति भन्छ त्यति लामो हुन्छ; यसको छेउको प्रतिशत वा गणना तपाईंले लेख्ने हो।

![फाइलहरू प्रतिलिपि गरिरहेको संवाद बाकस, यसको पट्टी दुई-पाँचौं भरिएको र मुनि 40%](../../en/widgets/shots/progress-bar.svg)

## मार्कअपमा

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

`value` र `total` लाई कामको गणना गर्ने जुनसुकै कुरामा बाइन्ड गर्नुहोस्; कुनै एक बदलिँदा पट्टी फेरि पेन्ट हुन्छ।

## Python मा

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

थ्रेडमा भएको कामले साधारण फिल्डहरूमा रिपोर्ट गर्छ; तिनलाई लुपमा (टाइमर वा पोस्ट गरिएको इभेन्टबाट) `value` मा प्रतिलिपि गर्नुहोस्, थ्रेड आफैंबाट कहिल्यै होइन।

## प्रोपर्टीहरू

| प्रोपर्टी | पूर्वनिर्धारित | के हो |
|---|---|---|
| `value` | `0` | काम कहाँसम्म पुग्यो। |
| `total` | `0` | काम कहाँसम्म जान्छ। `0` वा कम भनेको केही नभएको काम हो, सकिएको रूपमा देखाइन्छ। |
| `fraction` | कम्प्युटेड | कति सकियो, 0 देखि 1 सम्म। |
| `percent` | कम्प्युटेड | पूर्ण प्रतिशत, तलतिर राउन्ड गरिएको: सकिएपछि मात्र 100। |

| स्टाइल प्रोपर्टी | पूर्वनिर्धारित | के हो |
|---|---|---|
| `chars` | `dos` | अक्षरहरू: `dos` (`█▒`) वा `ascii` (`#.`)। |
| `::done` पार्ट | विजेटको स्टाइल | सकिएको भाग, स्टाइलसिटले बाँकीभन्दा अलग रङ्गाउनका लागि। |

यसको उचाइ पूर्वनिर्धारित रूपमा एक पङ्क्ति हुन्छ। यसको आफ्नै `tooltip` नभए, माउस यसमाथि राख्दा ठ्याक्कै कति सकियो, कतिमध्ये, र कति बाँकी छ भनेर देखाउँछ।

## यो पनि हेर्नुहोस्

- [लाइब्रेरी सन्दर्भमा `ProgressBar`](../../../reference/navml/widgets/progress_bar/progress_bar.md#progressbar)
- अन्त थाहा नहुने कामका लागि [Spinner](spinner.md)
- थ्रेडबाट रिपोर्ट गर्ने बारे [इभेन्ट लुप](../02-event-loop.md)
