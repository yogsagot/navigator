<!-- source: 4c2eabd8dc21 -->
# Toast

क्षणिक सूचना: केही भयो, पृष्ठभूमिमा भइरहेको प्रतिलिपि सकियो भनेर भन्ने सानो फ्रेमसहितको बाकस, जुन केही सेकेन्डपछि वा क्लिक गर्दा आफैं जान्छ। यसले कहिल्यै किबोर्ड लिँदैन र कुनै उत्तर पर्खँदैन; त्यसका लागि [Dialog](dialog.md) प्रयोग गर्नुहोस्।

![स्क्रिनको तल दायाँ कुनामा 12 files copied भन्ने Copy शीर्षकको टोस्ट](../../en/widgets/shots/toast.svg)

## मार्कअपमा

टोस्ट केही हुँदा बनाइन्छ, त्यसैले यो घोषणा गरिनुको सट्टा ह्यान्डलरबाट देखाइन्छ। तैपनि विन्डोले यसलाई आफ्नै ठाउँ दिन सक्छ:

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

`seconds: 0.0` ले घोषणा गरिएको टोस्टलाई सधैंका लागि राख्छ। आफैं गएको टोस्ट ट्रीबाट हटाइन्थ्यो, र मार्कअपसँग अर्कोपटक देखाउन केही बाँकी रहँदैनथ्यो।

## Python मा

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

यसलाई यो जसमाथि देखिन्छ त्यो विजेटमा थप्नुहोस्, प्रायः रुटमा: `app.root.add(toast)`। यसको उचाइ र चौडाइ असाइन होइन, बाइन्ड गरिन्छ, नत्र रुटको लेआउटले यसलाई स्क्रिनजत्तिकै ठूलो बनाउँछ; आकार बदलिँदा पनि कुनामै राख्न `x` र `y` पनि बाइन्ड गर्नुहोस्। यसले माउन्ट भएदेखि आफ्ना `seconds` गन्छ, र ती बित्दा वा यसमा क्लिक गर्दा आफैंलाई हटाउँछ; त्यसबारे थाहा पाउन, टोस्टहरूको थाक मिलाउन, `gone` लाई कल गर्न मिल्ने वस्तु (callable) दिनुहोस्:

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

`dismiss()` ले टोस्टलाई तुरुन्तै हटाउँछ।

## प्रोपर्टीहरू

| प्रोपर्टी | पूर्वनिर्धारित | के हो |
|---|---|---|
| `text` | `""` | यसले भन्ने कुरा, एउटै लाइनमा। |
| `title` | `""` | माथिल्लो किनारामा, विन्डोको शीर्षकजस्तै। |
| `seconds` | `5.0` (`TOAST_SECONDS`) | यो कति समय देखिन्छ; क्लिक नगरेसम्मका लागि `0.0` वा कम। float: `seconds=0` अस्वीकार गरिन्छ। |
| `natural_width` | कम्प्युटेड | यो कति चौडा हुन चाहन्छ: दुवैतिर एक स्पेस र फ्रेमसहितको पाठ, वा शीर्षकलाई चाहिने ठाउँ। |
| `gone` | `None` | टोस्ट गइसकेपछि यसलाई साथमा लिएर कल गरिन्छ। |

यसको उचाइ 3 पङ्क्ति हो। यसमा बायाँ-क्लिक गर्दा यो हट्छ। यसका रङहरू स्टाइलसिटको `Toast` नियमका हुन्, Navigator का थिमहरूमा टुलटिपका।

## यो पनि हेर्नुहोस्

- [लाइब्रेरी सन्दर्भमा `Toast`](../../../reference/navml/widgets/toast/toast.md#toast)
- [Tooltip](tooltip.md), आफैं आउने र जाने अर्को बाकस
- उत्तर पर्खने सन्देशका लागि [Dialog](dialog.md)
