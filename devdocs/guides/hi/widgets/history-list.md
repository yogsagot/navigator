<!-- source: 712ab3f62a2c -->
# HistoryList

पहले टाइप की गई पंक्तियों की सूची, जिसे इनपुट पंक्ति के बगल वाला `▐↓▌` बटन उस पंक्ति के ऊपर खोलता है: Turbo Vision के `THistory` और `THistoryWindow`। बटन, यानी `History`, आप रखते हैं; सूची, यानी `HistoryList`, वह है जिसे बटन खोलता है। एक ही `history_id` का नाम देने वाले सभी बटन एक ही सूची साझा करते हैं, जो सत्रों के बीच डेटाबेस में रखी जाती है।

![एक "Find" संवाद बॉक्स, जिसकी हिस्ट्री पंक्ति के ऊपर खुली है, कर्सर दूसरी प्रविष्टि पर](../../en/widgets/shots/history-list.svg)

## मार्कअप में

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

बटन अपनी पंक्ति के ठीक बाद आता है और `link` से पंक्ति का नाम बताता है। [Field](field.md) एक कैप्शन, एक पंक्ति और यह बटन, तीनों एक साथ है: किसी फ़ील्ड पर `history_id: "find"` ही काफ़ी है।

## Python में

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

`HISTORY` वह भंडार है जिसका हर बटन उपयोग करता है: `add(id, text)` एक पंक्ति सबसे ऊपर रखता है (एक सूची बीस पंक्तियाँ रखती है, सबसे नई पहले), `entries(id)` एक सूची वापस पढ़ता है, `remove` और `clear` भूल जाते हैं। चित्र की सूची `History.open()` से खोली गई थी, जैसे पंक्ति में Down करता है। इसने पहले पंक्ति का अपना `on_key` दर्ज किया, इसलिए सूची दूसरी प्रविष्टि पर, यानी उससे पहले वाली पर, खुलती है।

जो टाइप किया गया है उसे याद रखने के लिए और कुछ नहीं करना पड़ता: संवाद बॉक्स स्वीकार करने पर हिस्ट्री वाली हर पंक्ति दर्ज हो जाती है, और उसे रद्द करने पर कुछ भी दर्ज नहीं होता। यह खुद करने के लिए `button.record()` कॉल करें।

### इसके बजाय एक स्थिर सूची

जिस बटन को `choices` दिया जाता है, वह हिस्ट्री के बजाय वही सूची खोलता है: प्रोग्राम द्वारा दी गई सूची, जैसे वे उपयोगकर्ता जिन्हें कोई फ़ाइल सौंपी जा सकती है। यह कुछ भी दर्ज नहीं करता, उस प्रविष्टि पर खुलता है जो पंक्ति में पहले से है, और टाइप करने से इसमें खोज होती है।

```python
from navml.widgets.dialog.history import History
from navml.widgets.dialog.input_line import InputLine

owner = InputLine(x=3, y=3, width=20, value="root")
users = History(x=23, y=3, width=3, link=owner, choices=["root", "daemon", "www-data", "nobody"])
```

## प्रॉपर्टी

`History`, बटन:

| प्रॉपर्टी | डिफ़ॉल्ट | यह क्या है |
|---|---|---|
| `link` | `None` | वह [InputLine](input-line.md) जिसका पाठ यह याद रखता है और बदलता है। |
| `history_id` | `""` | कौन-सी सूची; एक ही id का नाम देने वाले सभी बटन इसे साझा करते हैं। |
| `choices` | `[]` | हिस्ट्री की जगह खोली जाने वाली स्थिर सूची, जब वह खाली न हो। |

`store` वह `HistoryStore` है जिसे यह पढ़ता है, `HISTORY`, जब तक प्रोग्राम कोई दूसरा न दे। यह जो `HistoryList` खोलता है, वह एक [ListViewer](list-viewer.md) है, जो पंक्ति से हर ओर एक कॉलम चौड़ा और आठ पंक्तियाँ ऊँचा होता है, संवाद बॉक्स की सीमा में काटा हुआ।

## इवेंट और कुंजियाँ

| कुंजी | यह क्या करती है |
|---|---|
| पंक्ति में Down, या `▐↓▌` पर क्लिक | पंक्ति दर्ज करते हैं और सूची खोलते हैं |
| Enter, डबल क्लिक | प्रविष्टि को पंक्ति में रखते हैं, पूरी चयनित, ताकि टाइप करने से वह बदल जाए |
| Esc | सूची बंद करती है; पंक्ति जैसी थी वैसी रहती है |
| Del | कर्सर के नीचे वाली प्रविष्टि भूल जाती है (केवल हिस्ट्री में) |
| टाइप करना | `choices` सूची में खोजता है: पहली प्रविष्टि जो ऐसे शुरू होती है |

## यह भी देखें

- [लाइब्रेरी संदर्भ में `History` और `HistoryList`](../../../reference/navml/widgets/dialog/history/history.md#history)
- [Field](field.md), [InputLine](input-line.md), [ListViewer](list-viewer.md)
- [डेटाबेस](../12-database.md)
