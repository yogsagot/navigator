<!-- source: b45439e2b546 -->
# Spinner

एक सेल जो काम चलते रहने तक घूमता है: ऐसे काम के लिए जिसका अंत बताया नहीं जा सकता, ताकि *फ़ाइल पढ़ी जा रही है* कहता बॉक्स अटके हुए प्रोग्राम जैसा न लगे। स्क्रीन पर रहते हुए यह हर `interval` मिलीसेकंड पर अपने-आप आगे बढ़ता है।

![फ़ाइल पढ़ता एक बॉक्स, उसके संदेश के बगल में घूमता स्पिनर](../../en/widgets/shots/spinner.svg)

## मार्कअप में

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

## Python में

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

माउंट होने पर यह घूमना शुरू करता है और हटाए जाने पर रुक जाता है: हाथ से शुरू या बंद करने को कुछ नहीं। इसे स्थिर करने के लिए `interval` को `0` करें, या काम पूरा होने पर इसे छिपा दें (`visible`)।

## प्रॉपर्टी

| प्रॉपर्टी | डिफ़ॉल्ट | यह क्या है |
|---|---|---|
| `interval` | `100` | फ़्रेमों के बीच मिलीसेकंड; `0` या उससे कम इसे स्थिर कर देता है। |
| `frame` | `0` | कौन-सा फ़्रेम दिख रहा है; यह हमेशा बढ़ता रहता है, सेल इसे सेट की लंबाई के मॉड्यूलो से दिखाता है। |

| स्टाइल प्रॉपर्टी | डिफ़ॉल्ट | यह क्या है |
|---|---|---|
| `frames` | `auto` | वे अक्षर जिनसे होकर यह घूमता है: `auto` और `dos` (`▌▀▐▄`), `braille` (`⠋⠙⠹…`) या `ascii`। |

इसके अपने मान बनने के बाद असाइन किए जाते हैं (`spinner.interval = 0`), कीवर्ड के रूप में नहीं दिए जाते।

## यह भी देखें

- [लाइब्रेरी संदर्भ में `Spinner`](../../../reference/navml/widgets/spinner/spinner.md#spinner)
- [ProgressBar](progress-bar.md), ऐसे काम के लिए जिसकी लंबाई ज्ञात है
- [Timer](timer.md), जो उसी घड़ी पर चलता है
