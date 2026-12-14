<!-- source: 9c2100ae9b4a -->
# Tooltip

वह बॉक्स जिसमें विजेट का `tooltip` दिखाया जाता है: जब माउस किसी ऐसे विजेट पर रुका हो जिसका टूलटिप है, तो navkit पॉइंटर के बगल में एक बॉक्स दिखाता है, और अगले इनपुट पर उसे हटा देता है। Shift+F11 वहाँ का टूलटिप दिखाता है जहाँ कीबोर्ड है, उस टर्मिनल के लिए जो रुके हुए पॉइंटर की सूचना नहीं देता, और उनके लिए जो माउस तक हाथ नहीं बढ़ाते। पाठ आप देते हैं; बॉक्स ऐप्लिकेशन बनाता है।

![एक संवाद बॉक्स जिसका दूसरा चेक बॉक्स फ़ोकस में है, और उसका टूलटिप उसके नीचे दिख रहा है](../../en/widgets/shots/tooltip.svg)

## मार्कअप में

`tooltip` हर विजेट की प्रॉपर्टी है, इसलिए विजेट जहाँ भी घोषित हो वहाँ यह एक पंक्ति है:

```nml
from navml.widgets.dialog.check_boxes import CheckBoxes
from navml.widgets.dialog.dialog import Dialog

#: Copy's options, each explained by a tooltip.
CopyOptions(Dialog):
    modal_width: 40
    modal_height: 9
    title: "Copy"
    buttons: "ok"

    CheckBoxes:
        x: 3
        y: 2
        width: 34
        height: 2
        items: ["~K~eep dates", "Copy ~a~ccess rights"]
        tooltips: ["The copy gets the original's times", "Owner, group and mode as the original's"]
        tooltip: "How the copies are made"
```

क्लस्टर हर आइटम का एक टूलटिप लेता है (`tooltips`); जिस आइटम का टूलटिप नहीं है वह क्लस्टर का अपना `tooltip` दिखाता है। जिस विजेट का कोई टूलटिप नहीं है वह वही दिखाता है जो टूलटिप वाला सबसे निकट का पूर्वज कहता है।

## Python में

<!-- shot: 60x11 -->
```python
from navml.widgets.dialog.check_boxes import CheckBoxes
from navml.widgets.dialog.dialog import Dialog


def example() -> Dialog:
    dialog = Dialog(title="Copy", buttons="ok", modal_width=40, modal_height=9)
    options = CheckBoxes(parent=dialog, x=3, y=2, width=34, height=2,
                         items=["~K~eep dates", "Copy ~a~ccess rights"])
    options.tooltips = ["The copy gets the original's times", "Owner, group and mode as the original's"]
    options.tooltip = "How the copies are made"
    return dialog
```

चित्र दूसरे चेक बॉक्स पर Shift+F11 दबाने का है: `app.show_focus_tooltip()` कोड से यही करता है। जो विजेट कई चीज़ें पेंट करता है वह स्थान के अनुसार उत्तर देता है, `tooltip_at(x, y)` ओवरराइड करके, और `tooltip_anchor()` से बताता है कि उनमें कीबोर्ड कहाँ है:

```python
from navkit.widget import Widget


class Ruler(Widget):
    def tooltip_at(self, x: int, y: int) -> str:
        return f"Column {x + 1}"

    def tooltip_anchor(self) -> tuple[int, int]:
        return (0, 0)
```

## टूलटिप में कुंजियाँ

साधारण स्ट्रिंग जैसी है वैसी दिखाई जाती है, टिल्ड समेत, इसलिए किसी पाथ को कभी एस्केप करने की ज़रूरत नहीं होती। किसी कुंजी को टूलटिप के `key` रंग में अलग दिखाने के लिए, पाठ `with_keys` से बनाएँ, जो उसे `Markup` बना देता है:

```python
from navkit.tooltip import lines, plain, with_keys

text = with_keys("Close the window", "Ctrl-F4")
assert plain(text) == "Close the window (Ctrl-F4)"
both = lines(text, "Nothing to close")      # a line each
assert plain(both) == "Close the window (Ctrl-F4)\nNothing to close"
```

## प्रॉपर्टी

| किसी भी विजेट पर | यह क्या है |
|---|---|
| `tooltip` | इस पर माउस रुकने पर क्या दिखता है; किसी के लिए नहीं तो `""`। |
| `tooltip_passes` | अपना कोई टूलटिप न होने पर, क्या यह अपने पूर्वजों को उत्तर देने देता है। सूची के स्क्रॉल बार पर `False`। |
| `tooltip_at(x, y)` | इसके अपने निर्देशांकों के किसी बिंदु पर टूलटिप: `tooltip`, जब तक ओवरराइड न किया जाए। |
| `tooltip_anchor()` | इसमें कीबोर्ड कहाँ है, Shift+F11 के लिए: कैरेट, नहीं तो कोना। |

| ऐप्लिकेशन पर | यह क्या है |
|---|---|
| `tooltip_delay` | बॉक्स दिखने से पहले पॉइंटर कितने मिलीसेकंड रुकता है। |
| `show_focus_tooltip()` | कीबोर्ड का टूलटिप अभी दिखाता है; जहाँ कोई न हो वहाँ `False`। |

`Tooltip` विजेट के अपने `text` (हर पंक्ति के लिए एक `\n`) और `anchor`, पॉइंटर का सेल, होते हैं। यह ख़ुद को anchor से एक सेल नीचे और दाएँ रखता है, या जहाँ यह किनारे से बाहर जाता वहाँ उसके बाएँ या ऊपर, और स्क्रीन से चौड़ी पंक्तियों को लपेटता है। इसका `::key` पार्ट `Markup` में बताई गई कुंजियों को रंग देता है।

## यह भी देखें

- [लाइब्रेरी संदर्भ में `Tooltip`](../../../reference/navkit/tooltip.md#tooltip)
- [Toast](toast.md), एक बॉक्स जो अपने आप चला जाता है
- [Widget](widget.md), जहाँ `tooltip` घोषित है
