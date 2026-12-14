<!-- source: 2d50aa797923 -->
# DateButton

तारीख़ पंक्ति के बगल वाला `▐↓▌`, और वह `Calendar` जो यह खोलता है: Turbo Vision का `TCalendarView`, एक ऐसे कर्सर के साथ जो चुनता है। बटन अपनी पंक्ति को `date_format` के अनुसार पढ़ता है, उसी दिन पर (या आज पर) खुलता है, और चुना गया दिन उसी वर्तनी में वापस लिखता है। [DateField](date-field.md) एक कैप्शन, एक पंक्ति और यह बटन, तीनों एक में है।

![एक तारीख़ पंक्ति जिसका कैलेंडर मार्च 2026 पर खुला है](../../en/widgets/shots/date-button.svg)

## मार्कअप में

```nml
from navml.widgets.dialog.date_button import DateButton
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.label import Label
from navml.widgets.dialog.masked_line import MaskedLine, mask_for

#: A date line and its calendar, laid out by hand.
StartDialog(Dialog):
    modal_width: 40
    modal_height: 8
    title: "Start"

    Label:
        x: 2
        y: 2
        width: 10
        text: "~S~tarts on"
        link: day

    MaskedLine:
        id: day
        x: 13
        y: 2
        width: 12
        mask: mask_for("%d-%m-%Y")

    DateButton:
        id: picker
        x: 25
        y: 2
        width: 3
        height: 1
        link: day
        date_format: "%d-%m-%Y"
```

`link` उस पंक्ति का नाम बताता है जिसे बटन पढ़ता और भरता है। पंक्ति में Alt+Down कैलेंडर खोलता है, जैसे बटन पर क्लिक करता है।

## Python में

<!-- shot: 44x22 -->
```python
from navml.widgets.dialog.date_button import DateButton
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.label import Label
from navml.widgets.dialog.masked_line import MaskedLine, mask_for


def example() -> Dialog:
    dialog = Dialog(title="Start", modal_width=40, modal_height=8)
    day = MaskedLine(parent=dialog, x=13, y=2, width=12, mask=mask_for("%d-%m-%Y"), value="15-03-2026")
    Label(parent=dialog, x=2, y=2, width=10, text="~S~tarts on", link=day)
    DateButton(parent=dialog, x=25, y=2, width=3, height=1, link=day, date_format="%d-%m-%Y")
    return dialog
```

`button.open()` कोड से कैलेंडर खोलता है; यह `Calendar` लौटाता है, या `None` जब पंक्ति तारीख़ नहीं ले सकती।

## Calendar

कैलेंडर एक महीना दिखाता है: ऊपर की पंक्ति में दो तीरों के बीच महीना और वर्ष, सप्ताह के दिनों के नाम, छह सप्ताह, और उनके नीचे कर्सर वाला दिन `date_format` में लिखा हुआ -- जो चुनने पर लिखा जाएगा। सप्ताह सोमवार से शुरू होते हैं (`first_weekday`, या हर कैलेंडर के लिए `CalendarView.default_first_weekday`)। महीने या वर्ष पर क्लिक उनकी सूची खोलता है। `CalendarView` बिना फ़्रेम का वही ग्रिड है, अपनी अलग विंडो के लिए।

| `CalendarView` प्रॉपर्टी | डिफ़ॉल्ट | यह क्या है |
|---|---|---|
| `day` | `2000-01-01` | कर्सर वाला दिन; दिखाया गया महीना उसी का महीना है। |
| `first_weekday` | `0` | पहले कॉलम का सप्ताह-दिन: 0 सोमवार है, 6 रविवार। |
| `date_format` | `""` | सप्ताहों के नीचे वाली पंक्ति दिन को कैसे लिखती है; ख़ाली हो तो ऐसी कोई पंक्ति नहीं। |
| `system` | `"gregorian"` | ग्रिड जिस कैलेंडर में है, `navml.calendars.SYSTEMS` की एक कुंजी। |
| `label` | `""` | वह कैलेंडर जिसमें सप्ताहों के नीचे वाली पंक्ति दिन को लिखती है। |
| `compact` | `False` | केवल उतने सप्ताह जितने महीने में हैं, लिखी हुई पंक्ति ठीक उनके नीचे। |

## प्रॉपर्टी

| प्रॉपर्टी | डिफ़ॉल्ट | यह क्या है |
|---|---|---|
| `link` | `None` | वह पंक्ति जिसे बटन पढ़ता और भरता है। |
| `date_format` | `"%d-%m-%Y"` | पंक्ति तारीख़ को कैसे लिखती है, `strftime` के निर्देशों में। |

## कुंजियाँ

पंक्ति में:

| कुंजी | यह क्या करती है |
|---|---|
| Alt+Down | कैलेंडर खोलती है |
| Up, Down | कैरेट के नीचे वाले स्थान के अनुसार तारीख़ को एक कदम बदलती है |

कैलेंडर में:

| कुंजी | यह क्या करती है |
|---|---|
| Left, Right, Up, Down | एक दिन, एक सप्ताह |
| PgUp, PgDn | एक महीना |
| Ctrl+PgUp, Ctrl+PgDn | एक वर्ष |
| Home, End | महीने का पहला और अंतिम दिन |
| T | आज |
| M, Y | महीनों या वर्षों की सूची खोलती है |
| Tab, Shift+Tab | दिनों, महीने और वर्ष के बीच |
| Enter, Space | दिन चुनती है: वह पंक्ति में जाता है |
| Esc | बंद करती है, पंक्ति को जैसी थी वैसी छोड़कर |

किसी दिन पर क्लिक उसे चुनता है; किसी तीर पर क्लिक, या माउस व्हील, महीना बदलता है।

## यह भी देखें

- [लाइब्रेरी संदर्भ में `DateButton`](../../../reference/navml/widgets/dialog/date_button/date_button.md#datebutton)
- [DateField](date-field.md), [TimeButton](time-button.md), [MaskedLine](masked-line.md), [HistoryList](history-list.md)
- [संवाद बॉक्स और कंट्रोल](../09-dialogs-and-controls.md)
