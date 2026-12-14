<!-- source: ab11515117ab -->
# CheckBoxes

एक-दूसरे से स्वतंत्र चालू/बंद बॉक्सों का एक कॉलम: Turbo Vision का `TCheckBoxes`। इसका `value` एक संख्या है, हर आइटम के लिए एक बिट, इसलिए तीन बॉक्स जिनमें पहला और अंतिम टिक किया गया हो, `0b101` पढ़े जाते हैं। यह एक [Cluster](cluster.md) है, जैसे [RadioButtons](radio-buttons.md) हैं।

![एक संवाद बॉक्स में तीन चेक बॉक्स, पहला और अंतिम टिक किए हुए, बीच वाला मिश्रित](../../en/widgets/shots/check-boxes.svg)

## मार्कअप में

```nml
from navml.widgets.dialog.check_boxes import CheckBoxes
from navml.widgets.dialog.dialog import Dialog

#: How to copy.
CopyOptions(Dialog):
    modal_width: 40
    modal_height: 10
    title: "Copy"

    CheckBoxes:
        id: options
        x: 2
        y: 2
        height: 3
        anchors:
            right: 2
        items: ["Copy ~a~ccess rights", "Follow ~l~inks", "~V~erify the copy"]
        tooltips: ["Keep the files' modes and owners", "", "Read each file back after writing it"]
```

टिक Python से एक संख्या के रूप में दें: `dialog.options.value = 0b101`।

## Python में

<!-- shot: 46x12 -->
```python
from navml.widgets.dialog.check_boxes import CheckBoxes
from navml.widgets.dialog.dialog import Dialog


def example() -> Dialog:
    dialog = Dialog(title="Copy", modal_width=40, modal_height=10)
    CheckBoxes(parent=dialog, x=2, y=2, width=36, height=3,
               items=["Copy ~a~ccess rights", "Follow ~l~inks", "~V~erify the copy"],
               value=0b101, mixed=0b010)
    return dialog
```

इसे बिट से या कैप्शन से वापस पढ़ें:

```python
from navml.widgets.dialog.check_boxes import CheckBoxes

options = CheckBoxes(items=["Copy ~a~ccess rights", "Follow ~l~inks"], value=0b01)
assert options.chosen(0) and not options.chosen(1)
assert options.checked == ("Copy access rights",)
```

`mixed` किसी बॉक्स को `[?]` दिखाता है, न चालू न बंद: एक ही संवाद बॉक्स जो कई ऐसी चीज़ों पर लागू हो जो आपस में मेल नहीं खातीं। ऐसा बिट `value` में बंद रहता है। एक बार दबाने पर वह चालू हो जाता है; `tristate` में मौजूद बिट फिर से `[?]` पर लौट सकता है।

## प्रॉपर्टी

| प्रॉपर्टी | डिफ़ॉल्ट | यह क्या है |
|---|---|---|
| `items` | `[]` | कैप्शन, हर एक में वैकल्पिक `~A~` अक्षर के साथ। |
| `value` | `0` | टिक किए गए बॉक्स, आइटम *i* के लिए बिट *i*। |
| `mixed` | `0` | वे बॉक्स जो `[?]` दिखाए जाते हैं। |
| `tristate` | `0` | वे बॉक्स जिन्हें दबाने पर वे फिर `[?]` पर लौट सकते हैं। |
| `sel` | `0` | वह आइटम जिस पर कीबोर्ड है; इसे हिलाने से कुछ टिक नहीं होता। |
| `enable_mask` | `-1` | वे आइटम जिन्हें बदला जा सकता है, हर एक का एक बिट; साफ़ किया गया बिट आइटम को धूसर कर देता है। |
| `tooltips` | `[]` | हर आइटम का टूलटिप, `items` के क्रम में। |
| `checked` | | टिक किए गए कैप्शन, उनके `~` चिह्नों के बिना (केवल पढ़ने के लिए)। |

`height` में जितनी पंक्तियाँ समाती हैं, उससे अधिक पंक्तियाँ अगले कॉलम में जाती हैं। चिह्न ऐप्लिकेशन के `--marks` (`[X]`, `[■]`...) या स्टाइल प्रॉपर्टी `look` के अनुसार होते हैं।

## कुंजियाँ

| कुंजी | यह क्या करती है |
|---|---|
| Up, Down, Home, End | आइटमों के बीच चलना |
| Left, Right | अगला कॉलम, जब कई कॉलम हों |
| Space | आइटम को टिक करना या टिक हटाना |
| Alt+अक्षर, अक्षर | उस आइटम को टिक करना या टिक हटाना जिसके कैप्शन में वह अक्षर चिह्नित है |

क्लिक करने से पॉइंटर के नीचे वाला आइटम टिक होता है।

## यह भी देखें

- [लाइब्रेरी संदर्भ में `CheckBoxes`](../../../reference/navml/widgets/dialog/check_boxes/check_boxes.md#checkboxes)
- [RadioButtons](radio-buttons.md), [Cluster](cluster.md), [GroupBox](group-box.md)
- [संवाद बॉक्स और कंट्रोल](../09-dialogs-and-controls.md)
