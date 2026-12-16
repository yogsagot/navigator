<!-- source: 2c764be8188a -->
# TabStrip

ट्याबहरूको एउटा पङ्क्ति, हरेक कागजातको एउटा, हरेकको आफ्नै बन्द गर्ने चिन्हसहित: सम्पादक विन्डोले आफ्नो पाठमाथि देखाउने कुरा। [TabView](tab-view.md) भन्दा फरक, यसको कुनै पृष्ठ हुँदैन। यसले क्याप्सनहरू राख्छ र माउसले के माग्यो भनेर इभेन्टको रूपमा भन्छ; यो बसेको विन्डोले आफ्ना कागजातहरू बदल्छ, बन्द गर्छ र क्रम मिलाउँछ।

![तीन ट्याबको पङ्क्ति भएको विन्डो, दोस्रोमा सेभ नगरिएको चिन्ह](../../en/widgets/shots/tab-strip.svg)

## मार्कअपमा

`items` भनेको Python बाट सेट गरिने `TabItem` हरूको टपल हो; मार्कअपले पट्टी राख्छ र यसका इभेन्टहरू ह्यान्डल गर्छ।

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

## Python मा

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

## प्रोपर्टीहरू

| प्रोपर्टी | पूर्वनिर्धारित | के हो |
|---|---|---|
| `items` | `()` | ट्याबहरू, बायाँबाट दायाँ, `TabItem` हरूको रूपमा। बदल्न टपल नै बदल्नुहोस्। |
| `current` | `-1` | हालको ट्याबको इन्डेक्स; कुनै नभए `-1`। |
| `first` | `0` | आफ्नो चौडाइका लागि धेरै लामो पङ्क्तिमा, देखिने पहिलो ट्याब। |

`TabItem` भनेको `caption`, `marked` (सेभ नगरिएको: नामअघि `☼`) र `tooltip` हो।

पार्टहरू: `::tab` (हालकोमा `:selected`), `::close`, `::mark`, `::arrow`।

| मेथड | के गर्छ |
|---|---|
| `reveal(index)` | ट्याब *index* देखिने गरी स्क्रोल गर्छ |
| `scroll(delta)` | पङ्क्तिलाई *delta* ट्याब सार्छ |
| `tab_at(x)` | स्तम्भ *x* मुनिको ट्याब |

## इभेन्टहरू

| इभेन्ट | कहिले | ह्यान्डलर |
|---|---|---|
| `TabSelected(index)` | ट्याब थिचिँदा | `on_tab_selected` |
| `TabClosing(index)` | त्यसको `×` मा क्लिक गर्दा | `on_tab_closing` |
| `TabMoved(old, new)` | समातिएको ट्याब छिमेकीको आधाभन्दा पर ड्र्याग गर्दा | `on_tab_moved` |

दायाँ-क्लिकले *बन्द*, *सबै बन्द* र *यो बाहेक सबै बन्द* को मेनु खोल्छ, जसले पट्टीबाट बाहिरतिर `CloseTab`, `CloseAllTabs` र `CloseOtherTabs` (`navml.widgets.tab_strip.commands`) आदेशहरू माग्छन्: विन्डोले तिनलाई ह्यान्डल गर्छ। चौडाइका लागि धेरै लामो पङ्क्तिलाई व्हिल र एरोहरूले स्क्रोल गर्छन्।

## यो पनि हेर्नुहोस्

- [लाइब्रेरी सन्दर्भमा `TabStrip`](../../../reference/navml/widgets/tab_strip/tab_strip.md#tabstrip)
- [TabView](tab-view.md), [WindowStrip](window-strip.md), [Window](window.md)
- [इभेन्ट, आदेश र कुञ्जी](../05-events-commands-keys.md)
