<!-- source: 3ba862d1356b -->
# HexLine

अर्को लाइनको पाठका बाइटहरू हेक्स जोडीका रूपमा, हेक्समै सम्पादन गरिने: DOS Navigator को `THexLine`, जसलाई दर्शकको *खोज्नुहोस्* बाकसले *खोज्ने* मुनि राख्छ। यसले आफ्नो `link` ले नाम दिएको [InputLine](input-line.md) को पाठ देखाउँछ र सम्पादन गर्छ; कुनै एकमा टाइप गर्दा दुवै बदलिन्छन्।

![पाठ लाइन भएको संवाद बाकस, र त्यसमुनि उही पाठ हेक्स बाइटका रूपमा](../../en/widgets/shots/hex-line.svg)

## मार्कअपमा

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.hex_line import HexLine
from navml.widgets.dialog.input_line import InputLine
from navml.widgets.dialog.label import Label

#: Search for text or bytes.
SearchDialog(Dialog):
    modal_width: 48
    modal_height: 11
    title: "Find"

    Label:
        x: 2
        y: 2
        width: 6
        text: "~T~ext"
        link: text

    InputLine:
        id: text
        x: 9
        y: 2
        anchors:
            right: 2

    Label:
        x: 2
        y: 4
        width: 6
        text: "~H~ex"
        link: bytes

    HexLine:
        id: bytes
        x: 9
        y: 4
        height: 1
        anchors:
            right: 2
        link: text
```

## Python मा

<!-- shot: 54x13 -->
```python
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.hex_line import HexLine
from navml.widgets.dialog.input_line import InputLine
from navml.widgets.dialog.label import Label


def example() -> Dialog:
    dialog = Dialog(title="Find", modal_width=48, modal_height=11)
    text = InputLine(parent=dialog, x=9, y=2, width=37, value="Navigator")
    hexes = HexLine(parent=dialog, x=9, y=4, width=37, height=1, link=text)
    Label(parent=dialog, x=2, y=2, width=6, text="~T~ext", link=text)
    Label(parent=dialog, x=2, y=4, width=6, text="~H~ex", link=hexes)
    return dialog
```

`data` मा बाइटहरू हुन्छन्। ती `encoding` मा लेखिएको पाठ हुन्, तर हेक्स सम्पादनले त्यो एन्कोडिङमा पाठ नै नहुने बाइटहरू बनाउन सक्छ (UTF-8 मा `FF`): `data` ले तिनलाई राख्छ, र पाठ लाइनले डिकोड नहुने भागका लागि `U+FFFD` देखाउँछ। तपाईंलाई बाइटहरू नै चाहिएका हुन् भने पाठ होइन, `data` पढ्नुहोस्।

## प्रोपर्टीहरू

| प्रोपर्टी | पूर्वनिर्धारित | के हो |
|---|---|---|
| `link` | `None` | यसले पाठ देखाउने `InputLine`; मार्कअपमा, उही डकुमेन्टको एउटा `id`। |
| `encoding` | `"utf-8"` | पाठ बाइटमा कुन एन्कोडिङमा छ। |
| `data` | `b""` | बाइटहरू, हरेक सम्पादनमा पूरै बदलिने। |
| `cursor` | `0` | कर्सर भएको बाइट। |
| `low` | `False` | कर्सर बाइटको तल्लो निबलमा छ कि छैन। |

## कुञ्जीहरू

| कुञ्जी | के गर्छ |
|---|---|
| `0`-`9`, `A`-`F` | माथिल्लो निबल, अनि तल्लो निबल सेट गर्छ, अनि अगाडि बढ्छ; अन्त्यभन्दा पर भए पहिले एउटा `00` बाइट थपिन्छ |
| Left, Right | एक निबल सार्छ |
| Backspace | अघिल्लो बाइट मेटाउँछ (तल्लो निबलमा हुँदा, कर्सरमुनिको बाइट) |
| Delete | कर्सरमुनिको बाइट मेटाउँछ |
| Up | अघिल्लो कन्ट्रोल, Shift+Tab जस्तै |

अरू कुनै पनि छापिने कुञ्जी निलिन्छ। Tab, Enter र Esc संवाद बाकसका हुन्। दुईवटा कर्सरले एकअर्कालाई पछ्याउँछन्, र मिरर गरिएको स्क्रिनमा पनि लाइन बायाँबाट दायाँ नै रहन्छ।

## यो पनि हेर्नुहोस्

- [लाइब्रेरी सन्दर्भमा `HexLine`](../../../reference/navml/widgets/dialog/hex_line/hex_line.md#hexline)
- [InputLine](input-line.md), [MaskedLine](masked-line.md)
- [संवाद बाकस र कन्ट्रोलहरू](../09-dialogs-and-controls.md)
