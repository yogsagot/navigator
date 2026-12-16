<!-- source: 5f9aca1879be -->
# TimeButton

समय लाइनको छेउको `▐↓▌`, र यसले ड्रप गर्ने `TimePicker`: घण्टा, मिनेट र सेकेन्ड छेउछेउमा र हरेकको माथि र मुनि एउटा एरो भएको सानो घडीको अनुहार। बटनले आफ्नो लाइनलाई `time_format` अनुसार पढ्छ, त्यही समयमा (वा अहिले) खुल्छ, र छानिएको समय उही हिज्जेमा लाइनमा फिर्ता लेख्छ। [TimeField](time-field.md) भनेको क्याप्सन, लाइन र यो बटन एकैमा हो।

![पिकर ड्रप गरिएको समय लाइन, 09:30:00 मा](../../en/widgets/shots/time-button.svg)

## मार्कअपमा

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.label import Label
from navml.widgets.dialog.masked_line import MaskedLine, mask_for
from navml.widgets.dialog.time_button import TimeButton

#: A time line and its picker, laid out by hand.
MeetingDialog(Dialog):
    modal_width: 40
    modal_height: 8
    title: "Meeting"

    Label:
        x: 2
        y: 2
        width: 10
        text: "~B~egins at"
        link: hour

    MaskedLine:
        id: hour
        x: 13
        y: 2
        width: 10
        mask: mask_for("%H:%M:%S")

    TimeButton:
        id: picker
        x: 23
        y: 2
        width: 3
        height: 1
        link: hour
        time_format: "%H:%M:%S"
```

`link` ले बटनले पढ्ने र भर्ने लाइनको नाम दिन्छ। लाइनमा Alt+Down ले पिकर ड्रप गर्छ, बटनमा क्लिक गरेजस्तै।

## Python मा

<!-- shot: 44x14 -->
```python
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.label import Label
from navml.widgets.dialog.masked_line import MaskedLine, mask_for
from navml.widgets.dialog.time_button import TimeButton


def example() -> Dialog:
    dialog = Dialog(title="Meeting", modal_width=40, modal_height=8)
    hour = MaskedLine(parent=dialog, x=13, y=2, width=10, mask=mask_for("%H:%M:%S"), value="09:30:00")
    Label(parent=dialog, x=2, y=2, width=10, text="~B~egins at", link=hour)
    TimeButton(parent=dialog, x=23, y=2, width=3, height=1, link=hour, time_format="%H:%M:%S")
    return dialog
```

`button.open()` ले कोडबाट पिकर ड्रप गर्छ; यसले `TimePicker` फर्काउँछ, वा लाइनले समय लिन नसक्ने भए `None`।

## TimePicker

| `TimePicker` प्रोपर्टी | पूर्वनिर्धारित | के हो |
|---|---|---|
| `values` | `(0, 0, 0)` | घण्टा, मिनेट र सेकेन्ड, सधैँ 24-घण्टे। |
| `column` | `0` | कुञ्जीहरूले तीमध्ये कुनलाई सार्छन्: 0, 1 वा 2। |
| `seconds` | `True` | सेकेन्ड देखाइने र सारिने कि नसारिने। |
| `twelve` | `False` | घण्टा 1 देखि 12 सम्म देखाइने कि नदेखाइने, अन्त्यमा `am`/`pm` स्तम्भसहित। |

बटनले `seconds` र `twelve` आफ्नो ढाँचाबाट सेट गर्छ: `%S` ले सेकेन्ड देखाउँछ, `%p` ले `am`/`pm` स्तम्भ।

## प्रोपर्टीहरू

| प्रोपर्टी | पूर्वनिर्धारित | के हो |
|---|---|---|
| `link` | `None` | बटनले पढ्ने र भर्ने लाइन। |
| `time_format` | `"%H:%M:%S"` | लाइनले समय कसरी लेख्छ, `strftime` का निर्देशनहरूमा। |

## कुञ्जीहरू

लाइनमा:

| कुञ्जी | के गर्छ |
|---|---|
| Alt+Down | पिकर ड्रप गर्छ |
| Up, Down | क्यारेटमुनिको स्थान अनुसार समय एक चरण सार्छ |

पिकरमा:

| कुञ्जी | के गर्छ |
|---|---|
| Left, Right, Tab, Shift+Tab | घण्टा, मिनेट वा सेकेन्ड छान्छ |
| Up, Down | छानिएकोलाई एकले सार्छ, घुमेर फेरि सुरुमा |
| PgUp, PgDn | दसले सार्छ |
| दुई अङ्क | त्यसलाई सेट गर्छ, र अर्कोमा जान्छ |
| N | अहिले |
| A, P | बिहान वा दिउँसो, 12-घण्टे अनुहारमा |
| Enter | छान्छ: समय लाइनमा जान्छ |
| Esc | बन्द गर्छ, लाइनलाई जस्तो थियो त्यस्तै छोडेर |

कुनै सङ्ख्यामा क्लिक गर्दा त्यो छानिन्छ, `▲` वा `▼` मा क्लिक गर्दा सारिन्छ, र कुनै सङ्ख्यामाथि माउसको ह्विलले त्यसैलाई सार्छ।

## यो पनि हेर्नुहोस्

- [लाइब्रेरी सन्दर्भमा `TimeButton`](../../../reference/navml/widgets/dialog/time_button/time_button.md#timebutton)
- [TimeField](time-field.md), [DateButton](date-button.md), [MaskedLine](masked-line.md)
- [संवाद बाकस र कन्ट्रोलहरू](../09-dialogs-and-controls.md)
