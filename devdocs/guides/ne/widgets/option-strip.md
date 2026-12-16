<!-- source: 0c7682ce2495 -->
# OptionStrip

विन्डोका विकल्पहरूको एउटा पङ्क्ति, हरेक कोष्ठकभित्र छोटो लेबल, अन हुँदा उज्यालो र क्लिकले बदलिने, जसरी सम्पादक र दर्शकका विकल्पहरू तिनको तल्लो फ्रेममा हुन्छन्: `═[↩]═[¶]═`। हरेक वस्तु एउटा आदेश हो: त्यो उज्यालो छ कि छैन भन्ने आदेशको `checks` को उत्तर हो, धमिलो छ कि छैन भन्ने त्यसको `enables` को, त्यसैले पट्टी र मेनुहरू कहिल्यै असहमत हुन सक्दैनन्।

![तल्लो फ्रेममा विकल्प पट्टी भएको विन्डो, Wrap उज्यालो र Hidden होइन](../../en/widgets/shots/option-strip.svg)

## मार्कअपमा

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

वस्तुहरू `OptionItem` हरू हुन्, जसका लेबलहरू कल गर्न मिल्ने (callable) हुन्छन्, त्यसैले ती हातले लेखिएको आधा भागबाट, कन्स्ट्रक्टरपछि दिइन्छन्: `self.options.items = (OptionItem(ToggleWrap, lambda: "Wrap"), ...)`।

## Python मा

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

पट्टीले आफ्ना वस्तुहरू मात्र पेन्ट गर्छ, तिनको बीचमा केही होइन, त्यसैले फ्रेममा फ्रेमकै लाइन देखिन्छ। यसले आफू बसेको ठाउँको रङ लिन्छ; लाइब्रेरीको सिटमा उज्यालो वस्तुलाई बाँकीबाट छुट्याउने कुनै नियम छैन, त्यसैले यो बसेको ठाउँमा यसलाई एउटा दिनुहोस्:

```nss
Notes OptionStrip::item:checked   { reverse: true }
Notes OptionStrip::item:disabled  { dim: true }
```

Ctrl+W (विन्डोको कुञ्जी) र `[Wrap]` मा क्लिकले एउटै आदेश चलाउँछन्, र पट्टी एउटै उत्तरबाट उज्यालो हुन्छ; यसलाई केहीले भन्नुपर्दैन।

## प्रोपर्टीहरू

| प्रोपर्टी | पूर्वनिर्धारित | के हो |
|---|---|---|
| `items` | `()` | `OptionItem` हरू, बायाँबाट दायाँ। बदलिन्छ, ठाउँमै कहिल्यै परिवर्तन गरिँदैन। |
| `target` | `None` | यी कसका विकल्प हुन्: क्लिकको आदेश सुरु हुने विजेट, र जसका `checks` र `enables` ले उत्तर दिन्छन्। |
| `room` | `0` | उपलब्ध स्तम्भहरू; यसलाई नाघ्ने वस्तुहरू छाडिन्छन्, अन्तिमबाट सुरु गरेर। |
| `used_width` | computed | देखाइएका वस्तुहरूले लिने ठाउँ, `width` लाई बाइन्ड गर्नका लागि। |

`OptionItem(command, label, lit=None, tooltip=None)`:

| फिल्ड | के हो |
|---|---|
| `command` | क्लिकले चलाउने आदेश, क्लास वा इन्स्ट्यान्स। |
| `label` | कोष्ठकबीचको पाठ दिने callable; `""` ले वस्तुलाई अहिलेका लागि छाड्छ। |
| `lit` | आदेशको `checks` लाई ओभरराइड गर्ने callable: स्विचको सट्टा कुनै मानका लागि उज्यालो। |
| `tooltip` | वस्तु के हो भन्ने दिने callable; त्यसको आदेशमा बाँधिएको कुञ्जी त्यसपछि थपिन्छ। |

`option_label(word, (unicode, nerd), glyphs)` ले टर्मिनलको ग्लिफ तहले कोर्न सक्ने चिन्ह छान्छ, नत्र शब्द। `::item` पार्टले `:checked` (अन) र `:disabled` (यसको आदेश चल्न सक्दैन) अवस्थाहरू लिन्छ।

## यो पनि हेर्नुहोस्

- [लाइब्रेरी सन्दर्भमा `OptionStrip`](../../../reference/navml/widgets/option_strip/option_strip.md#optionstrip)
- [Window](window.md), जसको फ्रेममा यो प्रायः बस्छ
- `checks` र `enables` का लागि [इभेन्ट, आदेश र कुञ्जी](../05-events-commands-keys.md)
