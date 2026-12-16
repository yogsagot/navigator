<!-- source: b17231b80132 -->
# Label

छेउको कन्ट्रोलसँग सम्बन्धित क्याप्सन: Turbo Vision को `TLabel`। यसको चिन्ह लगाइएको अक्षरले, वा यसमा गरिएको क्लिकले, किबोर्डलाई यसको `link` ले नाम दिएको कन्ट्रोलमा राख्छ, र त्यो कन्ट्रोलसँग किबोर्ड रहुन्जेल यो उज्यालो हुन्छ।

![संवाद बाकसमा दुईवटा इनपुट लाइनको छेउमा दुईवटा लेबल](../../en/widgets/shots/label.svg)

## मार्कअपमा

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

`link` ले उही डकुमेन्टको एउटा `id` लिन्छ। क्याप्सन र यसको लाइन छेउछेउमा हुनु यति सामान्य छ कि यसको आफ्नै विजेट छ: [Field](field.md)।

## Python मा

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

## प्रोपर्टीहरू

| प्रोपर्टी | पूर्वनिर्धारित | के हो |
|---|---|---|
| `text` | `""` | क्याप्सन, जसमा एउटा `~A~` ले यहाँ पुग्ने अक्षर चिनाउँछ। |
| `align` | `"left"` | `left`, `center` वा `right`। |
| `link` | `None` | यो क्याप्सन सम्बन्धित कन्ट्रोल; मार्कअपमा, उही डकुमेन्टको एउटा `id`। |

## कुञ्जीहरू

| कुञ्जी | के गर्छ |
|---|---|
| Alt+अक्षर | किबोर्डलाई लिङ्क गरिएको कन्ट्रोलमा राख्छ, अक्षर चाहिँ `~` ले चिनाएको |

लेबलमा क्लिक गर्दा पनि त्यही हुन्छ। लेबल आफैँले कहिल्यै किबोर्ड लिँदैन।

## यो पनि हेर्नुहोस्

- [लाइब्रेरी सन्दर्भमा `Label`](../../../reference/navml/widgets/dialog/label/label.md#label)
- [Field](field.md), [StaticText](static-text.md), [InputLine](input-line.md)
- [संवाद बाकस र कन्ट्रोलहरू](../09-dialogs-and-controls.md)
