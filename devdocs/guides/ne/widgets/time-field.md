<!-- source: 2238d4e7a151 -->
# TimeField

एउटा क्याप्सन, समय राख्ने लाइन र त्यहाँबाट समय छान्न घडीको मुहार ड्रप गर्ने `▐↓▌` बटन: एउटा [Field](field.md), जसको इतिहास बटन [TimeButton](time-button.md) हो। लाइन एउटा [MaskedLine](masked-line.md) हो, जसमा `time_format` ले दिएका ठाउँहरूमा अङ्कहरू हुन्छन्।

![संवाद बाकसमा 09:30:00 राखेको समय फिल्ड](../../en/widgets/shots/time-field.svg)

## मार्कअपमा

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.time_field import TimeField

#: Ask when the alarm rings.
AlarmDialog(Dialog):
    modal_width: 40
    modal_height: 8
    title: "Alarm"

    TimeField:
        id: rings
        x: 2
        y: 2
        width: 24
        height: 1
        label_text: "~R~ings at"
        label_width: 10
        time_format: "%H:%M:%S"
```

[DateField](date-field.md) जस्तै, `TimeField` को आफ्नै उचाइ हुँदैन: `height: 1` लेख्नुहोस्। `value` लाइनको पाठ हो, `time_format` ले लेख्ने तरिकामा; फिल्ड बनेपछि यसलाई सेट गर्नुहोस्।

१२-घण्टे ढाँचा (`%I:%M %p`) `am`/`pm` सहित पढिन्छ र लेखिन्छ; `%S` नभएको ढाँचाले घडीको मुहारबाट पनि सेकेन्ड हटाउँछ।

## Python मा

<!-- shot: 44x10 -->
```python
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.time_field import TimeField


def example() -> Dialog:
    dialog = Dialog(title="Alarm", modal_width=40, modal_height=8)
    rings = TimeField(parent=dialog, x=2, y=2, width=24, height=1, label_text="~R~ings at", label_width=10,
                      time_format="%H:%M:%S")
    rings.value = "09:30:00"    # an alias of the line's value: set once the field is built
    return dialog
```

## प्रोपर्टीहरू

| प्रोपर्टी | पूर्वनिर्धारित | के हो |
|---|---|---|
| `label_text` | `""` | क्याप्सन, एउटा `~A~` अंशसहित। |
| `label_width` | `12` | लाइन सुरु हुनुअघि क्याप्सनले कति स्तम्भ लिन्छ। |
| `time_format` | `"%H:%M:%S"` | लाइनले समय कसरी लेख्छ, `strftime` का निर्देशनहरूमा। |
| `value` | `""` | लाइनमा रहेको पाठ (यसको `MaskedLine` को `value` को उपनाम)। |

यसका चाइल्डहरूका id हुन्छन्: `caption` ([Label](label.md)), `entry` ([MaskedLine](masked-line.md)) र `picker` ([TimeButton](time-button.md))।

## कुञ्जीहरू

| कुञ्जी | के गर्छ |
|---|---|
| अङ्कहरू | ढाँचाले दिएका ठाउँहरूमाथि टाइप हुन्छन् |
| Up, Down | क्यारेटमुनिको ठाउँअनुसार समय एक कदम बदल्छ, दिनभरि घुमेर फेरि सुरुमा पुग्दै |
| Alt+Down | घडीको मुहार ड्रप गर्छ |
| Alt+अक्षर | क्याप्सनको चिन्ह लगाइएको अक्षरले लाइनमा फोकस गर्छ |

कदम बदल्दा घडीले जस्तै अर्को अङ्कमा सर्छ: `23:59:30` मा एक मिनेट थप्दा `00:00:30` हुन्छ।

## यो पनि हेर्नुहोस्

- [लाइब्रेरी सन्दर्भमा `TimeField`](../../../reference/navml/widgets/dialog/time_field/time_field.md#timefield)
- [TimeButton](time-button.md), [DateField](date-field.md), [MaskedField](masked-field.md), [Field](field.md)
- [संवाद बाकस र कन्ट्रोलहरू](../09-dialogs-and-controls.md)
