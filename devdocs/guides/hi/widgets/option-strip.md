<!-- source: 0c7682ce2495 -->
# OptionStrip

किसी विंडो के विकल्पों की एक पंक्ति, हर विकल्प कोष्ठकों में एक छोटा लेबल, जो चालू रहने पर रोशन रहता है और क्लिक से बदलता है, जैसे संपादक और व्यूअर के विकल्प उनके निचले फ़्रेम पर होते हैं: `═[↩]═[¶]═`। हर आइटम एक कमांड है: वह रोशन है या नहीं, यह कमांड का `checks` उत्तर है, और धूसर है या नहीं, यह उसका `enables`, इसलिए पट्टी और मेनू कभी असहमत नहीं हो सकते।

![एक विंडो, जिसके निचले फ़्रेम पर विकल्प पट्टी है, Wrap रोशन और Hidden नहीं](../../en/widgets/shots/option-strip.svg)

## मार्कअप में

```nml
from navml.widgets.option_strip import OptionStrip
from navml.widgets.window import Window

#: A window with its options on the bottom frame, right-aligned.
NotesWindow(Window):
    title: "Notes"

    OptionStrip:
        id: options
        target: root
        room: max(0, parent.width - 6)
        width: self.used_width
        height: 1
        anchors:
            right: 3
            bottom: 0
```

आइटम `OptionItem` हैं, जिनके लेबल कॉल करने योग्य (callable) होते हैं, इसलिए वे हाथ से लिखे आधे भाग से, कंस्ट्रक्टर के बाद दिए जाते हैं: `self.options.items = (OptionItem(ToggleWrap, lambda: "Wrap"), ...)`।

## Python में

<!-- shot: 40x9 -->
```python
from navkit.commands import Command
from navkit.reactive import bind, reactive
from navml.widgets.option_strip import OptionItem, OptionStrip
from navml.widgets.window import Window


class ToggleWrap(Command):
    title = "Wrap lines"


class ToggleHidden(Command):
    title = "Show hidden characters"


class Notes(Window):
    keys = {"ctrl+w": ToggleWrap}

    wrap: bool = reactive(True)
    hidden: bool = reactive(False)

    def checks(self, command):
        if isinstance(command, ToggleWrap):
            return self.wrap
        if isinstance(command, ToggleHidden):
            return self.hidden
        return super().checks(command)

    async def on_toggle_wrap(self, command) -> bool:
        self.wrap = not self.wrap
        return True

    async def on_toggle_hidden(self, command) -> bool:
        self.hidden = not self.hidden
        return True


def example() -> Notes:
    notes = Notes(title="Notes", x=2, y=1, width=36, height=7)
    strip = OptionStrip(parent=notes)
    strip.target = notes
    strip.items = (
        OptionItem(ToggleWrap, lambda: "Wrap", tooltip=lambda: "Wrap long lines"),
        OptionItem(ToggleHidden, lambda: "Hidden", tooltip=lambda: "Show tabs and line ends"),
    )
    strip.room = bind(lambda s: max(0, s.parent.width - 6))
    strip.width = bind(lambda s: s.used_width)
    strip.height = 1
    strip.x = bind(lambda s: s.parent.width - s.width - 3)
    strip.y = bind(lambda s: s.parent.height - 1)
    return notes
```

पट्टी केवल अपने आइटम पेंट करती है, उनके बीच कुछ नहीं, इसलिए फ़्रेम पर फ़्रेम की अपनी रेखा बीच से दिखती है। यह उसी के रंग लेती है जिसमें यह रखी है; लाइब्रेरी की स्टाइलशीट में रोशन आइटम को बाकी से अलग करने वाला कोई नियम नहीं है, इसलिए जहाँ यह रखी है वहाँ इसे एक नियम दें:

```nss
Notes OptionStrip::item:checked   { reverse: true }
Notes OptionStrip::item:disabled  { dim: true }
```

Ctrl+W (विंडो की कुंजी) और `[Wrap]` पर क्लिक एक ही कमांड चलाते हैं, और पट्टी उसी उत्तर से रोशन होती है; उसे कुछ बताना नहीं पड़ता।

## प्रॉपर्टी

| प्रॉपर्टी | डिफ़ॉल्ट | यह क्या है |
|---|---|---|
| `items` | `()` | `OptionItem`, बाएँ से दाएँ। बदले जाते हैं, कभी उसी जगह संशोधित नहीं किए जाते। |
| `target` | `None` | ये किसके विकल्प हैं: वह विजेट जहाँ से क्लिक की कमांड शुरू होती है, और जिसके `checks` और `enables` उत्तर देते हैं। |
| `room` | `0` | उपलब्ध कॉलम; जो आइटम इससे आगे निकलते, वे छोड़ दिए जाते हैं, सबसे अंतिम पहले। |
| `used_width` | कंप्यूटेड | दिखाए गए आइटम जितनी जगह लेते हैं, ताकि `width` इससे बाइंड हो सके। |

एक `OptionItem(command, label, lit=None, tooltip=None)`:

| फ़ील्ड | यह क्या है |
|---|---|
| `command` | क्लिक से चलने वाली कमांड, एक क्लास या एक इंस्टेंस। |
| `label` | कोष्ठकों के बीच का पाठ देने वाला callable; `""` आइटम को फ़िलहाल छोड़ देता है। |
| `lit` | कमांड के `checks` को ओवरराइड करने वाला callable: स्विच के बजाय किसी मान के लिए रोशन। |
| `tooltip` | आइटम क्या है, यह देने वाला callable; उसकी कमांड से बंधी कुंजी इसके बाद जोड़ी जाती है। |

`option_label(word, (unicode, nerd), glyphs)` ऐसा चिह्न चुनता है जिसे टर्मिनल का ग्लिफ़ स्तर बना सके, वरना शब्द। `::item` पार्ट `:checked` (चालू) और `:disabled` (उसकी कमांड नहीं चल सकती) अवस्थाएँ लेता है।

## यह भी देखें

- [लाइब्रेरी संदर्भ में `OptionStrip`](../../../reference/navml/widgets/option_strip/option_strip.md#optionstrip)
- [Window](window.md), जिसके फ़्रेम पर यह आमतौर पर रहती है
- `checks` और `enables` के लिए [इवेंट, कमांड और कुंजियाँ](../05-events-commands-keys.md)
