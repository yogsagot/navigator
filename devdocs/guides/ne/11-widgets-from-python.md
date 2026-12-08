<!-- source: 5d5c54aadec6 -->
# Python बाट विजेटहरू

मार्कअपले गर्ने सबै काम Python मा गर्न सकिन्छ: मार्कअपले Python मात्र जेनेरेट गर्छ। यो पृष्ठले कोडमा विजेटहरू बनाउँछ, बदल्छ, बाइन्ड गर्छ, भेट्टाउँछ, फोकस गर्छ र हटाउँछ, र अन्तमा पिरोल्ने नियमहरू बताउँछ।

## बनाउने

हरेक [`Widget`](../../reference/navkit/widget.md#widget) ले आफ्नो ज्यामिति र `parent` किवर्डका रूपमा लिन्छ। कम्पोनेन्टले आफूले घोषणा गरेका सबै प्रोपर्टी पनि लिन्छ:

```python
from navkit.widget import Widget
from navml.widgets import Button, Dialog, Field, Label

root = Widget(width=80, height=24)
panel = Widget(parent=root, x=0, y=1, width=40, height=20)   # added to root
dialog = Dialog(title="Connect", buttons="ok-cancel", modal_width=50, modal_height=9)
host = Field(parent=dialog, x=2, y=2, width=46, label_text="~H~ost", label_width=8)
ok = Button("~G~o", parent=dialog, x=2, y=5, width=11, height=2, default=True)
```

कम्पोनेन्टको मार्कअपले बनाउने हरेक चाइल्ड कन्स्ट्रक्टरपछि भइसकेको हुन्छ: `dialog.ok`, `dialog.cancel`, `host.entry`।

## थप्ने र राख्ने

`parent.add(child)` (वा कन्स्ट्रक्टरमा `parent=`) ले विजेट जोड्छ। स्क्रिनमा पहिल्यै भएको विजेटमा थपिएमा, यसको लेआउट तुरुन्तै हुन्छ र माउन्ट गरिन्छ।

सादा `Widget` प्यारेन्टले आफ्ना चाइल्डहरूलाई आफ्नै आकारमा मिलाउँछ, कुनै किनारा **बाइन्ड** गरिएको छैन भने। चाइल्ड आफैँ राख्न, यसलाई बाइन्ड गर्नुहोस्:

```python
from navkit.widget import Widget

root = Widget(width=80, height=24)
status = Widget(parent=root)
status.pin_rect(0, 23, 80, 1)                 # this rectangle, kept
backdrop = Widget(parent=root)
backdrop.fill_parent()                        # the parent's whole area, following it
sidebar = Widget(parent=root)
sidebar.pin_edges(left=0, top=1, bottom=1)    # insets, as markup's anchors:
sidebar.width = 20
```

मार्कअप कम्पोनेन्ट (`Dialog`, `Window`) का चाइल्डहरूले दिइएको कुरा राख्छन्: कम्पोनेन्टले कहिल्यै आफ्ना चाइल्डहरूको लेआउट गर्दैन।

## आफ्नै विजेट, स्क्रिनबिना चलाइएको

<!-- test -->
```python
from navkit.application import Application
from navkit.events import KeyEvent
from navkit.reactive import reactive
from navkit.screen import Surface
from navkit.widget import Widget
from navigator.testing import FakeTerminal, run_app


class Counter(Widget):
    count: int = reactive(0)

    def __init__(self, **kwargs) -> None:
        super().__init__(**kwargs)
        self.can_focus = True

    def render(self, surface: Surface) -> None:
        surface.draw_text(0, 0, f"Count: {self.count}", self.style, self.width)

    async def on_key(self, event: KeyEvent) -> bool:
        if event.key == "+":
            self.count += 1          # a reactive write: the widget repaints
            return True
        return False                 # not ours: let it go on


root = Widget()
counter = Counter(parent=root)
counter.pin_rect(2, 1, 20, 1)
terminal = FakeTerminal(40, 5)
app = Application(root, terminal=terminal)

run_app(app, [
    lambda app: counter.focus(),
    KeyEvent(key="+", char="+"),
    KeyEvent(key="+", char="+"),
])
assert counter.count == 2
assert "Count: 0" in terminal.frames[0]
```

- हरेक `on_*` ह्यान्डलर `async def` हुन्छ; सिन्क्रोनस ह्यान्डलर क्लास बन्दा नै अस्वीकार गरिन्छ।
- इभेन्ट खपत गरेमा ह्यान्डलरले True फर्काउँछ।
- जहाँसुकै लेखिएको रियाक्टिभ एट्रिब्युटले त्यसलाई पढ्ने सबैलाई फेरि पेन्ट गर्छ।

## प्रोपर्टीहरू बदल्ने

रियाक्टिभ एट्रिब्युटमा मान दिनुहोस्, र त्यसलाई पढ्ने सबैले पछ्याउँछन्। दुई कुरा अस्वीकार हुन्छन् वा छुट्छन्:

- **सक्रिय बाइन्डिङमाथि मान दिँदा एक्सेप्सन उठ्छ।** पहिले यसलाई `unbind()` गर्नुहोस्।
- **कलेक्सन बदलिएको गनिन यसलाई परिवर्तन (mutate) होइन, प्रतिस्थापन गर्नुपर्छ**: `w.items = [*w.items, "new"]`, कहिल्यै `w.items.append("new")` होइन।

<!-- test -->
```python
from navkit.reactive import ReactiveError, bind, is_bound, unbind
from navkit.widget import Widget

root = Widget(width=80, height=24)
side = Widget(parent=root)
side.width = bind(lambda w: w.parent.width // 2)     # what markup's `width: parent.width // 2` is
assert side.width == 40
root.width = 100
assert side.width == 50

try:
    side.width = 10
except ReactiveError:
    pass                                             # bound: refused
else:
    raise AssertionError("assigning over a binding should raise")

unbind(side, Widget.width)                           # keep 50, follow nothing
side.width = 10
assert side.width == 10 and not is_bound(side, Widget.width)
```

`unbind()` ले एट्रिब्युटलाई स्ट्रिङले होइन, यसको घोषणाले (`Widget.width`, `Label.text`) जनाउँछ।

**यिल्डिङ** (yielding) बाइन्डिङ एउटा पूर्वनिर्धारित मान हो, जसलाई सादा मान दिँदा अस्वीकार गर्नुको सट्टा प्रतिस्थापन गरिन्छ। मार्कअपका अनुवादित क्याप्सनहरू यसरी नै बाइन्ड हुन्छन्, त्यसैले `text: "O~K~"` माथि `dialog.ok.text = "~S~ave"` काम गर्छ:

```python
from navkit.i18n import tr
from navkit.reactive import bind
from navml.widgets import Label

caption = Label()
caption.text = bind(lambda _o: tr("~N~ame"), yielding=True)   # follows the language
caption.text = "~T~itle"                                    # allowed: replaces it
```

विजेटको रूप `inline_style` वा `merge_style()` ले लेखिन्छ; यसको `style` कम्प्युटेड हो र यसमा मान दिन सकिँदैन।

## इफेक्टहरू `mounted()` मा राखिन्छन्

[`effect`](../../reference/navkit/reactive.md#effect) ले फङ्सनलाई अहिले चलाउँछ र यसले पढेको कुरा बदलिँदा हरेकपटक फेरि चलाउँछ। विजेट हटाउँदा यसका इफेक्टहरू डिस्पोज हुन्छन्, त्यसैले हटाएर फेरि राख्न सकिने विजेटले (हरेक संवाद बाकस, हरेक विन्डो) तिनलाई [`mounted()`](../../reference/navkit/widget.md#widgetmounted) मा घोषणा गर्छ, जुन हरेकपटक जोडिँदा चल्छ। रियाक्टिभ ग्राफबाहिरको कुनै पनि कुरा (टाइमर, प्रोसेस) [`unmounting()`](../../reference/navkit/widget.md#widgetunmounting) मा छोड्नुहोस्।

<!-- test -->
```python
from navkit.application import Application
from navkit.reactive import effect, reactive
from navkit.widget import Widget
from navigator.testing import FakeTerminal, settle


class Watcher(Widget):
    ticks: int = reactive(0)

    def mounted(self) -> None:
        super().mounted()
        self.seen = []
        effect(self, lambda w: w.seen.append(w.ticks))


root = Widget()
app = Application(root, terminal=FakeTerminal(40, 5))
watcher = Watcher(parent=root)        # mounted: the effect runs once
watcher.ticks = 1
settle()                              # what the loop does between events
assert watcher.seen == [0, 1]

root.remove(watcher)                  # its effects are disposed
watcher.ticks = 2
settle()
assert watcher.seen == [0, 1] and not watcher.is_mounted
```

चलिरहेको लुपबाहिर, परिवर्तन र इफेक्टले गरेको कुरा पढ्नुको बीचमा `navigator.testing` बाट `settle()` कल गर्नुहोस्।

## विजेटहरू भेट्टाउने

कुनै क्वेरी भाषा छैन; ट्री सादा एट्रिब्युटहरू हुन्।

```python
def find_all(widget, kind):
    """Every widget of class *kind* under *widget*."""
    for child in widget.children:
        if isinstance(child, kind):
            yield child
        yield from find_all(child, kind)
```

| पुग्नुपर्ने | प्रयोग गर्नुहोस् |
|---|---|
| मार्कअपको चाइल्ड | एट्रिब्युटका रूपमा यसको `id`: `dialog.ok`, `field.entry` |
| ट्री | `widget.children`, `widget.parent` |
| एप्लिकेसन | `widget.application` (नजोडिएसम्म None) |
| किबोर्ड भएको | `app.focused` |
| माथिको संवाद बाकस वा मेनु | `app.modal` |
| विन्डोहरू | `desktop.windows()`, `desktop.active_window` |
| संवाद बाकसका कन्ट्रोलहरू | `dialog.controls()` |

`Widget.name` स्टाइलसिटमा `#name` सेलेक्टरले मिलाउने कुरा हो; यो id होइन।

## फोकस

[`focus()`](../../reference/navkit/widget.md#widgetfocus) ले विजेटलाई किबोर्ड दिन्छ र दिन सकियो कि सकिएन भन्ने जवाफ दिन्छ: यसमा `can_focus` हुनुपर्छ, देखिने, अक्षम नभएको, जोडिएको, र माथि संवाद बाकस भए त्यसैभित्र हुनुपर्छ। `app.focus_next()` र `app.focus_next(reverse=True)` Tab र Shift+Tab हुन्।

**देखिने कुरा बदल्ने कलमै फोकस सार्नुहोस्**, कहिल्यै इफेक्टबाट होइन, जुन इभेन्टहरूको पूरा ब्याचपछि मात्र चल्छ:

```python
from navkit.widget import Widget


class Pages(Widget):
    def show_page(self, page: Widget, first: Widget) -> None:
        for child in self.children:
            child.visible = child is page
        first.focus()            # here, in this call
```

संवाद बाकस वा विन्डोले कुन कन्ट्रोलले पहिले किबोर्ड पाउँछ भन्ने `first_focus` ले भन्छ, मार्कअपमा वा किवर्डका रूपमा।

## हटाउने

`parent.remove(child)` ले चाइल्ड र त्यसमुनिका सबैलाई अनमाउन्ट गर्छ, तिनका `unmounting()` चलाउँछ, तिनका इफेक्टहरू डिस्पोज गर्छ र फोकस भित्र भए हटाउँछ। विजेटलाई पछि फेरि थप्न सकिन्छ।

```python
from navkit.widget import Widget

root = Widget(width=80, height=24)
note = Widget(parent=root)
root.remove(note)
assert note.parent is None
root.add(note)                    # back again; mounted() runs again
```

## विन्डो र संवाद बाकसहरू बन्द गर्ने

```python
async def finish(dialog, window) -> None:
    dialog.close("done")          # execute() answers "done"
    dialog.close()                # ... or None, a cancel
    window.request_close()        # as the close icon: asks first if must_ask()
    window.close()                # at once
```

संवाद बाकस वा विन्डोलाई कहिल्यै हातैले यसको प्यारेन्टबाट नहटाउनुहोस्: `close()` ले यसलाई await गरिरहेकालाई जवाफ पनि दिन्छ र अर्को विन्डो सक्रिय गर्छ।

## ह्यान्डलरहरूबाट संवाद बाकस सुरु गर्ने

संवाद बाकसलाई await गर्ने ह्यान्डलरले प्रोग्राम जाम गर्छ: संवाद बाकस पेन्ट गर्ने र यसका कुञ्जीहरू पुर्‍याउने लुप यसैले समातेको हुन्छ। काम `spawn` ले सुरु गर्नुहोस् र फर्कनुहोस्:

```python
from navkit.events import KeyEvent
from navkit.widget import Widget
from navml.widgets import Dialog


class Panel(Widget):
    async def on_key(self, event: KeyEvent) -> bool:
        if event.key == "f8":
            self.spawn(self.erase())    # started; the handler returns at once
            return True
        return False

    async def erase(self) -> None:
        answer = await Dialog(title="Erase", prompt="Erase it?", buttons="yes-no").execute(self.application)
        if answer is True:
            ...
```

`spawn` लाई चलिरहेको एप्लिकेसन चाहिन्छ; कुनै एप्लिकेसनमा नजोडिएको विजेटमा यसले एक्सेप्सन उठाउँछ।
