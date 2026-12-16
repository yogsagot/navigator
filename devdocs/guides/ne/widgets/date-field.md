<!-- source: 9a294b3f4fbf -->
# DateField

एउटा क्याप्सन, मिति राख्ने एउटा लाइन र मिति छान्न पात्रो ड्रप गर्ने `▐↓▌` बटन: एउटा [Field](field.md), जसको इतिहास बटन [DateButton](date-button.md) हो। लाइन चाहिँ `date_format` ले दिएका ठाउँहरूमा अङ्कहरू भएको [MaskedLine](masked-line.md) हो।

![संवाद बाकसमा 15-03-2026 राखेको मिति फिल्ड](../../en/widgets/shots/date-field.svg)

## मार्कअपमा

```nml
from navml.widgets.dialog.date_field import DateField
from navml.widgets.dialog.dialog import Dialog

#: Ask when a task is due.
DueDialog(Dialog):
    modal_width: 40
    modal_height: 8
    title: "Due date"

    DateField:
        id: due
        x: 2
        y: 2
        width: 26
        height: 1
        label_text: "~D~ue on"
        label_width: 10
        date_format: "%d-%m-%Y"
```

[Field](field.md) भन्दा फरक, `DateField` को आफ्नै उचाइ हुँदैन: `height: 1` लेख्नुहोस्। `value` भनेको लाइनको पाठ हो, `date_format` को हिज्जेमा। यसलाई Python बाट सुरुको मान दिनुहोस् (`dialog.due.value = "15-03-2026"`) र त्यसरी नै फेरि पढ्नुहोस्; `datetime.datetime.strptime(value, format)` ले यसलाई मितिमा बदल्छ।

## Python मा

<!-- shot: 44x10 -->
```python
from navml.widgets.dialog.date_field import DateField
from navml.widgets.dialog.dialog import Dialog


def example() -> Dialog:
    dialog = Dialog(title="Due date", modal_width=40, modal_height=8)
    due = DateField(parent=dialog, x=2, y=2, width=26, height=1, label_text="~D~ue on", label_width=10,
                    date_format="%d-%m-%Y")
    due.value = "15-03-2026"    # an alias of the line's value: set once the field is built
    return dialog
```

## प्रोपर्टीहरू

| प्रोपर्टी | पूर्वनिर्धारित | के हो |
|---|---|---|
| `label_text` | `""` | एउटा `~A~` भाग भएको क्याप्सन। |
| `label_width` | `12` | लाइन सुरु हुनुअघि क्याप्सनले लिने स्तम्भ सङ्ख्या। |
| `date_format` | `"%d-%m-%Y"` | लाइनले मिति कसरी लेख्छ, `strftime` का निर्देशनहरूमा। |
| `value` | `""` | लाइनमा भएको पाठ (यसको `MaskedLine` को `value` को उपनाम)। |

यसका चाइल्डहरूका id हुन्छन्: `caption` ([Label](label.md)), `entry` ([MaskedLine](masked-line.md)) र `picker` ([DateButton](date-button.md))।

## कुञ्जीहरू

| कुञ्जी | के गर्छ |
|---|---|
| अङ्कहरू | ढाँचाले दिएका ठाउँहरूमाथि टाइप हुन्छन् |
| Up, Down | क्यारेटमुनिको ठाउँअनुसार मितिलाई एक कदम सार्छ: एक वा दस दिन, एक वा दस महिना, एकदेखि हजार वर्षसम्म |
| Alt+Down | पात्रो ड्रप गर्छ |
| Alt+अक्षर | क्याप्सनको चिन्ह लगाइएको अक्षरले लाइनमा फोकस लैजान्छ |

कदम सार्दा पात्रोले जस्तै अर्को एकाइमा सर्छ: `31-10-2026` मा एक दिन थप्दा `01-11-2026` हुन्छ।

## यो पनि हेर्नुहोस्

- [लाइब्रेरी सन्दर्भमा `DateField`](../../../reference/navml/widgets/dialog/date_field/date_field.md#datefield)
- [DateButton](date-button.md), [TimeField](time-field.md), [MaskedField](masked-field.md), [Field](field.md)
- [संवाद बाकस र कन्ट्रोलहरू](../09-dialogs-and-controls.md)
