<!-- source: bb334b16b18d -->
# Control

हर उस चीज़ का आधार जिसमें संवाद बॉक्स कीबोर्ड दे सकता है: Turbo Vision का फ़ोकस लेने योग्य व्यू। `Control` एक [Widget](widget.md) है जो अक्षम न होने पर फ़ोकस लेता है, अपने `~X~` अक्षर का उत्तर देता है और अपनी घोषित प्रॉपर्टी को कंस्ट्रक्टर कीवर्ड के रूप में लेता है। जो कंट्रोल लाइब्रेरी में नहीं है, उसके लिए इसका सबक्लास बनाएँ।

![Control पर बना मात्रा बदलने वाला स्टेपर और OK बटन वाला संवाद बॉक्स](../../en/widgets/shots/control.svg)

## मार्कअप में

कंट्रोल का मार्कअप वाला आधा भाग घोषित करता है कि उसमें क्या है; वह कैसे पेंट होता है और कुंजियाँ क्या करती हैं, यह हाथ से लिखे आधे भाग का काम है (`stepper.nml` के बगल में `stepper.py`):

```nml
from navml.widgets.dialog.control import Control

#: A number changed with the arrows, between two bounds.
Stepper(Control):
    class default_height: 1

    #: The caption, with its ~letter~.
    property text: ""
    property value: 1
    property minimum: 0
    property maximum: 99
```

संवाद बॉक्स में रखा जाने पर यह किसी भी कंट्रोल जैसा है: `text: "~Q~uantity"` और `value: 3` के साथ `Stepper:`, और संवाद बॉक्स का Tab क्रम, इसका अक्षर और `disabled` तुरंत काम करते हैं।

## Python में

<!-- shot: 40x10 -->
```python
from navkit.events import KeyEvent
from navkit.reactive import reactive
from navkit.screen import Surface
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.control import Control
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.static_text import draw_caption


class Stepper(Control):
    """A number changed with the arrows, between two bounds."""

    text: str = reactive("")
    value: int = reactive(1)
    minimum: int = reactive(0)
    maximum: int = reactive(99)

    parts = ("shortcut", "value")
    default_height = 1

    def render(self, surface: Surface) -> None:
        surface.fill(0, 0, self.width, self.height, " ", self.style)
        used = draw_caption(surface, 0, 0, self.text, self.style, self.part_style("shortcut"))
        surface.draw_text(used + 1, 0, f" ◄ {self.value:>2} ► ", self.part_style("value"))

    async def on_key(self, event: KeyEvent) -> bool:
        if self.inert:
            return False
        if event.key in ("left", "-"):
            self.value = max(self.minimum, self.value - 1)
        elif event.key in ("right", "plus"):
            self.value = min(self.maximum, self.value + 1)
        else:
            return False
        return True


def example() -> Dialog:
    dialog = Dialog(title="Order", buttons="none", modal_width=34, modal_height=8)
    Stepper(parent=dialog, x=3, y=2, width=24, text="~Q~uantity", value=3, maximum=10)
    Button("~O~K", parent=dialog, x=11, y=4, width=10, height=2, default=True)
    return dialog
```

`take_declared` ही `Stepper(value=3)` को काम करने देता है: क्लास की घोषित हर रिएक्टिव प्रॉपर्टी एक कीवर्ड है। संवाद बॉक्स का पहला कंट्रोल कीबोर्ड लेता है, इसलिए चित्र में स्टेपर फ़ोकस में दिखता है।

स्टाइलशीट इसे इसके क्लास नाम, इसके पार्ट और अवस्थाओं से स्टाइल करती है (थीम के अपने वेरिएबल इसे संवाद बॉक्स के रूप-रंग में रखते हैं):

```nss
Stepper                  { fg: $dialog-label-normal-fg; bg: $dialog-label-normal-bg }
Stepper::shortcut        { fg: $dialog-label-shortcut-fg }
Stepper::value           { fg: $dialog-input-normal-fg; bg: $dialog-input-normal-bg }
Stepper:focused::value   { fg: $dialog-input-selected-fg; bg: $dialog-input-selected-bg }
```

## यह Widget में क्या जोड़ता है

| नाम | यह क्या है |
|---|---|
| `accepts_focus` | क्लास ऐट्रिब्यूट: सक्षम होने पर यह कीबोर्ड लेगा या नहीं। [Label](label.md) के लिए `False`। |
| `disabled` | इसे Tab क्रम से बाहर करता है और धूसर कर देता है; जब तक यह या इसका कोई पूर्वज अक्षम है, `inert` सत्य रहता है। |
| `can_focus` | `accepts_focus and not inert` से बाइंड है: इसे पढ़ें, इसमें मान असाइन न करें। |
| `key` | यह नाम से क्या संपादित करता है, उस पेज के लिए जो अपने कंट्रोल को इसी से भरता और उनके मान इकट्ठा करता है। |
| `shortcut` | कंप्यूटेड मान: इसके `text` का `~letter~`, छोटे अक्षर में, या `""`। |
| `shortcut_match(letter)` | क्या अक्षर अभी इस तक पहुँचता है। |
| `activate(letter)` | अक्षर क्या करता है: फ़ोकस करना, जब तक कोई सबक्लास इससे अधिक न कहे (बटन दब जाता है)। |
| `on_mouse_click` | बाएँ बटन के दबने पर फ़ोकस करता है और कुछ भी अपने नाम नहीं करता: ओवरराइड में इसे पहले कॉल करें। |

`parse_shortcut("~O~K")` से `("OK", 0, "o")` मिलता है; `shortcut_runs` और `draw_caption` कैप्शन को उसके हाइलाइट किए गए अक्षर के साथ एक ही कॉल में पेंट करते हैं।

## यह भी देखें

- [लाइब्रेरी संदर्भ में `Control`](../../../reference/navml/widgets/dialog/control/control.md#control)
- [Cluster](cluster.md), चेक बॉक्स और रेडियो बटन के पीछे का कंट्रोल
- [Widget](widget.md), और [संवाद बॉक्स और कंट्रोल](../09-dialogs-and-controls.md)
