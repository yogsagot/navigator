<!-- source: 54ae5f94b021 -->
# ColorSelector

PC के सोलह रंगों का चार-गुणा-चार ग्रिड, जिनमें से एक चुना गया है: Turbo Vision का `TColorSelector`। इसका साथी `ColorDisplay` चुने जा रहे रंगों में पाठ का एक नमूना दिखाता है। Navigator में *विकल्प > रंग* इन्हीं से बना है।

![एक अग्रभूमि और एक पृष्ठभूमि रंग सेलेक्टर, साथ में चुनी गई जोड़ी में पाठ का नमूना](../../en/widgets/shots/color-selector.svg)

## मार्कअप में

`color` `COLORS` में एक इंडेक्स है, जो ऐट्रिब्यूट बाइट के क्रम में सोलह नाम हैं। दो सेलेक्टर से बाइंड किया गया `ColorDisplay` उनके बदलने पर उनका अनुसरण करता है:

```nml
from navkit.style import Style
from navkit.stylesheet import COLOR_NAMES
from navml.widgets.dialog.color_selector import COLORS, ColorDisplay, ColorSelector
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.label import Label

#: Pick a pair of colours.
ColoursDialog(Dialog):
    modal_width: 36
    modal_height: 14
    title: "Colours"

    Label:
        x: 2
        y: 2
        width: 12
        text: "~F~oreground"
        link: fore

    ColorSelector:
        id: fore
        x: 2
        y: 3
        width: 12
        height: 4
        color: 14

    Label:
        x: 18
        y: 2
        width: 12
        text: "~B~ackground"
        link: back

    ColorSelector:
        id: back
        x: 18
        y: 3
        width: 12
        height: 4
        color: 1

    ColorDisplay:
        x: 2
        y: 8
        width: 28
        height: 1
        sample: Style(fg=COLOR_NAMES[COLORS[max(0, fore.color)]], bg=COLOR_NAMES[COLORS[max(0, back.color)]])
```

## Python में

<!-- shot: 42x16 -->
```python
from navkit.reactive import bind
from navkit.style import Style
from navkit.stylesheet import COLOR_NAMES
from navml.widgets.dialog.color_selector import COLORS, ColorDisplay, ColorSelector
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.label import Label


def example() -> Dialog:
    dialog = Dialog(title="Colours", modal_width=36, modal_height=14)
    fore = ColorSelector(parent=dialog, x=2, y=3, width=12, height=4, color=COLORS.index("yellow"))
    back = ColorSelector(parent=dialog, x=18, y=3, width=12, height=4, color=COLORS.index("blue"))
    Label(parent=dialog, x=2, y=2, width=12, text="~F~oreground", link=fore)
    Label(parent=dialog, x=18, y=2, width=12, text="~B~ackground", link=back)
    sample = ColorDisplay(parent=dialog, x=2, y=8, width=28, height=1)
    sample.sample = bind(lambda _: Style(fg=COLOR_NAMES[COLORS[max(0, fore.color)]],
                                          bg=COLOR_NAMES[COLORS[max(0, back.color)]]))
    return dialog
```

सेलेक्टर बारह कॉलम (तीन-तीन के चार सेल) और चार पंक्ति का होता है। `choose(index)` वही है जो कोई कुंजी या क्लिक करता है; जब कॉल करने वाले के पास सोलह में से कोई रंग न हो, तो `color` `-1` होता है, और तब कोई सेल चिह्नित नहीं होता।

## प्रॉपर्टी

| विजेट | प्रॉपर्टी | डिफ़ॉल्ट | यह क्या है |
|---|---|---|---|
| `ColorSelector` | `color` | `-1` | चुने गए रंग का `COLORS` में इंडेक्स, या कोई न हो तो `-1`। |
| `ColorDisplay` | `sample` | `Style()` | वह स्टाइल जिसमें नमूना बनाया जाता है। |
| `ColorDisplay` | `text` | `" Text "` | जो दिखाया जाता है, पूरे व्यू में दोहराया हुआ (अनुवादित)। |

रंग नाम से पेंट किए जाते हैं, इसलिए `blue` वही है जो टर्मिनल, या कोई पिन किया गया पैलेट, नीले के लिए बनाता है। `ColorDisplay` कभी कीबोर्ड नहीं लेता।

## कुंजियाँ

| कुंजी | यह क्या करती है |
|---|---|
| Left, Right | पिछला या अगला रंग, अंत से फिर शुरू पर |
| Up, Down | एक पंक्ति ऊपर या नीचे; किनारे से आगे अगले कॉलम पर, इसलिए दबाए रखी गई कुंजी हर रंग से गुज़रती है |

क्लिक पॉइंटर के नीचे वाला सेल चुनता है; किसी सेल पर माउस ले जाने से रंग का नाम दिखता है।

## यह भी देखें

- [लाइब्रेरी संदर्भ में `ColorSelector`](../../../reference/navml/widgets/dialog/color_selector/color_selector.md#colorselector)
- [RadioButtons](radio-buttons.md), [Control](control.md)
- [स्टाइलशीट](../06-stylesheets.md)
