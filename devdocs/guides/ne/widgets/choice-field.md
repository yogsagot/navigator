<!-- source: 5cc31465d886 -->
# ChoiceField

एउटै पङ्क्तिमा क्याप्सन, एउटा [ChoiceLine](choice-line.md) र यसका छनोटहरू ड्रप गर्ने `▐↓▌` बटन: मान एउटा स्थिर सूचीमध्ये एउटा मात्र हुन सक्ने [Field](field.md)। केवल मार्कअपमा लेखिएको, तीनवटाको एउटा `HorizontalLayout`।

![संवाद बाकसमा दुईवटा छनोट फिल्ड, मालिक "root" र समूह "staff"](../../en/widgets/shots/choice-field.svg)

## मार्कअपमा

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

## Python मा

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

`value` र `choices` लाइन र बटनका उपनाम (alias) हुन्, त्यसैले कल गर्नेले कहिल्यै भित्र पस्नु पर्दैन: `dialog.owner.value`। उपनाम आफ्नो लक्ष्यसम्म फिल्डले आफ्ना चाइल्डहरू बनाएपछि मात्र पुग्छ, त्यसैले तिनलाई कन्स्ट्रक्टरको कुञ्जीशब्दका रूपमा होइन, बनाइसकेपछि सेट गर्नुहोस्।

## प्रोपर्टीहरू

| प्रोपर्टी | पूर्वनिर्धारित | के हो |
|---|---|---|
| `label_text` | `""` | क्याप्सन, जसमा एउटा `~A~` अक्षरले लाइनमा फोकस ल्याउँछ। |
| `label_width` | `12` | लाइनअघि क्याप्सनले लिने स्तम्भहरू। |
| `value` | `""` | लाइनको पाठ: `choices` मध्ये एउटा, वा सुरुमा जे दिइएको थियो त्यो। |
| `choices` | `[]` | बटनले ड्रप गर्ने कुरा। |
| `key` | `""` | यसले नामद्वारा के सम्पादन गर्छ, आफ्ना फिल्डहरू भर्ने र सङ्कलन गर्ने पृष्ठका लागि। |

यो एक पङ्क्ति अग्लो हुन्छ; यसमुनि `height: 1` नलेख्नुहोस्। यसका चाइल्डहरू `caption`, `entry` र `history` हुन्।

## कुञ्जीहरू

[ChoiceLine](choice-line.md) का जस्तै: Tab, Shift+Tab, Esc, Up, Down र Alt+अक्षरबाहेक हरेक कुञ्जीले सूची ड्रप गर्छ, र छापिने कुञ्जीले त्यसमा खोज्छ। Alt र क्याप्सनको अक्षरले किबोर्डलाई लाइनमा राख्छ।

## यो पनि हेर्नुहोस्

- [लाइब्रेरी सन्दर्भमा `ChoiceField`](../../../reference/navml/widgets/dialog/choice_field/choice_field.md#choicefield)
- [ChoiceLine](choice-line.md), [Field](field.md), [DropDown](drop-down.md)
- [संवाद बाकस र कन्ट्रोलहरू](../09-dialogs-and-controls.md)
