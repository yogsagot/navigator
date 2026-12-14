<!-- source: c5da391243bf -->
# InputLine

संपादन योग्य पाठ की एक पंक्ति, कैरेट (caret) के साथ: Turbo Vision का `TInputLine`। आमतौर पर यह किसी संवाद बॉक्स में रहती है, अक्सर किसी [Field](field.md) के भीतर, जो एक कैप्शन और एक हिस्ट्री बटन जोड़ता है।

![संवाद बॉक्स में एक इनपुट पंक्ति, जिसमें "readme.txt" है](../../en/widgets/shots/input-line.svg)

## मार्कअप में

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.input_line import InputLine
from navml.widgets.dialog.label import Label

#: Ask for a new name.
RenameDialog(Dialog):
    modal_width: 40
    modal_height: 8
    title: "Rename"

    Label:
        x: 2
        y: 2
        width: 10
        text: "~N~ew name"
        link: new_name

    InputLine:
        id: new_name
        x: 13
        y: 2
        anchors:
            right: 2
        max_length: 255
```

`value` को शुरुआती मान दिया जाता है, कभी बाइंड नहीं किया जाता: विजेट हर कीस्ट्रोक पर इसे असाइन करता है। शुरुआती पाठ Python से दें (`dialog.new_name.value = "readme.txt"`) या कंस्ट्रक्टर कीवर्ड के रूप में।

## Python में

<!-- shot: 44x10 -->
```python
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.input_line import InputLine
from navml.widgets.dialog.label import Label


def example() -> Dialog:
    dialog = Dialog(title="Rename", modal_width=40, modal_height=8)
    name = InputLine(parent=dialog, x=13, y=2, width=25, value="readme.txt", max_length=255)
    Label(parent=dialog, x=2, y=2, width=10, text="~N~ew name", link=name)
    return dialog
```

पाठ `accept()` से या संवाद बॉक्स के उत्तर देने के बाद वापस पढ़ें: `name.value`।

## प्रॉपर्टी

| प्रॉपर्टी | डिफ़ॉल्ट | यह क्या है |
|---|---|---|
| `value` | `""` | पाठ। शुरुआती मान दिया जाता है, कभी बाइंड नहीं किया जाता। |
| `max_length` | `0` | सबसे लंबा पाठ जो यह स्वीकार करती है; कोई सीमा न हो तो `0`। |
| `password` | `False` | हर वर्ण को `*` के रूप में दिखाती है और उसमें से कुछ भी कॉपी नहीं करती। |

## कुंजियाँ

| कुंजी | यह क्या करती है |
|---|---|
| Left, Right, Home, End | कैरेट ले जाती हैं; Ctrl+Left/Right शब्दों के अनुसार; Shift के साथ, चयन करती हैं |
| Backspace, Delete | एक वर्ण, या चयन, मिटाती हैं |
| Ctrl+Insert, Ctrl+C | चयन कॉपी करती हैं |
| Shift+Insert, Ctrl+V | पेस्ट करती हैं |
| Down | हिस्ट्री की सूची खोलती है, जब पंक्ति में हिस्ट्री हो |

दबाने से कैरेट पॉइंटर के नीचे आ जाता है, खींचने से चयन होता है और डबल क्लिक एक शब्द चुनता है।

## यह भी देखें

- [लाइब्रेरी संदर्भ में `InputLine`](../../../reference/navml/widgets/dialog/input_line/input_line.md#inputline)
- [Field](field.md), [MaskedLine](masked-line.md), [HexLine](hex-line.md)
- [संवाद बॉक्स और कंट्रोल](../09-dialogs-and-controls.md)
