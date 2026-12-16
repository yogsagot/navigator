<!-- source: 2d50aa797923 -->
# DateButton

मिति लाइनको छेउको `▐↓▌`, र यसले ड्रप गर्ने `Calendar`: छान्ने कर्सर भएको Turbo Vision को `TCalendarView`। बटनले आफ्नो लाइनलाई `date_format` अनुसार पढ्छ, त्यही दिनमा (वा आज) खुल्छ, र छानिएको दिन उही हिज्जेमा लाइनमा फिर्ता लेख्छ। [DateField](date-field.md) भनेको क्याप्सन, लाइन र यो बटन एकैमा हो।

![क्यालेन्डर ड्रप गरिएको मिति लाइन, मार्च 2026 मा](../../en/widgets/shots/date-button.svg)

## मार्कअपमा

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

`link` ले बटनले पढ्ने र भर्ने लाइनको नाम दिन्छ। लाइनमा Alt+Down ले क्यालेन्डर ड्रप गर्छ, बटनमा क्लिक गरेजस्तै।

## Python मा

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

`button.open()` ले कोडबाट क्यालेन्डर ड्रप गर्छ; यसले `Calendar` फर्काउँछ, वा लाइनले मिति लिन नसक्ने भए `None`।

## Calendar

क्यालेन्डरले एउटा महिना देखाउँछ: माथिल्लो पङ्क्तिमा दुईवटा एरोबीच महिना र वर्ष, हप्ताका दिनहरूका नाम, छ हप्ता, र तिनमुनि कर्सरमुनिको दिन `date_format` मा लेखिएको -- छान्दा लेखिने कुरा। हप्ता सोमबारबाट सुरु हुन्छ (`first_weekday`, वा हरेक क्यालेन्डरका लागि `CalendarView.default_first_weekday`)। महिना वा वर्षमा क्लिक गर्दा तिनको सूची ड्रप हुन्छ। `CalendarView` फ्रेमबिनाको त्यही ग्रिड हो, आफ्नै विन्डोका लागि।

| `CalendarView` प्रोपर्टी | पूर्वनिर्धारित | के हो |
|---|---|---|
| `day` | `2000-01-01` | कर्सरमुनिको दिन; देखाइएको महिना यसैको महिना हो। |
| `first_weekday` | `0` | पहिलो स्तम्भको बार: 0 सोमबार, 6 आइतबार। |
| `date_format` | `""` | हप्ताहरूमुनिको पङ्क्तिले दिन कसरी लेख्छ; खाली भए त्यस्तो पङ्क्ति हुँदैन। |
| `system` | `"gregorian"` | ग्रिड कुन पात्रोमा छ, `navml.calendars.SYSTEMS` को एउटा कुञ्जी। |
| `label` | `""` | हप्ताहरूमुनिको पङ्क्तिले दिन कुन पात्रोमा लेख्छ। |
| `compact` | `False` | महिनामा भएका हप्ताहरू मात्र, लेखिएको पङ्क्ति तिनको ठीक मुनि। |

## प्रोपर्टीहरू

| प्रोपर्टी | पूर्वनिर्धारित | के हो |
|---|---|---|
| `link` | `None` | बटनले पढ्ने र भर्ने लाइन। |
| `date_format` | `"%d-%m-%Y"` | लाइनले मिति कसरी लेख्छ, `strftime` का निर्देशनहरूमा। |

## कुञ्जीहरू

लाइनमा:

| कुञ्जी | के गर्छ |
|---|---|
| Alt+Down | क्यालेन्डर ड्रप गर्छ |
| Up, Down | क्यारेटमुनिको स्थान अनुसार मिति एक चरण सार्छ |

क्यालेन्डरमा:

| कुञ्जी | के गर्छ |
|---|---|
| Left, Right, Up, Down | एक दिन, एक हप्ता |
| PgUp, PgDn | एक महिना |
| Ctrl+PgUp, Ctrl+PgDn | एक वर्ष |
| Home, End | महिनाको पहिलो र अन्तिम दिन |
| T | आज |
| M, Y | महिना वा वर्षहरूको सूची ड्रप गर्छ |
| Tab, Shift+Tab | दिनहरू, महिना र वर्षबीच |
| Enter, Space | दिन छान्छ: त्यो लाइनमा जान्छ |
| Esc | बन्द गर्छ, लाइनलाई जस्तो थियो त्यस्तै छोडेर |

दिनमा क्लिक गर्दा त्यो छानिन्छ; एरोमा क्लिक वा माउसको ह्विलले महिना पल्टाउँछ।

## यो पनि हेर्नुहोस्

- [लाइब्रेरी सन्दर्भमा `DateButton`](../../../reference/navml/widgets/dialog/date_button/date_button.md#datebutton)
- [DateField](date-field.md), [TimeButton](time-button.md), [MaskedLine](masked-line.md), [HistoryList](history-list.md)
- [संवाद बाकस र कन्ट्रोलहरू](../09-dialogs-and-controls.md)
