<!-- source: 10fdcd9cbfc8 -->
# MaskedLine

एक पंक्ति जिसके अंकों के स्थान तय हैं: तारीख़, समय, फ़ाइल मोड। विभाजक पंक्ति का हिस्सा हैं और उनके ऊपर टाइप नहीं किया जा सकता; केवल अंक जाता है, और वह भी केवल अंक के स्थान पर। इसके नीचे एक [InputLine](input-line.md) है, इसलिए यह वहीं बैठती है जहाँ इनपुट पंक्ति बैठती।

![एक संवाद बॉक्स में दो मास्क वाली पंक्तियाँ: एक तारीख़ और एक ऑक्टल फ़ाइल मोड](../../en/widgets/shots/masked-line.svg)

## मार्कअप में

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.label import Label
from navml.widgets.dialog.masked_line import MaskedLine

#: Set a file's date and mode.
StampDialog(Dialog):
    modal_width: 36
    modal_height: 11
    title: "Stamp"

    Label:
        x: 2
        y: 2
        width: 8
        text: "~D~ate"
        link: date

    MaskedLine:
        id: date
        x: 11
        y: 2
        width: 12
        mask: "99-99-9999"

    Label:
        x: 2
        y: 4
        width: 8
        text: "~M~ode"
        link: mode

    MaskedLine:
        id: mode
        x: 11
        y: 4
        width: 6
        mask: "9999"
        base: 8
```

`mask` आकार है: `9` अंक का स्थान है, `A` 12-घंटे के समय के `am`/`pm` के `a` या `p` का स्थान, और बाक़ी सब कुछ जैसा है वैसा पेंट किया जाता है और उसे लाँघ दिया जाता है। `mask_for("%d-%m-%Y")` (उसी मॉड्यूल में) एक `strftime` फ़ॉर्मेट से मास्क बनाता है।

## Python में

<!-- shot: 42x13 -->
```python
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.label import Label
from navml.widgets.dialog.masked_line import MaskedLine


def example() -> Dialog:
    dialog = Dialog(title="Stamp", modal_width=36, modal_height=11)
    date = MaskedLine(parent=dialog, x=11, y=2, width=12, mask="99-99-9999", value="31-12-1999")
    mode = MaskedLine(parent=dialog, x=11, y=4, width=6, mask="9999", base=8, value="0644")
    Label(parent=dialog, x=2, y=2, width=8, text="~D~ate", link=date)
    Label(parent=dialog, x=2, y=4, width=8, text="~M~ode", link=mode)
    return dialog
```

`value` पूरा पाठ है, विभाजकों सहित। ख़ाली पंक्ति तब तक ख़ाली रहती है जब तक कोई अंक नहीं डाला जाता; उसके बाद ख़ाली स्थान एक स्पेस होता है, इसलिए `value` को तारीख़ के रूप में पढ़ने से पहले जाँच लें।

## प्रॉपर्टी

| प्रॉपर्टी | डिफ़ॉल्ट | यह क्या है |
|---|---|---|
| `mask` | `""` | आकार: `9` अंक का स्थान, `A` `am`/`pm` का स्थान, बाक़ी सब शाब्दिक। |
| `base` | `10` | कोई स्थान कौन-से अंक लेता है, `0` से `base - 1` तक; फ़ाइल मोड के लिए आठ। |
| `page_keys` | `True` | क्या PgUp और PgDn स्थान को दस से बदलते हैं; बंद हो तो वे बाहर की ओर आगे भेज दिए जाते हैं। |
| `value` | `""` | पाठ, [InputLine](input-line.md) की तरह। |

## कुंजियाँ

| कुंजी | यह क्या करती है |
|---|---|
| एक अंक | कैरेट (caret) के नीचे वाले स्थान पर लिखता है; कैरेट अगले स्थान पर चला जाता है |
| `a`, `p` | `am`/`pm` स्थान सेट करता है, कैरेट कहीं भी हो |
| Left, Right, Home, End | स्थानों के बीच चलना |
| Up, Down | कैरेट के नीचे की संख्या को स्थान के मान से बदलना, हासिल आगे ले जाते हुए और चक्र में लौटते हुए |
| PgUp, PgDn | उसके दस गुने से बदलना |
| Delete, Backspace | कैरेट के नीचे का स्थान ख़ाली करना; फिर Backspace एक स्थान पीछे जाता है |
| Alt+Down | किसी [DateField](date-field.md) या [TimeField](time-field.md) में, उसके बटन का पिकर खोलता है |

संवाद बॉक्स की अपनी कुंजियों के सिवा हर दूसरी कुंजी अस्वीकार की जाती है, अक्षर और पेस्ट भी।

## यह भी देखें

- [लाइब्रेरी संदर्भ में `MaskedLine`](../../../reference/navml/widgets/dialog/masked_line/masked_line.md#maskedline)
- [MaskedField](masked-field.md), [DateField](date-field.md), [TimeField](time-field.md), [InputLine](input-line.md)
- [संवाद बॉक्स और कंट्रोल](../09-dialogs-and-controls.md)
