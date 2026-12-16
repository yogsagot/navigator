<!-- source: bb334b16b18d -->
# Control

संवाद बाकसले किबोर्ड राख्न सक्ने हरेक कुराको आधार: Turbo Vision को फोकस लिन सक्ने भ्यु। `Control` एउटा [Widget](widget.md) हो, जसले असक्षम नभएसम्म फोकस लिन्छ, आफ्नो `~X~` अक्षरको जवाफ दिन्छ, र आफ्ना घोषित प्रोपर्टीहरूलाई कन्स्ट्रक्टरको कुञ्जीशब्दका रूपमा लिन्छ। लाइब्रेरीमा नभएको कन्ट्रोल चाहिँदा यसको सबक्लास बनाउनुहोस्।

![Control मा बनाइएको परिमाण बढाउने-घटाउने स्टेपर र OK बटन भएको संवाद बाकस](../../en/widgets/shots/control.svg)

## मार्कअपमा

कन्ट्रोलको मार्कअप आधा भागले यसले के राख्छ भनी घोषणा गर्छ; यसले कसरी पेन्ट गर्छ र कुञ्जीहरूले के गर्छन् भन्ने कुरा हातले लेखिएको आधा भागको हो (`stepper.nml` छेउको `stepper.py`):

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

संवाद बाकसमा राखिएपछि यो जुनसुकै कन्ट्रोलजस्तै हुन्छ: `text: "~Q~uantity"` र `value: 3` सहितको `Stepper:`, अनि संवाद बाकसको Tab क्रम, यसको अक्षर र `disabled` तुरुन्तै काम गर्छन्।

## Python मा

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

`Stepper(value=3)` लाई काम गर्न दिने कुरा `take_declared` हो: क्लासले घोषणा गरेको हरेक रियाक्टिभ एउटा कुञ्जीशब्द हो। संवाद बाकसको पहिलो कन्ट्रोलले किबोर्ड लिन्छ, त्यसैले चित्रमा स्टेपर फोकसमा देखिन्छ।

स्टाइलसिटले यसलाई यसको क्लासको नाम, पार्ट र अवस्थाहरूद्वारा स्टाइल गर्छ (थिमका आफ्नै भेरिएबलहरूले यसलाई संवाद बाकसकै रूपमा राख्छन्):

```nss
Stepper                  { fg: $dialog-label-normal-fg; bg: $dialog-label-normal-bg }
Stepper::shortcut        { fg: $dialog-label-shortcut-fg }
Stepper::value           { fg: $dialog-input-normal-fg; bg: $dialog-input-normal-bg }
Stepper:focused::value   { fg: $dialog-input-selected-fg; bg: $dialog-input-selected-bg }
```

## यसले Widget मा के थप्छ

| नाम | के हो |
|---|---|
| `accepts_focus` | क्लास एट्रिब्युट: सक्षम हुँदा यसले किबोर्ड लिन्थ्यो कि लिँदैनथ्यो। [Label](label.md) का लागि `False`। |
| `disabled` | यसलाई Tab क्रमबाट हटाउँछ र धमिलो बनाउँछ; यो वा यसको कुनै पुर्खा असक्षम हुँदासम्म `inert` सत्य हुन्छ। |
| `can_focus` | `accepts_focus and not inert` मा बाइन्ड गरिएको: पढ्नुहोस्, असाइन नगर्नुहोस्। |
| `key` | यसले के सम्पादन गर्छ, नामद्वारा, आफ्ना कन्ट्रोलहरूलाई त्यसैद्वारा मान दिने र सङ्कलन गर्ने पृष्ठका लागि। |
| `shortcut` | कम्प्युटेड: यसको `text` को `~letter~`, सानो अक्षरमा, वा `""`। |
| `shortcut_match(letter)` | त्यो अक्षर अहिले यसमा पुग्छ कि पुग्दैन। |
| `activate(letter)` | अक्षरले के गर्छ: फोकस गर्छ, सबक्लासले अरू केही नभनेसम्म (बटन थिचिन्छ)। |
| `on_mouse_click` | बायाँ थिचाइमा फोकस गर्छ, र केही पनि दाबी गर्दैन: ओभरराइडबाट पहिले यसलाई कल गर्नुहोस्। |

`parse_shortcut("~O~K")` ले `("OK", 0, "o")` दिन्छ; `shortcut_runs` र `draw_caption` ले क्याप्सनलाई यसको अक्षर हाइलाइट गरेर एकै कलमा पेन्ट गर्छन्।

## यो पनि हेर्नुहोस्

- [लाइब्रेरी सन्दर्भमा `Control`](../../../reference/navml/widgets/dialog/control/control.md#control)
- [Cluster](cluster.md), चेक बाकस र रेडियो बटनहरूको पछाडिको कन्ट्रोल
- [Widget](widget.md), र [संवाद बाकस र कन्ट्रोलहरू](../09-dialogs-and-controls.md)
