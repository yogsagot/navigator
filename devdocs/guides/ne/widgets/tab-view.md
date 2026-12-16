<!-- source: 3fe14bd186e9 -->
# TabView

ट्याबहरूको पङ्क्तिपछाडिका पृष्ठहरू, एक पटकमा एउटा पृष्ठ देखाइने: सेटिङहरूका धेरै समूह राख्ने संवाद बाकस। हरेक चाइल्ड एउटा पृष्ठ हो, र यसको ट्याबको क्याप्सन पृष्ठको `title` हुन्छ। `TabPage` अरू केही नभएको पृष्ठ हो: शीर्षक भएको कन्टेनर, जसका कन्ट्रोलहरूले संवाद बाकसकै id राख्छन्।

![तीन ट्याब भएको संवाद बाकस, यसको General पृष्ठ देखिँदै](../../en/widgets/shots/tab-view.svg)

## मार्कअपमा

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

पृष्ठको पहिलो पङ्क्ति ट्याबहरूको आधार रेखा हो: यसका कन्ट्रोलहरू `y: 1` वा त्योभन्दा तलबाट मिलाउनुहोस्, जसरी पहिलो पङ्क्ति फ्रेम भएको संवाद बाकसमा गरिन्छ। हरेक id, जुनसुकै पृष्ठमा भए पनि, संवाद बाकसकै हो (`dialog.temp.value`)।

## Python मा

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

जुनसुकै विजेट पृष्ठ हुन सक्छ: `title` प्रोपर्टी भएको आफ्नै कम्पोनेन्टले पनि `TabPage` जत्तिकै काम गर्छ। पृष्ठ `tabs.select(index)` ले बदल्नुहोस्, `current` असाइन गरेर कहिल्यै होइन: `select` ले अरूलाई लुकाउँछ र किबोर्ड पनि सार्छ।

## प्रोपर्टीहरू

| प्रोपर्टी | पूर्वनिर्धारित | के हो |
|---|---|---|
| `current` | `0` | देखाइएको पृष्ठको इन्डेक्स। `select()` ले बदल्नुहोस्। |
| `side` | `"top"` | `top`: पृष्ठमाथि बाकसभित्रका ट्याबहरू; `left`: यसको छेउमा ट्याबहरूको स्तम्भ; `simple`: रेखामाथि खाली क्याप्सनहरू। |
| `tooltips` | `[]` | हरेक ट्याबको टुलटिप, पृष्ठहरूसँग मेल खाने क्रममा। |
| `joins_frame` | `False` | पट्टीका छेउहरू पेरेन्टको फ्रेममा पर्छन् कि पर्दैनन्, त्यससँग T-जोडमा भेटिँदै। |
| `TabPage.title` | `""` | पृष्ठको ट्याबमा रहेको क्याप्सन। |

स्टाइल प्रोपर्टीहरू: ट्याब र आधार रेखाका लागि `border` (`single`); पार्टहरू `::tab`, `::selected`, `::arrow` र `::current`।

| मेथड | के गर्छ |
|---|---|
| `select(index)` | पृष्ठ *index* मात्र देखाउँछ र त्यसलाई किबोर्ड दिन्छ |
| `pages` | पृष्ठहरू, ट्याबकै क्रममा |
| `page_of(widget)` | विजेट रहेको पृष्ठ |

## कुञ्जीहरू

| कुञ्जी | के गर्छ |
|---|---|
| Ctrl+PgDn, Ctrl+PgUp | पृष्ठको जुनसुकै ठाउँबाट, अर्को वा अघिल्लो पृष्ठ (Ctrl+Tab, Ctrl+Shift+Tab पनि) |
| PgDn, PgUp | उही, किबोर्ड भएको कन्ट्रोलले तिनलाई नलिएसम्म |
| Left, Right, Home, End | किबोर्ड पट्टीमा हुँदा: अर्को ट्याब |
| Tab | पट्टीबाट पृष्ठभित्र, त्यसमा अन्तिम पटक किबोर्ड जहाँ थियो त्यहाँ |

संवाद बाकसको Tab क्रममा पट्टी अन्तिममा, यसका बटनहरूपछि आउँछ। ट्याबमा क्लिक गर्दा त्यो चयन हुन्छ; नअटाउने ट्याबहरू `←` र `→` बीच स्क्रोल हुन्छन्।

## यो पनि हेर्नुहोस्

- [लाइब्रेरी सन्दर्भमा `TabView`](../../../reference/navml/widgets/dialog/tab_view/tab_view.md#tabview)
- [लाइब्रेरी सन्दर्भमा `TabPage`](../../../reference/navml/widgets/dialog/tab_page/tab_page.md#tabpage)
- [TabStrip](tab-strip.md), [Dialog](dialog.md), [StackLayout](stack-layout.md)
