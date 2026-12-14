<!-- source: 2c764be8188a -->
# TabStrip

टैबों की एक पंक्ति, हर दस्तावेज़ का एक टैब, हर टैब पर उसका अपना बंद करने का चिह्न: वही जो संपादक विंडो अपने पाठ के ऊपर दिखाती है। [TabView](tab-view.md) के विपरीत, इसके अपने कोई पृष्ठ नहीं होते। यह कैप्शन रखता है और माउस ने जो माँगा उसे इवेंट के रूप में बताता है; जिस विंडो में यह रखा है, वही अपने दस्तावेज़ों को स्विच करती है, बंद करती है और क्रम बदलती है।

![एक विंडो जिसमें तीन टैबों की पंक्ति है, दूसरा असहेजा चिह्नित](../../en/widgets/shots/tab-strip.svg)

## मार्कअप में

`items` `TabItem` का एक टपल है, जो Python से सेट किया जाता है; मार्कअप पट्टी को रखता है और उसके इवेंट सँभालता है।

```nml
from navml.widgets.tab_strip import TabStrip
from navml.widgets.window import Window

#: Several documents, a tab each.
DocumentsWindow(Window):
    title: "Documents"

    TabStrip:
        id: tabs
        x: 1
        y: 1
        height: 1
        anchors:
            right: 1
```

```python
# documents_window.py
from navml.widgets.tab_strip import TabClosing, TabItem, TabMoved, TabSelected
from navml.widgets.window import Window


class DocumentsWindow(Window):
    def show(self, names: list[str]) -> None:
        self.tabs.items = tuple(TabItem(name) for name in names)
        self.tabs.current = 0

    async def on_tabs_tab_selected(self, event: TabSelected) -> bool:
        self.tabs.current = event.index         # the strip only asks; the window decides
        return True

    async def on_tabs_tab_closing(self, event: TabClosing) -> bool:
        items = list(self.tabs.items)
        del items[event.index]
        self.tabs.items = tuple(items)          # a new tuple: a changed one would not count
        self.tabs.current = min(self.tabs.current, len(items) - 1)
        return True

    async def on_tabs_tab_moved(self, event: TabMoved) -> bool:
        items = list(self.tabs.items)
        items.insert(event.new, items.pop(event.old))
        self.tabs.items = tuple(items)
        self.tabs.current = event.new
        return True
```

## Python में

<!-- shot: 52x7 -->
```python
from navml.widgets.tab_strip import TabItem, TabStrip
from navml.widgets.window import Window


def example() -> Window:
    window = Window(x=1, y=0, width=50, height=6, title="Documents")
    strip = TabStrip(parent=window, x=1, y=1, width=48, height=1)
    strip.items = (
        TabItem("main.py"),
        TabItem("README.md", marked=True, tooltip="Not saved"),
        TabItem("setup.cfg"),
    )
    strip.current = 1
    return window
```

## प्रॉपर्टी

| प्रॉपर्टी | डिफ़ॉल्ट | यह क्या है |
|---|---|---|
| `items` | `()` | टैब, बाएँ से दाएँ, `TabItem` के रूप में। बदलने के लिए टपल को बदलें। |
| `current` | `-1` | वर्तमान टैब का इंडेक्स; कोई न हो तो `-1`। |
| `first` | `0` | दिखने वाला पहला टैब, ऐसी पंक्ति के लिए जो अपनी चौड़ाई से लंबी है। |

`TabItem` में `caption`, `marked` (असहेजा: नाम से पहले `☼`) और `tooltip` होते हैं।

पार्ट: `::tab` (वर्तमान टैब पर `:selected`), `::close`, `::mark`, `::arrow`।

| मेथड | यह क्या करती है |
|---|---|
| `reveal(index)` | स्क्रॉल करती है ताकि टैब *index* दिखे |
| `scroll(delta)` | पंक्ति को *delta* टैब आगे खिसकाती है |
| `tab_at(x)` | कॉलम *x* के नीचे वाला टैब |

## इवेंट

| इवेंट | कब | हैंडलर |
|---|---|---|
| `TabSelected(index)` | कोई टैब दबाया जाता है | `on_tab_selected` |
| `TabClosing(index)` | उसके `×` पर क्लिक होता है | `on_tab_closing` |
| `TabMoved(old, new)` | पकड़ा हुआ टैब किसी पड़ोसी के आधे से आगे खींचा जाता है | `on_tab_moved` |

दायाँ क्लिक *बंद करें*, *सभी बंद करें* और *इसके सिवा सभी बंद करें* का मेनू खोलता है, जो पट्टी से बाहर की ओर `CloseTab`, `CloseAllTabs` और `CloseOtherTabs` कमांड (`navml.widgets.tab_strip.commands`) माँगते हैं: विंडो उन्हें सँभालती है। व्हील और तीर अपनी चौड़ाई से लंबी पंक्ति को स्क्रॉल करते हैं।

## यह भी देखें

- [लाइब्रेरी संदर्भ में `TabStrip`](../../../reference/navml/widgets/tab_strip/tab_strip.md#tabstrip)
- [TabView](tab-view.md), [WindowStrip](window-strip.md), [Window](window.md)
- [इवेंट, कमांड और कुंजियाँ](../05-events-commands-keys.md)
