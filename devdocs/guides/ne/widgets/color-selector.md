<!-- source: 54ae5f94b021 -->
# ColorSelector

PC का सोह्र रङहरूको चार-गुणा-चारको ग्रिड, जसमध्ये एउटा छानिएको हुन्छ: Turbo Vision को `TColorSelector`। यसको साथी `ColorDisplay` ले छानिँदै गरेका रङहरूमा पाठको नमुना देखाउँछ। Navigator को *विकल्पहरू > रङहरू* यिनैबाट बनेको छ।

![अगाडिको रङ र पृष्ठभूमिको रङका सेलेक्टरहरू, छानिएको जोडीमा पाठको नमुनासहित](../../en/widgets/shots/color-selector.svg)

## मार्कअपमा

`color` भनेको `COLORS` भित्रको इन्डेक्स हो, जसमा सोह्रवटा नाम एट्रिब्युट बाइटको क्रममा छन्। दुईवटा सेलेक्टरमा बाइन्ड गरिएको `ColorDisplay` ले तिनीहरू बदलिँदा तिनलाई पछ्याउँछ:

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

## Python मा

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

एउटा सेलेक्टर बाह्र स्तम्भ (तीनका चारवटा कक्ष) र चार पङ्क्तिको हुन्छ। `choose(index)` भनेको कुञ्जी वा क्लिकले गर्ने काम हो; कल गर्नेसँग भएको रङ सोह्रमध्ये कुनै पनि नभए `color` `-1` हुन्छ, र त्यस बेला कुनै कक्ष चिन्ह लगाइँदैन।

## प्रोपर्टीहरू

| विजेट | प्रोपर्टी | पूर्वनिर्धारित | के हो |
|---|---|---|---|
| `ColorSelector` | `color` | `-1` | `COLORS` मा छानिएको रङको इन्डेक्स, वा कुनै नभए `-1`। |
| `ColorDisplay` | `sample` | `Style()` | नमुना कोरिने स्टाइल। |
| `ColorDisplay` | `text` | `" Text "` | देखाइने कुरा, दृश्यभरि दोहोरिने (अनुवादित)। |

रङहरू नामद्वारा पेन्ट गरिन्छन्, त्यसैले `blue` भनेको टर्मिनल वा पिन गरिएको प्यालेटले नीलोका लागि जे कोर्छ त्यही हो। `ColorDisplay` ले कहिल्यै किबोर्ड लिँदैन।

## कुञ्जीहरू

| कुञ्जी | के गर्छ |
|---|---|
| Left, Right | अघिल्लो वा अर्को रङ, घुमेर फेरि सुरुमा |
| Up, Down | एक पङ्क्ति माथि वा तल; किनाराबाट अर्को स्तम्भमा, त्यसैले थिचिराखेको कुञ्जीले हरेक रङ पार गर्छ |

क्लिकले पोइन्टरमुनिको कक्ष छान्छ; कुनै कक्षमाथि होभर गर्दा रङको नाम देखिन्छ।

## यो पनि हेर्नुहोस्

- [लाइब्रेरी सन्दर्भमा `ColorSelector`](../../../reference/navml/widgets/dialog/color_selector/color_selector.md#colorselector)
- [RadioButtons](radio-buttons.md), [Control](control.md)
- [स्टाइलसिट](../06-stylesheets.md)
