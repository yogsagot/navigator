<!-- source: 2238d4e7a151 -->
# TimeField

एक कैप्शन, समय रखने वाली एक पंक्ति और `▐↓▌` बटन जो समय चुनने के लिए घड़ी का डायल खोलता है: एक [Field](field.md) जिसका इतिहास बटन एक [TimeButton](time-button.md) है। पंक्ति एक [MaskedLine](masked-line.md) है, जिसमें अंक उन स्थानों पर हैं जो `time_format` उन्हें देता है।

![संवाद बॉक्स में 09:30:00 रखने वाली समय फ़ील्ड](../../en/widgets/shots/time-field.svg)

## मार्कअप में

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

[DateField](date-field.md) की तरह `TimeField` की अपनी कोई ऊँचाई नहीं होती: `height: 1` लिखें। `value` पंक्ति का पाठ है, `time_format` की वर्तनी में; फ़ील्ड बन जाने के बाद इसे सेट करें।

12-घंटे का प्रारूप (`%I:%M %p`) `am`/`pm` के साथ पढ़ा और लिखा जाता है; `%S` के बिना प्रारूप डायल से भी सेकंड हटा देता है।

## Python में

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

## प्रॉपर्टी

| प्रॉपर्टी | डिफ़ॉल्ट | यह क्या है |
|---|---|---|
| `label_text` | `""` | कैप्शन, एक `~A~` खंड के साथ। |
| `label_width` | `12` | पंक्ति शुरू होने से पहले कैप्शन कितने कॉलम लेता है। |
| `time_format` | `"%H:%M:%S"` | पंक्ति समय को कैसे लिखती है, `strftime` के निर्देशों में। |
| `value` | `""` | पंक्ति का पाठ (उसकी `MaskedLine` के `value` का उपनाम)। |

इसके चाइल्ड के id हैं: `caption` ([Label](label.md)), `entry` ([MaskedLine](masked-line.md)) और `picker` ([TimeButton](time-button.md))।

## कुंजियाँ

| कुंजी | यह क्या करती है |
|---|---|
| अंक | प्रारूप जिन स्थानों को देता है उन पर टाइप होते हैं |
| Up, Down | कैरेट के नीचे वाले स्थान के अनुसार समय को एक कदम बदलें, दिन के छोर से घूमकर |
| Alt+Down | घड़ी का डायल खोलें |
| Alt+अक्षर | कैप्शन का चिह्नित अक्षर पंक्ति को फ़ोकस करता है |

कदम घड़ी की तरह आगे ले जाता है: `23:59:30` में एक मिनट जोड़ने पर `00:00:30` होता है।

## यह भी देखें

- [लाइब्रेरी संदर्भ में `TimeField`](../../../reference/navml/widgets/dialog/time_field/time_field.md#timefield)
- [TimeButton](time-button.md), [DateField](date-field.md), [MaskedField](masked-field.md), [Field](field.md)
- [संवाद बॉक्स और कंट्रोल](../09-dialogs-and-controls.md)
