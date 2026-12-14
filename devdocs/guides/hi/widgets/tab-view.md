<!-- source: 3fe14bd186e9 -->
# TabView

टैबों की एक पंक्ति के पीछे पेज, एक समय में एक पेज दिखाया गया: ऐसा संवाद बॉक्स जिसमें सेटिंग्स के कई समूह होते हैं। हर चाइल्ड एक पेज है, और उसके टैब का कैप्शन पेज का `title` होता है। `TabPage` वह पेज है जो इससे अधिक कुछ नहीं: शीर्षक वाला एक कंटेनर जिसके कंट्रोल संवाद बॉक्स के id रखते हैं।

![तीन टैब वाला संवाद बॉक्स, उसका General पेज दिखता हुआ](../../en/widgets/shots/tab-view.svg)

## मार्कअप में

```nml
from navml.widgets.dialog.check_boxes import CheckBoxes
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.field import Field
from navml.widgets.dialog.tab_page import TabPage
from navml.widgets.dialog.tab_view import TabView

#: Options, a page to a group.
OptionsDialog(Dialog):
    modal_width: 50
    modal_height: 13
    title: "Options"

    TabView:
        id: tabs
        y: 1
        height: 8
        anchors:
            left: 0
            right: 0
        tooltips: ["How it starts", "What it shows", "Where files go"]

        TabPage:
            id: general
            title: "General"

            CheckBoxes:
                id: startup
                x: 2
                y: 2
                height: 2
                anchors:
                    right: 2
                items: ["~R~estore the desktop", "~S~how the clock"]

        TabPage:
            id: display
            title: "Display"

        TabPage:
            id: paths
            title: "Paths"

            Field:
                id: temp
                x: 2
                y: 2
                anchors:
                    right: 2
                label_text: "~T~emporary"
                label_width: 11
```

पेज की पहली पंक्ति टैबों की आधार रेखा है: इसके कंट्रोल `y: 1` या उससे नीचे से रखें, जैसे उस संवाद बॉक्स में जिसकी पहली पंक्ति उसका फ़्रेम है। हर id संवाद बॉक्स का होता है, चाहे वह किसी भी पेज पर हो (`dialog.temp.value`)।

## Python में

<!-- shot: 56x16 -->
```python
from navml.widgets.dialog.check_boxes import CheckBoxes
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.tab_page import TabPage
from navml.widgets.dialog.tab_view import TabView


def example() -> Dialog:
    dialog = Dialog(title="Options", modal_width=50, modal_height=13)
    tabs = TabView(parent=dialog, x=0, y=1, width=50, height=8)
    general = TabPage(parent=tabs, title="General")
    CheckBoxes(parent=general, x=2, y=2, width=44, height=2,
               items=["~R~estore the desktop", "~S~how the clock"], value=0b10)
    TabPage(parent=tabs, title="Display")
    TabPage(parent=tabs, title="Paths")
    return dialog
```

कोई भी विजेट पेज हो सकता है: `title` प्रॉपर्टी वाला अपना कंपोनेंट भी `TabPage` जितना ही अच्छा काम करता है। पेज `tabs.select(index)` से बदलें, `current` असाइन करके कभी नहीं: `select` बाकियों को छिपाता भी है और कीबोर्ड को भी ले जाता है।

## प्रॉपर्टी

| प्रॉपर्टी | डिफ़ॉल्ट | यह क्या है |
|---|---|---|
| `current` | `0` | दिखाए गए पेज का इंडेक्स। इसे `select()` से बदलें। |
| `side` | `"top"` | `top`: पेज के ऊपर बॉक्स वाले टैब; `left`: उसके बगल में टैबों का एक कॉलम; `simple`: एक रेखा के ऊपर सादे कैप्शन। |
| `tooltips` | `[]` | हर टैब का टूलटिप, पेजों के क्रम में। |
| `joins_frame` | `False` | क्या पट्टी के सिरे पैरेंट के फ़्रेम पर पड़ते हैं, उससे T-जोड़ों में मिलते हुए। |
| `TabPage.title` | `""` | पेज के टैब पर कैप्शन। |

स्टाइल प्रॉपर्टी: टैबों और आधार रेखा के लिए `border` (`single`); पार्ट `::tab`, `::selected`, `::arrow` और `::current`।

| मेथड | यह क्या करती है |
|---|---|
| `select(index)` | केवल पेज *index* दिखाएँ और उसे कीबोर्ड दें |
| `pages` | पेज, टैब क्रम में |
| `page_of(widget)` | वह पेज जिस पर कोई विजेट है |

## कुंजियाँ

| कुंजी | यह क्या करती है |
|---|---|
| Ctrl+PgDn, Ctrl+PgUp | अगला या पिछला पेज, पेज पर कहीं से भी (Ctrl+Tab, Ctrl+Shift+Tab भी) |
| PgDn, PgUp | वही, जब तक कीबोर्ड वाला कंट्रोल उन्हें स्वयं न ले |
| Left, Right, Home, End | कीबोर्ड पट्टी पर हो तो: दूसरा टैब |
| Tab | पट्टी से पेज में, वहाँ जहाँ उस पर कीबोर्ड पिछली बार था |

संवाद बॉक्स के Tab क्रम में पट्टी सबसे अंत में आती है, उसके बटनों के बाद। टैब पर क्लिक उसे चुनता है; जो टैब नहीं समाते वे `←` और `→` के बीच स्क्रॉल होते हैं।

## यह भी देखें

- [लाइब्रेरी संदर्भ में `TabView`](../../../reference/navml/widgets/dialog/tab_view/tab_view.md#tabview)
- [लाइब्रेरी संदर्भ में `TabPage`](../../../reference/navml/widgets/dialog/tab_page/tab_page.md#tabpage)
- [TabStrip](tab-strip.md), [Dialog](dialog.md), [StackLayout](stack-layout.md)
