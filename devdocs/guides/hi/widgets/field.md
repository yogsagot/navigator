<!-- source: 42c4982f6bf9 -->
# Field

एक कैप्शन और वह पंक्ति जिसका वह नाम बताता है, अगल-बगल, साथ में एक वैकल्पिक `▐↓▌` बटन जो पहले टाइप की गई पंक्तियों की सूची खोलता है: एक पंक्ति में एक [Label](label.md), एक [InputLine](input-line.md) और एक [History](history-list.md) बटन। अधिकांश संवाद बॉक्स पाठ की एक पंक्ति इसी तरह माँगते हैं।

![संवाद बॉक्स में दो फ़ील्ड, पहले के साथ हिस्ट्री बटन](../../en/widgets/shots/field.svg)

## मार्कअप में

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.field import Field

#: Connect to a server.
ConnectDialog(Dialog):
    modal_width: 50
    modal_height: 11
    title: "Connect"

    Field:
        id: host
        y: 2
        anchors:
            left: 2
            right: 2
        label_text: "~H~ost"
        label_width: 8
        history_id: "connect_host"

    Field:
        id: user
        y: 4
        anchors:
            left: 2
            right: 2
        label_text: "~U~ser"
        label_width: 8
```

फ़ील्ड एक पंक्ति ऊँचा होता है; `height: 1` न लिखें। एक ही `history_id` वाले फ़ील्डों में टाइप की गई पंक्तियाँ उन सभी में पेश की जाती हैं; OK पंक्ति को दर्ज करता है, Cancel नहीं करता।

## Python में

<!-- shot: 56x13 -->
```python
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.field import Field


def example() -> Dialog:
    dialog = Dialog(title="Connect", modal_width=50, modal_height=11)
    host = Field(parent=dialog, x=2, y=2, width=46, label_text="~H~ost", label_width=8,
                 history_id="connect_host")
    host.value = "example.org"
    user = Field(parent=dialog, x=2, y=4, width=46, label_text="~U~ser", label_width=8)
    user.choices = ["root", "juris"]          # a fixed list instead of a history
    return dialog
```

`value` दोनों दिशाओं में भीतर की पंक्ति (`field.entry.value`) तक पहुँचता है; इसे `accept()` से पढ़ें।

## प्रॉपर्टी

| प्रॉपर्टी | डिफ़ॉल्ट | यह क्या है |
|---|---|---|
| `value` | `""` | पंक्ति में पाठ (`entry.value` का उपनाम)। |
| `label_text` | `""` | कैप्शन, एक `~A~` खंड के साथ। |
| `label_width` | `12` | पंक्ति शुरू होने से पहले कैप्शन जितने कॉलम लेता है। |
| `history_id` | `""` | वह हिस्ट्री जिसमें पंक्ति याद रखी जाती है; इसका नाम देने पर `▐↓▌` बटन दिखता है, जो तीन कॉलम लेता है। |
| `choices` | `[]` | एक स्थिर सूची, जिसे बटन हिस्ट्री की जगह खोलता है। |
| `key` | `""` | फ़ील्ड नाम से क्या संपादित करता है, उस पृष्ठ के लिए जो अपने फ़ील्ड भरता और इकट्ठा करता है। |

इसके भागों की id हैं: `caption` (`Label`), `entry` (`InputLine`) और `history` (बटन)।

## कुंजियाँ

| कुंजी | यह क्या करती है |
|---|---|
| Alt+अक्षर | कीबोर्ड को पंक्ति में ले जाती है; अक्षर वही है जिसे कैप्शन चिह्नित करता है |
| Down | हिस्ट्री या विकल्पों की सूची खोलती है |

बाकी हर कुंजी [InputLine](input-line.md) की है।

## यह भी देखें

- [लाइब्रेरी संदर्भ में `Field`](../../../reference/navml/widgets/dialog/field/field.md#field)
- [InputLine](input-line.md), [Label](label.md), [HistoryList](history-list.md), [MaskedField](masked-field.md)
- [संवाद बॉक्स और कंट्रोल](../09-dialogs-and-controls.md)
