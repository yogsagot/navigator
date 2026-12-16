<!-- source: f217fd9d443a -->
# WindowStrip

[Desktop](desktop.md) का विन्डोहरू एउटै लाइनमा, नम्बरअनुसार, सबैभन्दा माथिको चिन्ह लगाइएको; कुनैमा क्लिक गर्दा त्यो अगाडि आउँछ र माउस ह्वीलले तीमाथि क्रमैसँग सार्छ। Navigator ले यसलाई आफ्नो मेनु पट्टीको दायाँ छेउमा राख्छ। दुईभन्दा कम विन्डो हुँदा यसले केही पेन्ट गर्दैन, किनभने एउटा विन्डो कहिल्यै नजरबाट बाहिर हुँदैन।

![तीनवटा विन्डोमाथि, दायाँ छेउमा विन्डो पट्टी भएको मेनु पट्टी](../../en/widgets/shots/window-strip.svg)

## मार्कअपमा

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

पट्टी मेनु पट्टीपछि आउँछ, ताकि यसले त्यसमाथि पेन्ट गरोस्।

## Python मा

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

## प्रोपर्टीहरू

| प्रोपर्टी | पूर्वनिर्धारित | के हो |
|---|---|---|
| `desktop` | `None` | जसका विन्डोहरूको सूची बनाइन्छ त्यो डेस्कटप। |
| `labels` | `False` | चिपले आफ्नो नम्बरपछि विन्डोको `short_name()` बोक्छ कि बोक्दैन। |
| `align` | `"left"` | चिपहरू यसको चौडाइको कुन छेउमा बस्छन्: `"left"` वा `"right"`। |

चौडाइका लागि धेरै लामा नामहरू बराबर काटिन्छन्, नम्बर मात्र नबाँकीसम्म; तैपनि नअटाउने कुरा अन्त्यमा `+3` को रूपमा गनिन्छ। चिपको टुलटिप यसको विन्डोको पूरा नाम र त्यसलाई अगाडि ल्याउने कुञ्जी हो।

स्टाइलसिटका लागि यसका पार्टहरू: `WindowStrip::chip` र `WindowStrip::number`, हरेकमा सबैभन्दा माथिको विन्डोका लागि `:selected` सहित।

## इभेन्ट र कुञ्जीहरू

यसले कुनै कुञ्जी लिँदैन। चिपमा क्लिक गर्दा त्यो विन्डो सक्रिय हुन्छ; पट्टीमाथि माउस ह्वील घुमाउँदा अर्को वा अघिल्लो नम्बर अगाडि आउँछ, अन्तिमबाट पहिलोमा घुम्दै।

## यो पनि हेर्नुहोस्

- [लाइब्रेरी सन्दर्भमा `WindowStrip`](../../../reference/navml/widgets/window_strip/window_strip.md#windowstrip)
- [Desktop](desktop.md), [Window](window.md), [WindowList](window-list.md)
- [विन्डो र मेनुहरू](../10-windows-and-menus.md)
