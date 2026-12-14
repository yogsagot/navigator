<!-- source: b17231b80132 -->
# Label

बगल वाले कंट्रोल का कैप्शन: Turbo Vision का `TLabel`। इसका चिह्नित अक्षर, या इस पर क्लिक, कीबोर्ड को उस कंट्रोल में ले जाता है जिसका नाम इसका `link` बताता है, और जब तक उस कंट्रोल के पास कीबोर्ड रहता है, यह हाइलाइट रहता है।

![एक संवाद बॉक्स में दो इनपुट पंक्तियों के बगल में दो लेबल](../../en/widgets/shots/label.svg)

## मार्कअप में

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.input_line import InputLine
from navml.widgets.dialog.label import Label

#: Ask for a user and a host.
LoginDialog(Dialog):
    modal_width: 40
    modal_height: 10
    title: "Log in"

    Label:
        x: 2
        y: 2
        width: 8
        text: "~U~ser"
        link: user

    InputLine:
        id: user
        x: 11
        y: 2
        anchors:
            right: 2

    Label:
        x: 2
        y: 4
        width: 8
        text: "~H~ost"
        link: host

    InputLine:
        id: host
        x: 11
        y: 4
        anchors:
            right: 2
```

`link` उसी दस्तावेज़ का एक `id` लेता है। कैप्शन और उसकी पंक्ति का साथ-साथ होना इतना आम है कि उसका अपना विजेट है: [Field](field.md)।

## Python में

<!-- shot: 46x12 -->
```python
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.input_line import InputLine
from navml.widgets.dialog.label import Label


def example() -> Dialog:
    dialog = Dialog(title="Log in", modal_width=40, modal_height=10)
    user = InputLine(parent=dialog, x=11, y=2, width=27, value="juris")
    host = InputLine(parent=dialog, x=11, y=4, width=27)
    Label(parent=dialog, x=2, y=2, width=8, text="~U~ser", link=user)
    Label(parent=dialog, x=2, y=4, width=8, text="~H~ost", link=host)
    return dialog
```

## प्रॉपर्टी

| प्रॉपर्टी | डिफ़ॉल्ट | यह क्या है |
|---|---|---|
| `text` | `""` | कैप्शन, जिसमें एक `~A~` हिस्सा उस अक्षर को चिह्नित करता है जो इस तक पहुँचता है। |
| `align` | `"left"` | `left`, `center` या `right`। |
| `link` | `None` | वह कंट्रोल जिसका यह कैप्शन है; मार्कअप में, उसी दस्तावेज़ का एक `id`। |

## कुंजियाँ

| कुंजी | यह क्या करती है |
|---|---|
| Alt+अक्षर | कीबोर्ड को लिंक किए गए कंट्रोल में ले जाती है; अक्षर वही है जिसे `~` चिह्नित करता है |

लेबल पर क्लिक भी यही करता है। लेबल स्वयं कभी कीबोर्ड नहीं लेता।

## यह भी देखें

- [लाइब्रेरी संदर्भ में `Label`](../../../reference/navml/widgets/dialog/label/label.md#label)
- [Field](field.md), [StaticText](static-text.md), [InputLine](input-line.md)
- [संवाद बॉक्स और कंट्रोल](../09-dialogs-and-controls.md)
