<!-- source: 80b88576cd08 -->
# विजेटहरू

[`Widget`](../../reference/navkit/widget.md#widget) रूखभित्रको एउटा आयत हो। यसले आफ्ना सेलहरू आफैं पेन्ट गर्छ, किबोर्ड लिन सक्छ, र आफूतिर लक्षित माउस इभेन्टहरू पाउँछ। स्क्रिनमा भएका सबै कुरा, प्यानलको पङ्क्तिको फ्रेमदेखि सम्पूर्ण डेस्कटपसम्म, विजेट नै हुन्।

## ज्यामिति

`x`, `y`, `width` र `height` रियाक्टिभ हुन् र **प्यारेन्टको सापेक्ष** हुन्छन्। रुट स्क्रिनको उद्गम बिन्दुमा बस्छ।

```python
from navkit.widget import Widget

box = Widget(x=2, y=1, width=30, height=8, name="box")
```

हरेक पटक आकार बदलिँदा एप्लिकेसनले रुटमा [`layout(width, height)`](../../reference/navkit/widget.md#widgetlayout) कल गर्छ। पूर्वनिर्धारित रूपमा विजेटले पूरै क्षेत्र लिन्छ र त्यो आफ्ना चाइल्डहरूलाई दिन्छ, बाइन्डिङ भएका किनाराहरू छाडेर। त्यसैले **Python बाट राखिएको विजेटले आफ्ना किनाराहरू बाइन्ड गर्छ**, मान राख्दैन; नत्र पहिलो लेआउटले त्यसलाई प्यारेन्टजत्तिकै ठूलो बनाउँछ:

```python
from navkit.reactive import bind

popup.pin_rect(10, 3, 40, 12)            # fixed rectangle
overlay.fill_parent()                    # follows the parent's size
status.height = bind(lambda w: 1)        # a size of its own ...
status.pin_edges(left=0, right=0, bottom=0)  # ... and insets from the parent's edges
```

[`pin_rect()`](../../reference/navkit/widget.md#widgetpin_rect), [`fill_parent()`](../../reference/navkit/widget.md#widgetfill_parent) र [`pin_edges()`](../../reference/navkit/widget.md#widgetpin_edges) [बाइन्डिङहरू](04-reactive.md) का छोटा रूप हुन्; अरू कुनै पनि आकार तपाईंको आफ्नै `bind()` हो:

```python
sidebar.width = bind(lambda w: w.parent.width // 3)
```

मार्कअपमा ज्यामिति प्रोपर्टी र `anchors:` का रूपमा लेखिन्छ, र ती सबै बाइन्ड गरिएका हुन्छन्।

## पेन्टिङ

[`render(surface)`](../../reference/navkit/widget.md#widgetrender) ले विजेटलाई पेन्ट गर्छ, तर यसका चाइल्डहरूलाई होइन। [`Surface`](../../reference/navkit/screen.md#surface) ले ठ्याक्कै विजेटलाई ढाक्छ, त्यसैले `0, 0` बाट पेन्ट गर्नुहोस्; बाहिरको कुनै पनि ठाउँमा पुग्न सकिँदैन।

```python
from navkit.screen import DOUBLE_BOX


class Frame(Widget):
    parts = ("title",)

    def render(self, surface):
        surface.draw_box(0, 0, self.width, self.height, self.style, charset=DOUBLE_BOX, fill=" ")
        caption = " Files "
        surface.draw_text((self.width - len(caption)) // 2, 0, caption, self.part_style("title"))
```

- [`fill(x, y, w, h, char, style)`](../../reference/navkit/screen.md#surfacefill) ले आयत भर्छ।
- [`draw_text(x, y, text, style, max_width)`](../../reference/navkit/screen.md#surfacedraw_text) ले एउटा स्ट्रिङ पेन्ट गर्छ र प्रयोग भएका सेलहरूको सङ्ख्या फर्काउँछ।
- [`draw_runs(x, y, runs, max_width)`](../../reference/navkit/screen.md#surfacedraw_runs) ले `(text, style)` जोडीका रूपमा दिइएका धेरै स्टाइलमा एउटा स्ट्रिङ पेन्ट गर्छ।
- [`draw_box(x, y, w, h, style, charset=, fill=)`](../../reference/navkit/screen.md#surfacedraw_box) ले फ्रेम कोर्छ।

**पाठ `draw_text`/`draw_runs` ले पेन्ट गर्नुहोस्, कहिल्यै एक-एक सेल गरेर होइन।** यिनले हिब्रू र अरबी, चौडा क्यारेक्टर र संयोजक चिह्नहरू मिलाउँछन्, र दायाँबाट बायाँ स्क्रिनमा उल्ट्याउँछन्। हाइलाइट गरिएको अक्षरसहितको क्याप्सन एउटै `draw_runs` कल हो:

```python
surface.draw_runs(1, 0, [("~", normal), ("C", hot), ("opy", normal)])
```

रङहरू स्टाइलसिटबाट आउँछन्: विजेटका लागि `self.style`, यसले पेन्ट गर्ने नाम दिइएको पार्टका लागि `self.part_style("row", selected=True)` ([स्टाइलसिटहरू](06-stylesheets.md) हेर्नुहोस्)। [`render_after()`](../../reference/navkit/widget.md#widgetrender_after) ले चाइल्डहरूमाथि पेन्ट गर्छ, माथि नै बस्नुपर्ने सजावटका लागि।

## रूख

[`add(child)`](../../reference/navkit/widget.md#widgetadd) ले चाइल्ड अन्त्यमा थप्छ र फर्काउँछ; अन्तिम चाइल्ड सबैभन्दा माथि हुन्छ। [`remove(child)`](../../reference/navkit/widget.md#widgetremove) ले त्यसलाई र त्यसमुनिका सबैलाई छुटाउँछ। `parent` र `children` नामले भनेजस्तै हुन्।

```python
window = desktop.add(Window())
desktop.raise_child(window)   # reorder; never remove and re-add to raise
desktop.remove(window)
```

चाइल्डलाई कन्स्ट्रक्टरमै प्यारेन्ट पनि दिन सकिन्छ: `Label(parent=dialog)`।

## जीवनचक्र: `mounted()` र `unmounting()`

एप्लिकेसनको रूखमा रहुन्जेल विजेट *माउन्ट गरिएको* हुन्छ ([`is_mounted`](../../reference/navkit/widget.md#widgetis_mounted))। यो रूखमा जोडिएपछि [`mounted()`](../../reference/navkit/widget.md#widgetmounted) कल हुन्छ (पहिले प्यारेन्टहरू); छाड्नुअघि [`unmounting()`](../../reference/navkit/widget.md#widgetunmounting) (पहिले चाइल्डहरू)। दुवै साधारण synchronous मेथड हुन्।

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

इफेक्टहरू पनि `mounted()` मै बनाइन्छन्; `remove()` ले तिनलाई हटाउँछ ([रियाक्टिभ मानहरू](04-reactive.md) हेर्नुहोस्)।

## फोकस

कुञ्जीहरू [`Application.focused`](../../reference/navkit/application.md#applicationfocused) मा जान्छन्। कुञ्जी चाहने विजेटले `can_focus = True` राख्छ र [`focus()`](../../reference/navkit/widget.md#widgetfocus) ले किबोर्ड लिन्छ। [`focus_next()`](../../reference/navkit/app/focus.md#focusfocus_next) ट्याब क्रममा अघि सर्छ (रूखको क्रममा देखिने, फोकस लिन सक्ने विजेटहरू)।

कुञ्जी पहिले फोकस भएको विजेटमा जान्छ, त्यसपछि यसका हरेक पुर्खामा, कुनै ह्यान्डलरले `True` नफर्काएसम्म। कुनै पनि विजेटमा फोकस नभए यो रुटमा मात्र पुग्छ।

```python
field = dialog.add(InputLine())
field.can_focus = True        # InputLine already does this
field.focus()                 # False if it cannot take focus now
assert field.focused          # computed; also the :focused state in a stylesheet
```

`can_focus` लाई `__init__` मा वा मार्कअपमा राख्नुहोस्, कहिल्यै साधारण क्लास एट्रिब्युटका रूपमा होइन: त्यसले रियाक्टिभलाई छोप्छ।

## कुञ्जी र माउस

`on_key` ले [`KeyEvent`](../../reference/navkit/events.md#keyevent) पाउँछ: `name` पूरा कुञ्जी हो (`"ctrl+shift+f6"`), `matches()` ले स्पेकहरूसँग तुलना गर्छ, `char` टाइप गरिएको पाठ हो, `is_printable` ले त्यसलाई घुसाउने कि नघुसाउने भन्छ।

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

`on_mouse_click` ले [`MouseClickEvent`](../../reference/navkit/events.md#mouseclickevent) **विजेटकै आफ्नै निर्देशाङ्कमा** पाउँछ। यो हरेक माउस रिपोर्ट हो, चाल र ह्विल पनि, त्यसैले `action` र `button` जाँच्नुहोस्। डबल क्लिक यसको थिचाइपछि `DoubleClickEvent` (`on_double_click`) का रूपमा आउँछ; पेस्ट `PasteEvent` (`on_paste`) का रूपमा, जुन कुञ्जीजस्तै फोकस पाथलाई दिइन्छ।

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

लामो `on_key` भन्दा आदेशहरूमा बाइन्ड गरिएका कुञ्जीहरू राम्रो उपाय हुन्; [इभेन्ट, आदेश र कुञ्जीहरू](05-events-commands-keys.md) हेर्नुहोस्।

## मोडल विजेट र ओभरले

[`Application.overlay(widget)`](../../reference/navkit/app/focus.md#focusoverlay) ले विजेटलाई रुटको अन्तिम चाइल्डका रूपमा, सबैभन्दा माथि थप्छ। `modal = True` भएको विजेटले माउन्ट रहुन्जेल सबै इनपुट लिन्छ: फोकस यसैभित्र रहन्छ, बाहिरका क्लिकहरू कतै पुग्दैनन्, र एप्लिकेसनको आफ्नै कुञ्जी तालिका पन्छिन्छ। यसलाई हटाउँदा फोकस फिर्ता हुन्छ।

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

संवाद बाकस, विन्डो र मेनुहरू यसैमाथि बनेका छन्; navml को `Dialog.execute()` ले आफूलाई ओभरले गर्छ र बन्द हुँदा उत्तर दिन्छ ([संवाद बाकस र कन्ट्रोलहरू](09-dialogs-and-controls.md))। यहाँको पपअपको जस्तै कारणले संवाद बाकसको ज्यामिति बाइन्ड गरिएको हुनैपर्छ।

## कर्सर

फोकस पाथमा रहेको कुनै विजेटले मागेको ठाउँमा मात्र टर्मिनलको कर्सर देखाइन्छ। [`cursor_position()`](../../reference/navkit/widget.md#widgetcursor_position) ले विजेटकै निर्देशाङ्कमा `(x, y)`, वा `None` फर्काउँछ। यसको आकार [`caret`](../../reference/navkit/widget.md#widgetcaret) स्टाइल प्रोपर्टी हो।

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
