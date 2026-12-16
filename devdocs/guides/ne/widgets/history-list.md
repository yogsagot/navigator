<!-- source: 712ab3f62a2c -->
# HistoryList

पहिले टाइप गरिएका लाइनहरूको सूची, जुन इनपुट लाइनको छेउको `▐↓▌` बटनले त्यसमाथि ड्रप गर्छ: Turbo Vision को `THistory` र `THistoryWindow`। तपाईं बटन, एउटा `History`, राख्नुहुन्छ; सूची, एउटा `HistoryList`, चाहिँ त्यसले खोल्ने कुरा हो। एउटै `history_id` नाम दिने हरेक बटनले एउटै सूची साझा गर्छ, जुन सत्रहरूबीच डाटाबेसमा राखिन्छ।

![लाइनमाथि आफ्नो इतिहास ड्रप गरिएको "Find" संवाद बाकस, कर्सर दोस्रो प्रविष्टिमा](../../en/widgets/shots/history-list.svg)

## मार्कअपमा

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.history import History
from navml.widgets.dialog.input_line import InputLine
from navml.widgets.dialog.label import Label

#: Ask what to look for, offering what was looked for before.
FindDialog(Dialog):
    modal_width: 44
    modal_height: 12
    title: "Find"

    Label:
        x: 2
        y: 2
        width: 20
        text: "~T~ext to find"
        link: text

    InputLine:
        id: text
        x: 3
        y: 3
        anchors:
            right: 6

    History:
        link: text
        history_id: "find"
        y: 3
        width: 3
        anchors:
            right: 3
```

बटन आफ्नो लाइनको ठीक पछि आउँछ र `link` ले लाइनको नाम दिन्छ। [Field](field.md) भनेको क्याप्सन, लाइन र यो बटन एउटैमा हो: फिल्डमा `history_id: "find"` लेखे पुग्छ।

## Python मा

<!-- shot: 48x14 -->
```python
from navml.history import HISTORY
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.history import History
from navml.widgets.dialog.input_line import InputLine
from navml.widgets.dialog.label import Label


def example() -> Dialog:
    for earlier in ("TODO", "def render", "class Widget", "import asyncio"):
        HISTORY.add("find", earlier)          # newest first: "import asyncio" on top
    dialog = Dialog(title="Find", modal_width=44, modal_height=12)
    text = InputLine(parent=dialog, x=3, y=3, width=35, value="on_key")
    Label(parent=dialog, x=2, y=2, width=20, text="~T~ext to find", link=text)
    History(parent=dialog, x=38, y=3, width=3, link=text, history_id="find")
    return dialog
```

`HISTORY` भनेको हरेक बटनले प्रयोग गर्ने भण्डार हो: `add(id, text)` ले लाइनलाई माथि राख्छ (एउटा सूचीले बीसवटा राख्छ, सबैभन्दा नयाँ पहिले), `entries(id)` ले एउटा फेरि पढ्छ, `remove` र `clear` ले बिर्सन्छन्। चित्रको सूची `History.open()` ले ड्रप गरेको हो, जसरी लाइनमा Down ले गर्छ। त्यसले पहिले लाइनको आफ्नै `on_key` रेकर्ड गर्‍यो, त्यसैले सूची दोस्रो प्रविष्टिमा, त्योभन्दा अघिल्लोमा, खुल्छ।

टाइप गरिएको कुरा सम्झन अरू केही गर्नुपर्दैन: संवाद बाकस स्वीकार गर्दा इतिहास भएको हरेक लाइन रेकर्ड हुन्छ, र रद्द गर्दा केही पनि रेकर्ड हुँदैन। आफैँ गर्न `button.record()` कल गर्नुहोस्।

### बरु एउटा स्थिर सूची

`choices` दिइएको बटनले इतिहासको सट्टा ती ड्रप गर्छ: प्रोग्रामले दिने सूची, जस्तै फाइल जसलाई दिन सकिन्छ ती प्रयोगकर्ताहरू। यसले केही रेकर्ड गर्दैन, लाइनमा पहिल्यै भएको प्रविष्टिमा खुल्छ, र टाइप गर्दा यसमा खोजी हुन्छ।

```python
from navml.widgets.dialog.history import History
from navml.widgets.dialog.input_line import InputLine

owner = InputLine(x=3, y=3, width=20, value="root")
users = History(x=23, y=3, width=3, link=owner, choices=["root", "daemon", "www-data", "nobody"])
```

## प्रोपर्टीहरू

`History`, बटन:

| प्रोपर्टी | पूर्वनिर्धारित | के हो |
|---|---|---|
| `link` | `None` | यसले जसको पाठ सम्झन्छ र बदल्छ, त्यो [InputLine](input-line.md)। |
| `history_id` | `""` | कुन सूची; एउटै id नाम दिने हरेक बटनले यसलाई साझा गर्छ। |
| `choices` | `[]` | खाली नभएमा, इतिहासको सट्टा ड्रप गरिने स्थिर सूची। |

`store` भनेको यसले पढ्ने `HistoryStore` हो, प्रोग्रामले अर्को नदिएसम्म `HISTORY`। यसले ड्रप गर्ने `HistoryList` चाहिँ लाइनभन्दा हरेक छेउमा एक स्तम्भ चौडा र आठ पङ्क्ति अग्लो [ListViewer](list-viewer.md) हो, संवाद बाकसभित्र काटिएको।

## इभेन्ट र कुञ्जीहरू

| कुञ्जी | के गर्छ |
|---|---|
| लाइनमा Down, वा `▐↓▌` मा क्लिक | लाइन रेकर्ड गर्छ र सूची ड्रप गर्छ |
| Enter, डबल-क्लिक | प्रविष्टिलाई लाइनमा राख्छ, पूरै चयन गरेर, ताकि टाइप गर्दा त्यो बदलियोस् |
| Esc | सूची बन्द गर्छ; लाइन जस्तो थियो त्यस्तै रहन्छ |
| Del | कर्सरमुनिको प्रविष्टि बिर्सन्छ (इतिहासमा मात्र) |
| टाइप गर्दा | `choices` सूचीमा खोज्छ: त्यसरी सुरु हुने पहिलो प्रविष्टि |

## यो पनि हेर्नुहोस्

- [लाइब्रेरी सन्दर्भमा `History` र `HistoryList`](../../../reference/navml/widgets/dialog/history/history.md#history)
- [Field](field.md), [InputLine](input-line.md), [ListViewer](list-viewer.md)
- [डाटाबेस](../12-database.md)
