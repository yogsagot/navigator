<!-- source: 5cc31465d886 -->
# ChoiceField

एक पंक्ति में एक कैप्शन, एक [ChoiceLine](choice-line.md) और `▐↓▌` बटन जो उसके विकल्पों की सूची खोलता है: एक [Field](field.md) जिसका मान एक स्थिर सूची में से केवल एक हो सकता है। केवल मार्कअप, तीन विजेट का एक `HorizontalLayout`।

![एक संवाद बॉक्स में दो चॉइस फ़ील्ड, owner "root" और group "staff"](../../en/widgets/shots/choice-field.svg)

## मार्कअप में

```nml
from navml.widgets.dialog.choice_field import ChoiceField
from navml.widgets.dialog.dialog import Dialog

#: Give a file to another user and group.
OwnerDialog(Dialog):
    modal_width: 44
    modal_height: 10
    title: "Owner"

    ChoiceField:
        id: owner
        y: 2
        anchors:
            left: 2
            right: 2
        label_text: "~O~wner"
        label_width: 8
        choices: ["root", "daemon", "www-data", "nobody"]

    ChoiceField:
        id: group
        y: 4
        anchors:
            left: 2
            right: 2
        label_text: "~G~roup"
        label_width: 8
        choices: ["root", "staff", "users"]
```

## Python में

<!-- shot: 50x12 -->
```python
from navml.widgets.dialog.choice_field import ChoiceField
from navml.widgets.dialog.dialog import Dialog


def example() -> Dialog:
    dialog = Dialog(title="Owner", modal_width=44, modal_height=10)
    owner = ChoiceField(parent=dialog, x=2, y=2, width=40, label_text="~O~wner", label_width=8)
    owner.choices = ["root", "daemon", "www-data", "nobody"]
    owner.value = "root"
    group = ChoiceField(parent=dialog, x=2, y=4, width=40, label_text="~G~roup", label_width=8)
    group.choices = ["root", "staff", "users"]
    group.value = "staff"
    return dialog
```

`value` और `choices` पंक्ति और बटन की प्रॉपर्टी के उपनाम (alias) हैं, इसलिए कॉल करने वाले को कभी भीतर नहीं पहुँचना पड़ता: `dialog.owner.value`। उपनाम अपने लक्ष्य तक तभी पहुँचता है जब फ़ील्ड अपने चाइल्ड बना चुका हो, इसलिए इन्हें बनाने के बाद सेट करें, कंस्ट्रक्टर कीवर्ड के रूप में नहीं।

## प्रॉपर्टी

| प्रॉपर्टी | डिफ़ॉल्ट | यह क्या है |
|---|---|---|
| `label_text` | `""` | कैप्शन, जिसमें एक `~A~` अक्षर पंक्ति पर फ़ोकस लाता है। |
| `label_width` | `12` | पंक्ति से पहले कैप्शन द्वारा लिए गए कॉलम। |
| `value` | `""` | पंक्ति का पाठ: `choices` में से एक, या जिससे इसे शुरू में भरा गया था। |
| `choices` | `[]` | बटन द्वारा खोली जाने वाली सूची में क्या है। |
| `key` | `""` | यह नाम से क्या संपादित करता है, उस पृष्ठ के लिए जो अपने फ़ील्ड भरता और इकट्ठा करता है। |

यह एक पंक्ति ऊँचा है; इसके नीचे `height: 1` न लिखें। चाइल्ड `caption`, `entry` और `history` हैं।

## कुंजियाँ

[ChoiceLine](choice-line.md) की तरह: Tab, Shift+Tab, Esc, Up, Down और Alt+अक्षर को छोड़कर हर कुंजी सूची खोलती है, और छपने योग्य कुंजी उसमें खोजती है। Alt और कैप्शन का अक्षर कीबोर्ड को पंक्ति में ले आते हैं।

## यह भी देखें

- [लाइब्रेरी संदर्भ में `ChoiceField`](../../../reference/navml/widgets/dialog/choice_field/choice_field.md#choicefield)
- [ChoiceLine](choice-line.md), [Field](field.md), [DropDown](drop-down.md)
- [संवाद बॉक्स और कंट्रोल](../09-dialogs-and-controls.md)
