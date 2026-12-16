<!-- source: c7cb46934b2d -->
# Widget

navkit को बेस क्लास, जुन स्क्रिनमा भएको हरेक कुरा हो: आफ्नो प्यारेन्टभित्रको एउटा आयत, चाइल्डहरूसहित, स्टाइलसिटबाट आएको स्टाइल, र यसलाई पेन्ट गर्ने `render`। तपाईंको आफ्नै विजेट एउटा सबक्लास हो जसले आफ्नो अवस्था `reactive` फिल्डहरूको रूपमा घोषणा गर्छ र तिनलाई पेन्ट गर्छ; तीमध्ये कुनै बदल्ने जुनसुकै कुराले यसलाई फेरि पेन्ट गर्छ।

![आफ्नै विजेटले कोरेका तीनवटा स्तर मिटर: CPU, Memory र Disk](../../en/widgets/shots/widget.svg)

## मार्कअपमा

रुटको कुनै बेस नभएको डकुमेन्ट, `Name:`, `Widget` बाट बन्छ। मार्कअपले अरू विजेटहरूबाट विजेट बनाउँछ; आफैंलाई पेन्ट गर्ने विजेटले त्यो काम आफ्नो हातले लेखिएको आधा भागको `render` मा गर्छ।

```nml
from navml.widgets.dialog.static_text import StaticText

#: A status line: a message on the left, the time on the right.
StatusLine:
    class default_height: 1

    #: What it says.
    property message: ""
    #: The time, as it is shown.
    property clock: "12:00"

    style:
        fg: black
        bg: cyan

    StaticText:
        x: 1
        width: max(0, parent.width - 8)
        height: 1
        text: root.message

    StaticText:
        x: max(0, parent.width - 6)
        width: 5
        height: 1
        text: root.clock
```

## Python मा

<!-- shot: 32x3 -->
```python
from navkit.reactive import reactive
from navkit.screen import Surface
from navkit.widget import Widget


class Level(Widget):
    """A caption and how full something is, as a bar."""

    caption: str = reactive("")
    value: int = reactive(0)          # out of 100

    #: The filled part of the bar, for a sheet to colour apart.
    parts = ("bar",)
    #: One row, unless whoever places it says more.
    default_height = 1

    def render(self, surface: Surface) -> None:
        room = max(0, self.width - 14)
        filled = room * min(100, max(0, self.value)) // 100
        surface.fill(0, 0, self.width, self.height, " ", self.style)
        surface.draw_text(0, 0, self.caption, self.style, 8)
        surface.fill(8, 0, filled, 1, "█", self.part_style("bar"))
        surface.fill(8 + filled, 0, room - filled, 1, "·", self.style)
        surface.draw_text(self.width - 5, 0, f"{self.value:3d}%", self.style)


def example() -> Widget:
    board = Widget()
    for row, (caption, value) in enumerate((("CPU", 37), ("Memory", 64), ("Disk", 91))):
        level = Level(parent=board)
        level.caption, level.value = caption, value
        level.pin_rect(0, row, 32, 1)
    return board
```

साधारण `Widget` सबक्लासले बेस क्लासका कुञ्जीशब्दहरू (ज्यामिति, `parent`, `inline_style`) मात्र लिन्छ: यसका आफ्नै रियाक्टिभ फिल्डहरू यो बनिसकेपछि असाइन गरिन्छन्। मार्कअप कम्पोनेन्ट र [Control](control.md) ले चाहिँ आफ्ना फिल्डहरू पनि कुञ्जीशब्दको रूपमा लिन्छन्। साधारण `Widget` ले कुनै छेउ बाइन्ड नगरिएसम्म आफ्ना चाइल्डहरूलाई आफ्नै आकारमा मिलाउँछ: `pin_rect` ले चारवटै बाइन्ड गर्छ।

स्टाइलसिटले नयाँ क्लासलाई यसको नामबाट, र यसका पार्टहरूलाई `::` पछि स्टाइल गर्छ:

```nss
Level            { fg: white; bg: blue }
Level::bar       { fg: yellow }
```

पाठ `draw_text` वा `draw_runs` ले पेन्ट गरिन्छ, कहिल्यै एकपटकमा एक सेल होइन, ताकि हिब्रू र अरबी सही क्रममा आऊन्।

## सबक्लासले के प्रयोग गर्छ

| नाम | के हो |
|---|---|
| `x`, `y`, `width`, `height` | प्यारेन्टमा यसको ठाउँ। तिनलाई कायम राख्न बाइन्ड गर्नुहोस् (`bind(lambda w: ...)`, `pin_rect`, `pin_edges`, `fill_parent`)। |
| `visible` | यो र यसका चाइल्डहरू पेन्ट हुने र पुग्न सकिने कि नसकिने। |
| `can_focus` | यसले किबोर्ड लिन्छ कि लिँदैन; `focus()` ले दिन्छ। |
| `tooltip` | यसमाथि माउस अडिँदा देखिने कुरा; धेरै कुरा पेन्ट गर्ने विजेटका लागि `tooltip_at(x, y)`। |
| `inline_style`, `merge_style()` | यसका आफ्नै घोषणाहरू, स्टाइलसिटका भन्दा माथि। `style` दुवैबाट कम्प्युट गरिन्छ। |
| `parts`, `part_style(name, **states)` | यसले आफ्नै रूपमा पेन्ट गर्ने टुक्राहरू, र हरेक कुनै अवस्थामा कस्तो देखिन्छ। |
| `default_height` | कुनै उचाइ नदिइएमा यसको उचाइ। |
| `render(surface)` | यसको आफ्नै निर्देशाङ्कमा यसलाई पेन्ट गर्छ। |
| `mounted()`, `unmounting()` | जब यो चलिरहेको ट्रीमा जोडिन्छ र त्यसबाट छुट्छ: इफेक्ट र टाइमरहरू यहीँ सुरु र बन्द हुन्छन्। |
| `on_key`, `on_mouse_click`, `on_<event>` | ह्यान्डलरहरू, सबै `async`; `True` भनेको सम्हालियो। |
| `keys` | एउटा कुञ्जी तालिका, `{"ctrl+s": Save}`। |
| `add(child)`, `remove(child)` | यसका चाइल्डहरू। |
| `emit(event)` | यसमा र यसका पुर्खाहरूमा इभेन्ट पठाउँछ। |

## यो पनि हेर्नुहोस्

- [लाइब्रेरी सन्दर्भमा `Widget`](../../../reference/navkit/widget.md#widget)
- [Control](control.md), संवाद बाकसले फोकस गर्न सक्ने हरेक कुराको बेस
- [Python बाट विजेटहरू](../11-widgets-from-python.md) र [स्टाइलसिट](../06-stylesheets.md)
