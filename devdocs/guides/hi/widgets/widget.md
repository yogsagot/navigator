<!-- source: c7cb46934b2d -->
# Widget

navkit की बेस क्लास, स्क्रीन पर जो कुछ भी है वह यही है: अपने पैरेंट में एक आयत, चाइल्ड के साथ, स्टाइलशीट से मिली स्टाइल, और एक `render` जो उसे पेंट करता है। आपका अपना विजेट एक सबक्लास है जो अपनी स्थिति को `reactive` फ़ील्ड के रूप में घोषित करता है और उन्हें पेंट करता है; उनमें से किसी को भी बदलने वाली हर चीज़ उसे फिर से पेंट करती है।

![अपने ही विजेट से बने तीन स्तर मीटर: CPU, Memory और Disk](../../en/widgets/shots/widget.svg)

## मार्कअप में

जिस डॉक्यूमेंट के रूट का कोई बेस नहीं है, `Name:`, वह `Widget` से निकलता है। मार्कअप दूसरे विजेटों से एक विजेट बनाता है; जो विजेट ख़ुद को पेंट करता है वह यह अपने हाथ से लिखे आधे भाग के `render` में करता है।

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

## Python में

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

साधारण `Widget` सबक्लास केवल बेस क्लास के कीवर्ड लेता है (ज्यामिति, `parent`, `inline_style`): उसके अपने रिएक्टिव फ़ील्ड उसके बनने के बाद असाइन किए जाते हैं। मार्कअप कंपोनेंट और [Control](control.md) अपने फ़ील्ड भी कीवर्ड के रूप में लेते हैं। साधारण `Widget` अपने चाइल्ड को अपने आकार में फैला देता है, जब तक कोई किनारा बाइंड न हो: `pin_rect` चारों को बाइंड करता है।

स्टाइलशीट नई क्लास को उसके नाम से स्टाइल करती है, और उसके पार्ट को `::` के बाद:

```nss
Level            { fg: white; bg: blue }
Level::bar       { fg: yellow }
```

पाठ `draw_text` या `draw_runs` से पेंट किया जाता है, कभी एक-एक सेल करके नहीं, ताकि हिब्रू और अरबी सही क्रम में आएँ।

## सबक्लास क्या उपयोग करता है

| नाम | यह क्या है |
|---|---|
| `x`, `y`, `width`, `height` | पैरेंट में इसकी जगह। इन्हें बनाए रखने के लिए बाइंड करें (`bind(lambda w: ...)`, `pin_rect`, `pin_edges`, `fill_parent`)। |
| `visible` | क्या यह और इसके चाइल्ड पेंट किए जाते हैं और उन तक पहुँचा जा सकता है। |
| `can_focus` | क्या यह कीबोर्ड लेता है; `focus()` इसे कीबोर्ड देता है। |
| `tooltip` | इस पर माउस रुकने पर क्या दिखता है; कई चीज़ें पेंट करने वाले विजेट के लिए `tooltip_at(x, y)`। |
| `inline_style`, `merge_style()` | इसकी अपनी घोषणाएँ, स्टाइलशीट वालों के ऊपर। `style` दोनों से कंप्यूट होती है। |
| `parts`, `part_style(name, **states)` | वे हिस्से जिन्हें यह अपने-अपने रूप में पेंट करता है, और किसी स्थिति में हर एक कैसा दिखता है। |
| `default_height` | इसकी ऊँचाई, जब कोई न दी गई हो। |
| `render(surface)` | इसे पेंट करता है, इसके अपने निर्देशांकों में। |
| `mounted()`, `unmounting()` | जब यह किसी लाइव ट्री में जुड़ता है और उसे छोड़ता है: इफ़ेक्ट और टाइमर यहाँ शुरू और बंद होते हैं। |
| `on_key`, `on_mouse_click`, `on_<event>` | हैंडलर, सभी `async`; `True` का अर्थ है संभाल लिया गया। |
| `keys` | एक कुंजी तालिका, `{"ctrl+s": Save}`। |
| `add(child)`, `remove(child)` | इसके चाइल्ड। |
| `emit(event)` | इसे और इसके पूर्वजों को एक इवेंट भेजता है। |

## यह भी देखें

- [लाइब्रेरी संदर्भ में `Widget`](../../../reference/navkit/widget.md#widget)
- [Control](control.md), हर उस चीज़ का आधार जिसे संवाद बॉक्स फ़ोकस कर सकता है
- [Python से विजेट](../11-widgets-from-python.md) और [स्टाइलशीट](../06-stylesheets.md)
