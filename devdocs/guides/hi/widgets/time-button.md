<!-- source: 5f9aca1879be -->
# TimeButton

समय पंक्ति के बगल वाला `▐↓▌`, और वह `TimePicker` जो यह खोलता है: घड़ी का एक छोटा डायल जिसमें घंटे, मिनट और सेकंड अगल-बगल होते हैं और हर एक के ऊपर और नीचे एक तीर। बटन अपनी पंक्ति को `time_format` के अनुसार पढ़ता है, उसी समय पर (या अभी के समय पर) खुलता है, और चुना गया समय उसी वर्तनी में वापस लिखता है। [TimeField](time-field.md) एक कैप्शन, एक पंक्ति और यह बटन, तीनों एक में है।

![एक समय पंक्ति जिसका पिकर 09:30:00 पर खुला है](../../en/widgets/shots/time-button.svg)

## मार्कअप में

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

`link` उस पंक्ति का नाम बताता है जिसे बटन पढ़ता और भरता है। पंक्ति में Alt+Down पिकर खोलता है, जैसे बटन पर क्लिक करता है।

## Python में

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

`button.open()` कोड से पिकर खोलता है; यह `TimePicker` लौटाता है, या `None` जब पंक्ति समय नहीं ले सकती।

## TimePicker

| `TimePicker` प्रॉपर्टी | डिफ़ॉल्ट | यह क्या है |
|---|---|---|
| `values` | `(0, 0, 0)` | घंटे, मिनट और सेकंड, हमेशा 24 घंटे के प्रारूप में। |
| `column` | `0` | कुंजियाँ इनमें से किसे बदलती हैं: 0, 1 या 2। |
| `seconds` | `True` | क्या सेकंड दिखाए और बदले जाते हैं। |
| `twelve` | `False` | क्या घंटा 1 से 12 तक दिखाया जाता है, अंत में एक `am`/`pm` कॉलम के साथ। |

बटन अपने प्रारूप से `seconds` और `twelve` सेट करता है: `%S` सेकंड दिखाता है, `%p` `am`/`pm` कॉलम।

## प्रॉपर्टी

| प्रॉपर्टी | डिफ़ॉल्ट | यह क्या है |
|---|---|---|
| `link` | `None` | वह पंक्ति जिसे बटन पढ़ता और भरता है। |
| `time_format` | `"%H:%M:%S"` | पंक्ति समय को कैसे लिखती है, `strftime` के निर्देशों में। |

## कुंजियाँ

पंक्ति में:

| कुंजी | यह क्या करती है |
|---|---|
| Alt+Down | पिकर खोलती है |
| Up, Down | कैरेट के नीचे वाले स्थान के अनुसार समय को एक कदम बदलती है |

पिकर में:

| कुंजी | यह क्या करती है |
|---|---|
| Left, Right, Tab, Shift+Tab | घंटे, मिनट या सेकंड चुनती है |
| Up, Down | चुने गए को एक से बदलती है, अंत से फिर शुरू पर |
| PgUp, PgDn | उसे दस से बदलती है |
| दो अंक | उसे सेट करते हैं, और अगले पर चले जाते हैं |
| N | अभी का समय |
| A, P | 12 घंटे वाली घड़ी पर सुबह या दोपहर बाद |
| Enter | चुनती है: समय पंक्ति में जाता है |
| Esc | बंद करती है, पंक्ति को जैसी थी वैसी छोड़कर |

किसी संख्या पर क्लिक उसे चुनता है, `▲` या `▼` पर क्लिक उसे बदलता है, और किसी संख्या के ऊपर माउस व्हील उसी को बदलता है।

## यह भी देखें

- [लाइब्रेरी संदर्भ में `TimeButton`](../../../reference/navml/widgets/dialog/time_button/time_button.md#timebutton)
- [TimeField](time-field.md), [DateButton](date-button.md), [MaskedLine](masked-line.md)
- [संवाद बॉक्स और कंट्रोल](../09-dialogs-and-controls.md)
