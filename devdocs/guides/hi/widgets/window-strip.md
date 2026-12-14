<!-- source: f217fd9d443a -->
# WindowStrip

किसी [Desktop](desktop.md) की विंडो एक पंक्ति में, क्रमांक से, सबसे ऊपर वाली चिह्नित; किसी पर क्लिक उसे आगे लाता है और व्हील उनके बीच एक-एक करके चलता है। Navigator इसे अपनी मेनू पट्टी के दाएँ सिरे पर रखता है। जब तक दो से कम विंडो हों, यह कुछ पेंट नहीं करती, क्योंकि एक विंडो कभी नज़र से ओझल नहीं होती।

![तीन विंडो के ऊपर एक मेनू पट्टी, जिसके दाएँ सिरे पर विंडो पट्टी है](../../en/widgets/shots/window-strip.svg)

## मार्कअप में

```nml
from navml.widgets.desktop import Desktop
from navml.widgets.menu.menu_bar import MenuBar
from navml.widgets.window_strip import WindowStrip

#: A menu bar over a desktop, the windows listed at the bar's right end.
Screen:
    Desktop:
        id: desktop
        y: 1
        anchors:
            left: 0
            right: 0
            bottom: 0

    MenuBar:
        id: menu
        y: 0
        height: 1
        anchors:
            left: 0
            right: 0

    WindowStrip:
        desktop: desktop
        labels: True
        align: "right"
        y: 0
        height: 1
        anchors:
            left: 10
            right: 1
```

पट्टी मेनू पट्टी के बाद आती है ताकि वह उसके ऊपर पेंट हो।

## Python में

<!-- shot: 60x12 -->
```python
from navkit.widget import Widget
from navml.widgets import Desktop, Window
from navml.widgets.menu.menu_bar import MenuBar
from navml.widgets.window_strip import WindowStrip


def example() -> Widget:
    screen = Widget()
    desktop = Desktop(parent=screen)
    desktop.pin_rect(0, 1, 60, 11)
    for k, title in enumerate(("Notes", "Log", "Bookmarks")):
        desktop.open(Window(title=title, x=2 + 6 * k, y=1 + 2 * k, width=30, height=6))
    bar = MenuBar(parent=screen)
    bar.pin_rect(0, 0, 60, 1)
    bar.add_submenu("~F~ile")
    # Bound, not assigned: a plain parent lays an assigned rectangle out to its own size.
    strip = WindowStrip(parent=screen)
    strip.pin_rect(10, 0, 49, 1)
    strip.desktop = desktop
    strip.labels = True
    strip.align = "right"
    return screen
```

## प्रॉपर्टी

| प्रॉपर्टी | डिफ़ॉल्ट | यह क्या है |
|---|---|---|
| `desktop` | `None` | वह डेस्कटॉप जिसकी विंडो सूचीबद्ध होती हैं। |
| `labels` | `False` | क्या चिप अपने क्रमांक के बाद विंडो का `short_name()` रखती है। |
| `align` | `"left"` | चिप इसकी चौड़ाई के किस सिरे पर रहती हैं: `"left"` या `"right"`। |

चौड़ाई के लिए बहुत लंबे नाम बराबर काटे जाते हैं, केवल क्रमांकों तक; जो फिर भी नहीं समाता उसे अंत में `+3` के रूप में गिना जाता है। चिप का टूलटिप उसकी विंडो का पूरा नाम और उसे आगे लाने वाली कुंजी है।

स्टाइलशीट के लिए इसके पार्ट: `WindowStrip::chip` और `WindowStrip::number`, हर एक सबसे ऊपर की विंडो के लिए `:selected` के साथ।

## इवेंट और कुंजियाँ

यह कोई कुंजी नहीं लेती। किसी चिप पर क्लिक उस विंडो को सक्रिय करता है; पट्टी पर व्हील अगले या पिछले क्रमांक को आगे लाता है, अंतिम से घूमकर पहले पर।

## यह भी देखें

- [लाइब्रेरी संदर्भ में `WindowStrip`](../../../reference/navml/widgets/window_strip/window_strip.md#windowstrip)
- [Desktop](desktop.md), [Window](window.md), [WindowList](window-list.md)
- [विंडो और मेनू](../10-windows-and-menus.md)
