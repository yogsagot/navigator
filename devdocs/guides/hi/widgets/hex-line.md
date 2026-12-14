<!-- source: 3ba862d1356b -->
# HexLine

किसी दूसरी पंक्ति के पाठ के बाइट, हेक्स जोड़ियों के रूप में, हेक्स के रूप में संपादित: DOS Navigator का `THexLine`, जिसे व्यूअर का *खोजें* बॉक्स *खोजें* फ़ील्ड के नीचे रखता है। यह उस [InputLine](input-line.md) का पाठ दिखाता और संपादित करता है जिसका नाम इसका `link` बताता है; किसी में भी टाइप करने से दोनों बदलते हैं।

![एक संवाद बॉक्स जिसमें एक पाठ पंक्ति है और उसके नीचे वही पाठ हेक्स बाइट के रूप में](../../en/widgets/shots/hex-line.svg)

## मार्कअप में

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.hex_line import HexLine
from navml.widgets.dialog.input_line import InputLine
from navml.widgets.dialog.label import Label

#: Search for text or bytes.
SearchDialog(Dialog):
    modal_width: 48
    modal_height: 11
    title: "Find"

    Label:
        x: 2
        y: 2
        width: 6
        text: "~T~ext"
        link: text

    InputLine:
        id: text
        x: 9
        y: 2
        anchors:
            right: 2

    Label:
        x: 2
        y: 4
        width: 6
        text: "~H~ex"
        link: bytes

    HexLine:
        id: bytes
        x: 9
        y: 4
        height: 1
        anchors:
            right: 2
        link: text
```

## Python में

<!-- shot: 54x13 -->
```python
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.hex_line import HexLine
from navml.widgets.dialog.input_line import InputLine
from navml.widgets.dialog.label import Label


def example() -> Dialog:
    dialog = Dialog(title="Find", modal_width=48, modal_height=11)
    text = InputLine(parent=dialog, x=9, y=2, width=37, value="Navigator")
    hexes = HexLine(parent=dialog, x=9, y=4, width=37, height=1, link=text)
    Label(parent=dialog, x=2, y=2, width=6, text="~T~ext", link=text)
    Label(parent=dialog, x=2, y=4, width=6, text="~H~ex", link=hexes)
    return dialog
```

`data` बाइट रखता है। वे `encoding` में पाठ हैं, लेकिन हेक्स संपादन ऐसे बाइट बना सकता है जो उसमें कोई पाठ नहीं हैं (UTF-8 में `FF`): `data` उन्हें रखता है, और पाठ पंक्ति जो डिकोड नहीं होता उसके लिए `U+FFFD` दिखाती है। जब आपको बाइट चाहिए हों, तो पाठ नहीं, `data` पढ़ें।

## प्रॉपर्टी

| प्रॉपर्टी | डिफ़ॉल्ट | यह क्या है |
|---|---|---|
| `link` | `None` | वह `InputLine` जिसका पाठ यह दिखाता है; मार्कअप में, उसी दस्तावेज़ का एक `id`। |
| `encoding` | `"utf-8"` | बाइट में पाठ किस एन्कोडिंग में है। |
| `data` | `b""` | बाइट, हर संपादन पर पूरे बदले जाते हैं। |
| `cursor` | `0` | वह बाइट जिस पर कर्सर है। |
| `low` | `False` | क्या कर्सर बाइट के निचले निबल पर है। |

## कुंजियाँ

| कुंजी | यह क्या करती है |
|---|---|
| `0`-`9`, `A`-`F` | ऊपरी निबल सेट करती है, फिर निचला, फिर आगे बढ़ती है; अंत के बाद पहले एक `00` बाइट जोड़ा जाता है |
| Left, Right | एक निबल आगे या पीछे |
| Backspace | पहले वाला बाइट मिटाती है (निचले निबल पर होने पर कर्सर वाला) |
| Delete | कर्सर वाला बाइट मिटाती है |
| Up | पिछला कंट्रोल, Shift+Tab की तरह |

कोई भी दूसरी छपने योग्य कुंजी निगल ली जाती है। Tab, Enter और Esc संवाद बॉक्स के हैं। दोनों कर्सर एक-दूसरे का अनुसरण करते हैं, और दर्पण की गई स्क्रीन पर भी पंक्ति बाएँ से दाएँ रहती है।

## यह भी देखें

- [लाइब्रेरी संदर्भ में `HexLine`](../../../reference/navml/widgets/dialog/hex_line/hex_line.md#hexline)
- [InputLine](input-line.md), [MaskedLine](masked-line.md)
- [संवाद बॉक्स और कंट्रोल](../09-dialogs-and-controls.md)
