<!-- source: 4c2eabd8dc21 -->
# Toast

एक क्षणिक संदेश: एक छोटा फ़्रेम वाला बॉक्स जो बताता है कि कुछ हुआ, जैसे पृष्ठभूमि में चल रही कॉपी पूरी हो गई, और कुछ सेकंड बाद या क्लिक करने पर अपने आप चला जाता है। यह कभी कीबोर्ड नहीं लेता और किसी उत्तर की प्रतीक्षा नहीं करता; उसके लिए [Dialog](dialog.md) का उपयोग करें।

![स्क्रीन के निचले दाएँ कोने में Copy शीर्षक वाला एक टोस्ट (toast), जो 12 files copied कहता है](../../en/widgets/shots/toast.svg)

## मार्कअप में

टोस्ट तब बनाया जाता है जब कुछ होता है, इसलिए उसे घोषित करने के बजाय किसी हैंडलर से दिखाया जाता है। फिर भी कोई विंडो उसे अपनी एक जगह दे सकती है:

```nml
from navml.widgets.toast import Toast

#: A board with a toast pinned to its bottom right, shown while there is news.
Board:
    #: The last thing that happened; "" for nothing.
    property news: ""

    Toast:
        id: note
        visible: root.news != ""
        text: root.news
        title: "News"
        seconds: 0.0
        width: self.natural_width
        height: 3
        x: max(0, parent.width - self.width - 1)
        y: max(0, parent.height - 3)
```

`seconds: 0.0` घोषित टोस्ट को हमेशा के लिए रखता है। जो टोस्ट अपने आप चला जाता, वह ट्री से हटा दिया जाता, और मार्कअप के पास अगली बार दिखाने को कुछ न बचता।

## Python में

<!-- shot: 44x8 -->
```python
from navkit.reactive import bind
from navml.widgets.toast import Toast


def example() -> Toast:
    toast = Toast("12 files copied", title="Copy", seconds=0.0)  # 0: stays up, for the picture
    toast.height = bind(lambda t: 3)            # bound: the root sizes what it holds unless told
    toast.width = bind(lambda t: t.natural_width)
    toast.x = bind(lambda t: max(0, t.parent.width - t.width - 1) if t.parent else 0)
    toast.y = bind(lambda t: max(0, t.parent.height - t.height) if t.parent else 0)
    return toast
```

इसे उस विजेट में जोड़ें जिसके ऊपर यह दिखता है, आमतौर पर रूट में: `app.root.add(toast)`। इसकी ऊँचाई और चौड़ाई बाइंड की जाती हैं, असाइन नहीं, नहीं तो रूट का लेआउट इसे स्क्रीन जितना बड़ा कर देता है; आकार बदलने पर भी इसे कोने में रखने के लिए `x` और `y` को भी बाइंड करें। यह अपने `seconds` माउंट होने के समय से गिनता है, और उनके बीत जाने पर या क्लिक होने पर ख़ुद को हटा देता है; इसके बारे में जानने के लिए, ताकि टोस्ट का ढेर खिसककर भर जाए, `gone` को एक callable दें:

```python
from navkit.reactive import bind
from navml.widgets.toast import Toast


def show(root, text):
    toast = Toast(text, title="Done")                # five seconds, then gone
    toast.height = bind(lambda t: 3)
    toast.width = bind(lambda t: t.natural_width)
    toast.x, toast.y = 1, 1
    toast.gone = lambda t: print("gone:", t.text)
    return root.add(toast)
```

`dismiss()` किसी टोस्ट को तुरंत हटा देता है।

## प्रॉपर्टी

| प्रॉपर्टी | डिफ़ॉल्ट | यह क्या है |
|---|---|---|
| `text` | `""` | यह क्या कहता है, एक पंक्ति में। |
| `title` | `""` | ऊपरी किनारे पर, जैसे विंडो का शीर्षक होता है। |
| `seconds` | `5.0` (`TOAST_SECONDS`) | यह कितनी देर दिखता है; क्लिक होने तक के लिए `0.0` या उससे कम। एक float: `seconds=0` अस्वीकार किया जाता है। |
| `natural_width` | कंप्यूटेड | यह कितना चौड़ा होना चाहेगा: पाठ, दोनों ओर एक स्पेस और फ़्रेम के साथ, या शीर्षक की जगह। |
| `gone` | `None` | टोस्ट के चले जाने के बाद उसके साथ बुलाया जाता है। |

इसकी ऊँचाई 3 पंक्तियाँ है। इस पर बायाँ क्लिक इसे हटा देता है। इसके रंग स्टाइलशीट में `Toast` नियम के हैं, Navigator की थीम में टूलटिप वाले।

## यह भी देखें

- [लाइब्रेरी संदर्भ में `Toast`](../../../reference/navml/widgets/toast/toast.md#toast)
- [Tooltip](tooltip.md), दूसरा बॉक्स जो अपने आप आता-जाता है
- उत्तर की प्रतीक्षा करने वाले संदेश के लिए [Dialog](dialog.md)
