<!-- source: 80b88576cd08 -->
# विजेट

[`Widget`](../../reference/navkit/widget.md#widget) एक ट्री में एक आयत है। यह अपने सेल ख़ुद पेंट करता है, कीबोर्ड ले सकता है, और अपनी ओर भेजे गए माउस इवेंट पाता है। स्क्रीन पर सब कुछ, पैनल की पंक्ति के फ़्रेम से लेकर पूरे डेस्कटॉप तक, एक विजेट है।

## ज्यामिति

`x`, `y`, `width` और `height` रिएक्टिव हैं और **पैरेंट के सापेक्ष** हैं। रूट स्क्रीन के मूल बिंदु पर होता है।

```python
from navkit.widget import Widget

box = Widget(x=2, y=1, width=30, height=8, name="box")
```

हर बार आकार बदलने पर ऐप्लिकेशन रूट पर [`layout(width, height)`](../../reference/navkit/widget.md#widgetlayout) बुलाता है। डिफ़ॉल्ट रूप से विजेट पूरा क्षेत्र लेता है और उसे अपने चाइल्ड विजेटों को सौंपता है, उन किनारों को छोड़कर जिन पर बाइंडिंग है। इसलिए **Python से रखा गया विजेट अपने किनारों को मान देने के बजाय बाइंड करता है**, नहीं तो पहला लेआउट उसे उसके पैरेंट जितना बड़ा कर देता है:

```python
from navkit.reactive import bind

popup.pin_rect(10, 3, 40, 12)            # fixed rectangle
overlay.fill_parent()                    # follows the parent's size
status.height = bind(lambda w: 1)        # a size of its own ...
status.pin_edges(left=0, right=0, bottom=0)  # ... and insets from the parent's edges
```

[`pin_rect()`](../../reference/navkit/widget.md#widgetpin_rect), [`fill_parent()`](../../reference/navkit/widget.md#widgetfill_parent) और [`pin_edges()`](../../reference/navkit/widget.md#widgetpin_edges) [बाइंडिंग](04-reactive.md) के संक्षिप्त रूप हैं; कोई भी दूसरा आकार आपका अपना `bind()` है:

```python
sidebar.width = bind(lambda w: w.parent.width // 3)
```

मार्कअप में ज्यामिति प्रॉपर्टी और `anchors:` के रूप में लिखी जाती है, और वह पूरी बाइंड होती है।

## पेंट करना

[`render(surface)`](../../reference/navkit/widget.md#widgetrender) विजेट को पेंट करता है, उसके चाइल्ड विजेटों को नहीं। [`Surface`](../../reference/navkit/screen.md#surface) ठीक विजेट जितना क्षेत्र ढकता है, इसलिए `0, 0` से पेंट करें; बाहर की किसी चीज़ तक पहुँचा नहीं जा सकता।

```python
from navkit.screen import DOUBLE_BOX


class Frame(Widget):
    parts = ("title",)

    def render(self, surface):
        surface.draw_box(0, 0, self.width, self.height, self.style, charset=DOUBLE_BOX, fill=" ")
        caption = " Files "
        surface.draw_text((self.width - len(caption)) // 2, 0, caption, self.part_style("title"))
```

- [`fill(x, y, w, h, char, style)`](../../reference/navkit/screen.md#surfacefill) एक आयत भरता है।
- [`draw_text(x, y, text, style, max_width)`](../../reference/navkit/screen.md#surfacedraw_text) एक स्ट्रिंग पेंट करता है और इस्तेमाल हुए सेल लौटाता है।
- [`draw_runs(x, y, runs, max_width)`](../../reference/navkit/screen.md#surfacedraw_runs) एक स्ट्रिंग को कई स्टाइल में पेंट करता है, जो `(text, style)` जोड़ों के रूप में दिए जाते हैं।
- [`draw_box(x, y, w, h, style, charset=, fill=)`](../../reference/navkit/screen.md#surfacedraw_box) एक फ़्रेम बनाता है।

**पाठ `draw_text`/`draw_runs` से पेंट करें, कभी एक-एक सेल करके नहीं।** ये हिब्रू और अरबी, चौड़े अक्षरों और संयोजी चिह्नों का लेआउट करते हैं, और दाएँ से बाएँ स्क्रीन पर उलट देते हैं। हाइलाइट किए गए अक्षर वाला कैप्शन एक ही `draw_runs` कॉल है:

```python
surface.draw_runs(1, 0, [("~", normal), ("C", hot), ("opy", normal)])
```

रंग स्टाइलशीट से आते हैं: विजेट के लिए `self.style`, और उसके द्वारा पेंट किए जाने वाले किसी नामित पार्ट के लिए `self.part_style("row", selected=True)` (देखें [स्टाइलशीट](06-stylesheets.md))। [`render_after()`](../../reference/navkit/widget.md#widgetrender_after) चाइल्ड विजेटों के ऊपर पेंट करता है, उस सजावट के लिए जिसे सबसे ऊपर रहना है।

## ट्री

[`add(child)`](../../reference/navkit/widget.md#widgetadd) चाइल्ड को जोड़ता है और उसे लौटाता है; आख़िरी चाइल्ड सबसे ऊपर होता है। [`remove(child)`](../../reference/navkit/widget.md#widgetremove) उसे और उसके नीचे की हर चीज़ को अलग कर देता है। `parent` और `children` वही हैं जो उनके नाम कहते हैं।

```python
window = desktop.add(Window())
desktop.raise_child(window)   # reorder; never remove and re-add to raise
desktop.remove(window)
```

चाइल्ड को उसका पैरेंट कंस्ट्रक्टर में भी दिया जा सकता है: `Label(parent=dialog)`।

## जीवनचक्र: `mounted()` और `unmounting()`

विजेट तब तक *माउंट* रहता है जब तक वह किसी ऐप्लिकेशन के ट्री में है ([`is_mounted`](../../reference/navkit/widget.md#widgetis_mounted))। [`mounted()`](../../reference/navkit/widget.md#widgetmounted) उसके जुड़ते ही बुलाया जाता है (पहले पैरेंट); [`unmounting()`](../../reference/navkit/widget.md#widgetunmounting) उसके हटने से ठीक पहले (पहले चाइल्ड)। दोनों साधारण सिंक्रोनस मेथड हैं।

```python
class Clock(Widget):
    def mounted(self):
        # The application, the stylesheet and the size are all there now.
        self._timer = self.application.call_every(1, self._tick)

    def unmounting(self):
        # Release what the reactive layer does not own: timers, processes, files.
        self._timer.cancel()

    async def _tick(self):
        self.invalidate()
```

इफ़ेक्ट भी `mounted()` में बनाए जाते हैं; `remove()` उन्हें नष्ट कर देता है (देखें [रिएक्टिव मान](04-reactive.md))।

## फ़ोकस

कुंजियाँ [`Application.focused`](../../reference/navkit/application.md#applicationfocused) को जाती हैं। जो विजेट उन्हें चाहता है, वह `can_focus = True` सेट करता है और [`focus()`](../../reference/navkit/widget.md#widgetfocus) से कीबोर्ड लेता है। [`focus_next()`](../../reference/navkit/app/focus.md#focusfocus_next) टैब क्रम में आगे बढ़ता है (दिखने वाले, फ़ोकस ले सकने वाले विजेट, ट्री के क्रम में)।

कुंजी पहले फ़ोकस वाले विजेट को जाती है, फिर उसके हर पूर्वज को, जब तक कोई हैंडलर `True` नहीं लौटाता। जब कुछ भी फ़ोकस में न हो, तो वह केवल रूट तक पहुँचती है।

```python
field = dialog.add(InputLine())
field.can_focus = True        # InputLine already does this
field.focus()                 # False if it cannot take focus now
assert field.focused          # computed; also the :focused state in a stylesheet
```

`can_focus` को `__init__` में या मार्कअप से सेट करें, कभी साधारण क्लास ऐट्रिब्यूट के रूप में नहीं: वह रिएक्टिव ऐट्रिब्यूट को छिपा देगा।

## कुंजियाँ और माउस

`on_key` को एक [`KeyEvent`](../../reference/navkit/events.md#keyevent) मिलता है: `name` पूरी कुंजी है (`"ctrl+shift+f6"`), `matches()` स्पेक से तुलना करता है, `char` टाइप किया गया पाठ है, `is_printable` बताता है कि उसे डालना है या नहीं।

```python
async def on_key(self, event):
    if event.matches("ctrl+y"):
        self.delete_line()
    elif event.is_printable:
        self.insert(event.char)
    else:
        return False  # not ours: let the ancestors have it
    return True
```

`on_mouse_click` को **विजेट के अपने निर्देशांकों** में एक [`MouseClickEvent`](../../reference/navkit/events.md#mouseclickevent) मिलता है। यह हर माउस रिपोर्ट है, हलचल और व्हील समेत, इसलिए `action` और `button` जाँचें। डबल क्लिक उसके प्रेस के बाद `DoubleClickEvent` (`on_double_click`) के रूप में आता है; पेस्ट `PasteEvent` (`on_paste`) के रूप में, जो कुंजी की तरह फ़ोकस पाथ को दिया जाता है।

```python
async def on_mouse_click(self, event):
    if event.button == "left" and event.action == "press":
        self.cursor = event.y
        return True
    if event.is_wheel:
        self.scroll(-3 if event.button == "wheel_up" else 3)
        return True
    return False
```

लंबे `on_key` से बेहतर साधन कमांड से बाइंड की गई कुंजियाँ हैं; देखें [इवेंट, कमांड और कुंजियाँ](05-events-commands-keys.md)।

## मोडल विजेट और ओवरले

[`Application.overlay(widget)`](../../reference/navkit/app/focus.md#focusoverlay) किसी विजेट को रूट के आख़िरी चाइल्ड के रूप में, हर चीज़ के ऊपर जोड़ता है। `modal = True` वाला विजेट माउंट रहते हुए सारा इनपुट लेता है: फ़ोकस उसके भीतर रहता है, बाहर के क्लिक किसी तक नहीं पहुँचते, और ऐप्लिकेशन की अपनी कुंजी तालिका एक ओर हट जाती है। उसे हटाने पर फ़ोकस वापस मिल जाता है।

<!-- test -->
```python
from navkit.application import Application
from navkit.events import KeyEvent
from navkit.widget import Widget
from navigator.testing import FakeTerminal, run_app


class Popup(Widget):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.modal = True
        self.can_focus = True

    def render(self, surface):
        surface.draw_box(0, 0, self.width, self.height, self.style, fill=" ")
        surface.draw_text(2, 1, "Esc closes", self.style)

    async def on_key(self, event):
        if event.matches("escape"):
            self.parent.remove(self)
        return True  # a modal keeps every key


class Screen(Widget):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.can_focus = True
        self.seen = []

    async def on_key(self, event):
        self.seen.append(event.name)
        if event.matches("f2"):
            popup = Popup()
            popup.pin_rect(5, 2, 20, 3)  # bound, or it would fill the screen
            self.application.overlay(popup)
        return True


screen = Screen()
app = Application(screen, terminal=FakeTerminal(40, 10))
screen.focus()
modals = []
run_app(app, [
    KeyEvent("f2"),
    lambda app: modals.append(app.modal),
    KeyEvent("a", "a"),          # goes to the popup, not to the screen
    KeyEvent("escape"),
    KeyEvent("b", "b"),          # back to the screen
])
assert isinstance(modals[0], Popup)
assert screen.seen == ["f2", "b"]
assert app.focused is screen and app.modal is None
```

संवाद बॉक्स, विंडो और मेनू इसी पर बने हैं; navml का `Dialog.execute()` ख़ुद को ओवरले करता है और बंद होने पर उत्तर देता है ([संवाद बॉक्स और कंट्रोल](09-dialogs-and-controls.md))। संवाद बॉक्स की ज्यामिति उसी कारण से बाइंड होनी चाहिए जिस कारण से यहाँ पॉपअप की।

## कर्सर

टर्मिनल का कर्सर केवल वहीं दिखाया जाता है जहाँ फ़ोकस पाथ पर कोई विजेट उसे माँगता है। [`cursor_position()`](../../reference/navkit/widget.md#widgetcursor_position) विजेट के अपने निर्देशांकों में `(x, y)` लौटाता है, या `None`। उसका आकार [`caret`](../../reference/navkit/widget.md#widgetcaret) स्टाइल प्रॉपर्टी है।

<!-- test -->
```python
from navkit.application import Application
from navkit.events import KeyEvent
from navkit.reactive import reactive
from navkit.widget import Widget
from navigator.testing import FakeTerminal, run_app


class Line(Widget):
    text: str = reactive("")

    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.can_focus = True

    def render(self, surface):
        surface.fill(0, 0, self.width, 1, " ", self.style)
        surface.draw_text(0, 0, self.text, self.style)

    def cursor_position(self):
        return (len(self.text), 0)

    async def on_key(self, event):
        if event.is_printable:
            self.text += event.char
            return True
        if event.matches("backspace"):
            self.text = self.text[:-1]
            return True
        return False


line = Line()
app = Application(line, terminal=FakeTerminal(20, 1))
line.focus()
run_app(app, [KeyEvent("h", "h"), KeyEvent("i", "i"), KeyEvent("x", "x"), KeyEvent("backspace")])
assert line.text == "hi"
assert line.cursor_position() == (2, 0)
```
