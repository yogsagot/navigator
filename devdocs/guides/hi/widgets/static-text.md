<!-- source: ca0c83f4b971 -->
# StaticText

पाठ का एक खंड जो पंक्तियों में लिपटता है और कभी कीबोर्ड नहीं लेता: Turbo Vision का `TStaticText`। संवाद बॉक्स के अपने शब्द इसमें जाते हैं। जो कैप्शन किसी कंट्रोल का हो और उसे फ़ोकस देता हो, वह इसके बजाय [Label](label.md) होता है।

![एक संवाद बॉक्स में स्थिर पाठ: लिपटा हुआ एक अनुच्छेद और बीच में रखी एक पंक्ति](../../en/widgets/shots/static-text.svg)

## मार्कअप में

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.static_text import StaticText

#: Say what the program is.
AboutDialog(Dialog):
    modal_width: 46
    modal_height: 12
    title: "About"
    buttons: "ok"

    StaticText:
        x: 2
        y: 2
        height: 3
        anchors:
            right: 2
        wrap: True
        text: "A two-panel file manager for POSIX terminals, in the manner of DOS Navigator."

    StaticText:
        x: 2
        y: 6
        anchors:
            right: 2
        align: "center"
        links: True
        text: "https://github.com/yogsagot/navigator"
```

`StaticText` एक पंक्ति ऊँचा होता है जब तक वह कुछ और न कहे: लिपटे पाठ के लिए इसे `height` दें।

## Python में

<!-- shot: 52x14 -->
```python
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.static_text import StaticText


def example() -> Dialog:
    dialog = Dialog(title="About", buttons="ok", modal_width=46, modal_height=12)
    StaticText(parent=dialog, x=2, y=2, width=42, height=3, wrap=True,
               text="A two-panel file manager for POSIX terminals, in the manner of DOS Navigator.")
    StaticText(parent=dialog, x=2, y=6, width=42, align="center", links=True,
               text="https://github.com/yogsagot/navigator")
    return dialog
```

यह जो कहता है उसे `text` असाइन करके बदलें; यह फिर से पेंट होता है।

## प्रॉपर्टी

| प्रॉपर्टी | डिफ़ॉल्ट | यह क्या है |
|---|---|---|
| `text` | `""` | पाठ। इसमें नई पंक्तियाँ और एक `~A~` भाग हो सकता है, जो शॉर्टकट रंग में पेंट होता है। |
| `align` | `"left"` | `left`, `center` या `right`, हर पंक्ति के लिए अलग से। |
| `wrap` | `False` | विजेट से लंबी पंक्ति को अगली पंक्ति पर तोड़ता है; बंद हो तो पंक्ति काट दी जाती है। |
| `links` | `False` | पाठ में `http://` या `https://` पते को ऐसे हाइपरलिंक के रूप में लिखता है जिसे टर्मिनल खोल सके। |

## यह भी देखें

- [लाइब्रेरी संदर्भ में `StaticText`](../../../reference/navml/widgets/dialog/static_text/static_text.md#statictext)
- [Label](label.md), [Button](button.md)
- [संवाद बॉक्स और कंट्रोल](../09-dialogs-and-controls.md)
