<!-- source: 5d5c54aadec6 -->
# Python से विजेट

मार्कअप जो कुछ करता है, वह सब Python में किया जा सकता है: मार्कअप केवल Python जनरेट करता है। यह पृष्ठ कोड में विजेट बनाता है, बदलता है, बाइंड करता है, ढूँढता है, उन पर फ़ोकस करता है और उन्हें हटाता है, और उन नियमों को समेटता है जिनसे ग़लती होती है।

## बनाना

हर [`Widget`](../../reference/navkit/widget.md#widget) अपनी ज्यामिति और `parent` कीवर्ड के रूप में लेता है। कंपोनेंट साथ में अपनी घोषित की गई हर प्रॉपर्टी भी लेता है:

```python
from navkit.widget import Widget
from navml.widgets import Button, Dialog, Field, Label

root = Widget(width=80, height=24)
panel = Widget(parent=root, x=0, y=1, width=40, height=20)   # added to root
dialog = Dialog(title="Connect", buttons="ok-cancel", modal_width=50, modal_height=9)
host = Field(parent=dialog, x=2, y=2, width=46, label_text="~H~ost", label_width=8)
ok = Button("~G~o", parent=dialog, x=2, y=5, width=11, height=2, default=True)
```

कंपोनेंट का मार्कअप जो भी चाइल्ड बनाता है, वह कंस्ट्रक्टर के बाद पहले से मौजूद होता है: `dialog.ok`, `dialog.cancel`, `host.entry`।

## जोड़ना और जगह देना

`parent.add(child)` (या कंस्ट्रक्टर में `parent=`) विजेट को जोड़ता है। अगर उसे किसी ऐसे विजेट में जोड़ा जाए जो पहले से स्क्रीन पर है, तो उसका लेआउट तुरंत होता है और वह तुरंत माउंट हो जाता है।

सादा `Widget` पैरेंट अपने चाइल्ड विजेटों को अपने आकार में फैला देता है, जब तक कोई किनारा **बाउंड** न हो। किसी चाइल्ड को ख़ुद जगह देने के लिए, उसे बाइंड करें:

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

मार्कअप कंपोनेंट (`Dialog`, `Window`) के चाइल्ड वही रखते हैं जो उन्हें दिया जाता है: कंपोनेंट अपने चाइल्ड विजेटों का लेआउट कभी नहीं करता।

## आपका अपना विजेट, बिना स्क्रीन के चलाया गया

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

- हर `on_*` हैंडलर `async def` है; सिंक्रोनस हैंडलर क्लास बनाते समय ही अस्वीकार कर दिया जाता है।
- हैंडलर True लौटाता है जब उसने इवेंट को ग्रहण कर लिया हो।
- कहीं भी लिखा गया रिएक्टिव ऐट्रिब्यूट वह सब फिर से पेंट करता है जिसने उसे पढ़ा था।

## प्रॉपर्टी बदलना

रिएक्टिव ऐट्रिब्यूट असाइन करें और जो कुछ उसे पढ़ता है वह साथ चलता है। दो चीज़ें अस्वीकार हो जाती हैं या छूट जाती हैं:

- **लाइव बाइंडिंग के ऊपर असाइन करने पर एक्सेप्शन उठता है।** पहले उसे `unbind()` करें।
- **कलेक्शन को बदलना नहीं, नए से बदल देना ज़रूरी है**, तभी वह बदला हुआ गिना जाता है: `w.items = [*w.items, "new"]`, कभी `w.items.append("new")` नहीं।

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

`unbind()` ऐट्रिब्यूट को उसकी घोषणा (`Widget.width`, `Label.text`) से पहचानता है, स्ट्रिंग से नहीं।

**यील्डिंग** (yielding) बाइंडिंग एक डिफ़ॉल्ट है, जिसे सादा असाइनमेंट अस्वीकार होने के बजाय बदल देता है। मार्कअप के अनुवादित कैप्शन इसी तरह बाउंड होते हैं, इसीलिए `text: "O~K~"` के ऊपर `dialog.ok.text = "~S~ave"` काम करता है:

```python
from navkit.i18n import tr
from navkit.reactive import bind
from navml.widgets import Label

caption = Label()
caption.text = bind(lambda _o: tr("~N~ame"), yielding=True)   # follows the language
caption.text = "~T~itle"                                    # allowed: replaces it
```

विजेट का रूप `inline_style` या `merge_style()` से तय किया जाता है; उसका `style` कंप्यूटेड है और असाइन नहीं किया जा सकता।

## इफ़ेक्ट `mounted()` में होते हैं

[`effect`](../../reference/navkit/reactive.md#effect) एक फ़ंक्शन अभी चलाता है और फिर हर बार जब उसका पढ़ा हुआ कुछ बदलता है। विजेट हटाने से उसके इफ़ेक्ट नष्ट हो जाते हैं, इसलिए जिस विजेट को हटाकर फिर से लगाया जा सकता है (हर संवाद बॉक्स, हर विंडो) वह उन्हें [`mounted()`](../../reference/navkit/widget.md#widgetmounted) में घोषित करता है, जो हर बार जोड़े जाने पर चलता है। रिएक्टिव ग्राफ़ के बाहर की चीज़ें (टाइमर, प्रोसेस) [`unmounting()`](../../reference/navkit/widget.md#widgetunmounting) में छोड़ें।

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

चलते लूप के बाहर, किसी बदलाव और इफ़ेक्ट के किए को पढ़ने के बीच `navigator.testing` से `settle()` कॉल करें।

## विजेट ढूँढना

कोई क्वेरी भाषा नहीं है; ट्री सादे ऐट्रिब्यूट हैं।

```python
def find_all(widget, kind):
    """Every widget of class *kind* under *widget*."""
    for child in widget.children:
        if isinstance(child, kind):
            yield child
        yield from find_all(child, kind)
```

| किस तक पहुँचना है | क्या इस्तेमाल करें |
|---|---|
| मार्कअप का चाइल्ड | उसकी `id` ऐट्रिब्यूट के रूप में: `dialog.ok`, `field.entry` |
| ट्री | `widget.children`, `widget.parent` |
| ऐप्लिकेशन | `widget.application` (जोड़े जाने तक None) |
| जिसके पास कीबोर्ड है | `app.focused` |
| सबसे ऊपर का संवाद बॉक्स या मेनू | `app.modal` |
| विंडो | `desktop.windows()`, `desktop.active_window` |
| संवाद बॉक्स के कंट्रोल | `dialog.controls()` |

`Widget.name` वह है जिससे स्टाइलशीट का `#name` सेलेक्टर मेल खाता है; यह id नहीं है।

## फ़ोकस

[`focus()`](../../reference/navkit/widget.md#widgetfocus) विजेट को कीबोर्ड देता है और बताता है कि यह हो सका या नहीं: विजेट में `can_focus` होना चाहिए, वह दिखाई दे रहा हो, अक्षम न हो, जुड़ा हुआ हो, और अगर सबसे ऊपर कोई संवाद बॉक्स है तो उसके अंदर हो। `app.focus_next()` और `app.focus_next(reverse=True)` Tab और Shift+Tab हैं।

**फ़ोकस उसी कॉल में बदलें जो दिखाई देने वाली चीज़ बदलती है**, इफ़ेक्ट से कभी नहीं, जो इवेंटों के पूरे बैच के बाद ही चलता है:

```python
from navkit.widget import Widget


class Pages(Widget):
    def show_page(self, page: Widget, first: Widget) -> None:
        for child in self.children:
            child.visible = child is page
        first.focus()            # here, in this call
```

संवाद बॉक्स या विंडो बताती है कि कीबोर्ड सबसे पहले किस कंट्रोल को मिले, `first_focus` से, मार्कअप में या कीवर्ड के रूप में।

## हटाना

`parent.remove(child)` चाइल्ड और उसके नीचे की हर चीज़ को अनमाउंट करता है, उनका `unmounting()` चलाता है, उनके इफ़ेक्ट नष्ट करता है और अगर फ़ोकस अंदर था तो उसे हटा देता है। विजेट को बाद में फिर से जोड़ा जा सकता है।

```python
from navkit.widget import Widget

root = Widget(width=80, height=24)
note = Widget(parent=root)
root.remove(note)
assert note.parent is None
root.add(note)                    # back again; mounted() runs again
```

## विंडो और संवाद बॉक्स बंद करना

```python
async def finish(dialog, window) -> None:
    dialog.close("done")          # execute() answers "done"
    dialog.close()                # ... or None, a cancel
    window.request_close()        # as the close icon: asks first if must_ask()
    window.close()                # at once
```

संवाद बॉक्स या विंडो को उसके पैरेंट से कभी हाथ से न हटाएँ: `close()` साथ में उसे उत्तर भी देता है जो उसका await कर रहा है, और अगली विंडो को सक्रिय करता है।

## हैंडलरों से संवाद बॉक्स शुरू करना

जो हैंडलर संवाद बॉक्स का await करता है, वह प्रोग्राम को जमा देता है: वह उस लूप को रोके रखता है जो संवाद बॉक्स को पेंट करता और उसकी कुंजियाँ पहुँचाता। काम `spawn` से शुरू करें और लौट जाएँ:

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

`spawn` को चलती हुई ऐप्लिकेशन चाहिए; जो विजेट किसी ऐप्लिकेशन से जुड़ा नहीं है, उस पर यह एक्सेप्शन उठाता है।
