<!-- source: c5da391243bf -->
# InputLine

क्यारेटसहित सम्पादन गर्न मिल्ने पाठको एउटा लाइन: Turbo Vision को `TInputLine`। यो प्रायः संवाद बाकसमा बस्छ, धेरैजसो [Field](field.md) भित्र, जसले क्याप्सन र इतिहास बटन थप्छ।

![संवाद बाकसमा "readme.txt" राखेको इनपुट लाइन](../../en/widgets/shots/input-line.svg)

## मार्कअपमा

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

`value` लाई सुरुको मान दिइन्छ, कहिल्यै बाइन्ड गरिँदैन: विजेटले हरेक कुञ्जी थिचाइमा यसलाई असाइन गर्छ। सुरुको पाठ Python बाट दिनुहोस् (`dialog.new_name.value = "readme.txt"`) वा कन्स्ट्रक्टरको कुञ्जीशब्दको रूपमा।

## Python मा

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

पाठ `accept()` बाट वा संवाद बाकसले उत्तर दिएपछि फेरि पढ्नुहोस्: `name.value`।

## प्रोपर्टीहरू

| प्रोपर्टी | पूर्वनिर्धारित | के हो |
|---|---|---|
| `value` | `""` | पाठ। सुरुको मान दिइन्छ, कहिल्यै बाइन्ड गरिँदैन। |
| `max_length` | `0` | यसले स्वीकार्ने सबैभन्दा लामो पाठ; सीमा नराख्न `0`। |
| `password` | `False` | हरेक अक्षरलाई `*` को रूपमा देखाउँछ र यसको केही पनि कपी गर्दैन। |

## कुञ्जीहरू

| कुञ्जी | के गर्छ |
|---|---|
| Left, Right, Home, End | क्यारेट सार्छ; Ctrl+Left/Right ले शब्दअनुसार; Shift सँग, चयन गर्छ |
| Backspace, Delete | एउटा अक्षर, वा चयन, मेटाउँछ |
| Ctrl+Insert, Ctrl+C | चयन कपी गर्छ |
| Shift+Insert, Ctrl+V | टाँस्छ |
| Down | लाइनमा इतिहास भए, त्यो ड्रप गर्छ |

थिच्दा क्यारेट पोइन्टरमुनि पुग्छ, ड्र्याग गर्दा चयन हुन्छ र डबल-क्लिकले एउटा शब्द चयन गर्छ।

## यो पनि हेर्नुहोस्

- [लाइब्रेरी सन्दर्भमा `InputLine`](../../../reference/navml/widgets/dialog/input_line/input_line.md#inputline)
- [Field](field.md), [MaskedLine](masked-line.md), [HexLine](hex-line.md)
- [संवाद बाकस र कन्ट्रोलहरू](../09-dialogs-and-controls.md)
