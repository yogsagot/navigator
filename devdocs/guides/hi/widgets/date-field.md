<!-- source: 9a294b3f4fbf -->
# DateField

एक कैप्शन, तारीख़ रखने वाली एक पंक्ति और `▐↓▌` बटन, जो तारीख़ चुनने के लिए कैलेंडर खोलता है: एक [Field](field.md), जिसका हिस्ट्री बटन एक [DateButton](date-button.md) है। पंक्ति एक [MaskedLine](masked-line.md) है, जिसमें अंक उन स्थानों पर होते हैं जो `date_format` उन्हें देता है।

![संवाद बॉक्स में 15-03-2026 रखे हुए एक तारीख़ फ़ील्ड](../../en/widgets/shots/date-field.svg)

## मार्कअप में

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

[Field](field.md) के विपरीत, `DateField` की अपनी कोई ऊँचाई नहीं होती: `height: 1` लिखें। `value` पंक्ति का पाठ है, `date_format` की वर्तनी में। इसे Python से शुरुआती मान दें (`dialog.due.value = "15-03-2026"`) और उसी तरह वापस पढ़ें; `datetime.datetime.strptime(value, format)` इसे तारीख़ में बदल देता है।

## Python में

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

## प्रॉपर्टी

| प्रॉपर्टी | डिफ़ॉल्ट | यह क्या है |
|---|---|---|
| `label_text` | `""` | कैप्शन, एक `~A~` खंड के साथ। |
| `label_width` | `12` | पंक्ति शुरू होने से पहले कैप्शन कितने कॉलम लेता है। |
| `date_format` | `"%d-%m-%Y"` | पंक्ति तारीख़ को कैसे लिखती है, `strftime` के निर्देशों में। |
| `value` | `""` | पंक्ति में पाठ (उसके `MaskedLine` के `value` का उपनाम)। |

इसके चाइल्ड की id हैं: `caption` ([Label](label.md)), `entry` ([MaskedLine](masked-line.md)) और `picker` ([DateButton](date-button.md))।

## कुंजियाँ

| कुंजी | यह क्या करती है |
|---|---|
| अंक | फ़ॉर्मेट द्वारा दिए गए स्थानों पर टाइप होते हैं |
| Up, Down | कैरेट के नीचे वाले स्थान के अनुसार तारीख़ बदलती हैं: एक या दस दिन, एक या दस महीने, एक से हज़ार तक वर्ष |
| Alt+Down | कैलेंडर खोलती है |
| Alt+अक्षर | कैप्शन का चिह्नित अक्षर पंक्ति पर फ़ोकस ले जाता है |

बदलाव कैलेंडर की तरह आगे बढ़ता है: `31-10-2026` में एक दिन जोड़ने पर `01-11-2026` होता है।

## यह भी देखें

- [लाइब्रेरी संदर्भ में `DateField`](../../../reference/navml/widgets/dialog/date_field/date_field.md#datefield)
- [DateButton](date-button.md), [TimeField](time-field.md), [MaskedField](masked-field.md), [Field](field.md)
- [संवाद बॉक्स और कंट्रोल](../09-dialogs-and-controls.md)
