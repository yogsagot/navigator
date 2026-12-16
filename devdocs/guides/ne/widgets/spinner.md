<!-- source: b45439e2b546 -->
# Spinner

काम चलिरहँदा घुम्ने एउटा सेल: अन्त्य कहिले हुन्छ भन्न नसकिने कामका लागि, ताकि *Reading file* भन्ने बाकस अड्किएको प्रोग्रामजस्तो नदेखियोस्। स्क्रिनमा रहँदासम्म यो हरेक `interval` मिलिसेकेन्डमा आफैँ अगाडि बढ्छ।

![फाइल पढिरहेको बाकस, यसको सन्देशको छेउमा घुमिरहेको स्पिनर](../../en/widgets/shots/spinner.svg)

## मार्कअपमा

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.static_text import StaticText
from navml.widgets.spinner import Spinner

#: Work of unknown length.
ReadingBox(Dialog):
    modal_width: 34
    modal_height: 5
    title: ""
    buttons: "none"

    Spinner:
        id: spinner
        x: 9
        y: 2
        width: 1
        height: 1

    StaticText:
        x: 11
        y: 2
        width: 20
        text: "Reading file"
```

## Python मा

<!-- shot: 40x10 -->
```python
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.static_text import StaticText
from navml.widgets.spinner import Spinner


def example() -> Dialog:
    dialog = Dialog(title="", buttons="none", modal_width=34, modal_height=5)
    Spinner(parent=dialog, x=9, y=2, width=1, height=1)
    StaticText(parent=dialog, x=11, y=2, width=20, text="Reading file")
    return dialog
```

यो माउन्ट हुँदा घुम्न सुरु गर्छ र हटाइँदा रोकिन्छ: हातले सुरु वा रोक्नुपर्ने केही छैन। यसलाई स्थिर राख्न `interval` लाई `0` मा सेट गर्नुहोस्, वा काम सकिएपछि यसलाई लुकाउनुहोस् (`visible`)।

## प्रोपर्टीहरू

| प्रोपर्टी | पूर्वनिर्धारित | के हो |
|---|---|---|
| `interval` | `100` | फ्रेमहरूबीचका मिलिसेकेन्ड; `0` वा त्योभन्दा कमले यसलाई स्थिर राख्छ। |
| `frame` | `0` | कुन फ्रेम देखिँदैछ; यो सधैँ माथि गनिरहन्छ, सेलले यसलाई सेटको लम्बाइको मोड्युलोमा देखाउँछ। |

| स्टाइल प्रोपर्टी | पूर्वनिर्धारित | के हो |
|---|---|---|
| `frames` | `auto` | यो घुम्दै देखाउने क्यारेक्टरहरू: `auto` र `dos` (`▌▀▐▄`), `braille` (`⠋⠙⠹…`) वा `ascii`। |

यसका आफ्नै मानहरू निर्माणपछि असाइन गरिन्छन् (`spinner.interval = 0`), कुञ्जीशब्दका रूपमा पठाइँदैनन्।

## यो पनि हेर्नुहोस्

- [लाइब्रेरी सन्दर्भमा `Spinner`](../../../reference/navml/widgets/spinner/spinner.md#spinner)
- लम्बाइ थाहा भएको कामका लागि [ProgressBar](progress-bar.md)
- [Timer](timer.md), जुन उही घडीमा चल्छ
