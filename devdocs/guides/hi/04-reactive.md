<!-- source: 6222934c4d1d -->
# रिएक्टिव मान

रिएक्टिव ऐट्रिब्यूट साधारण ऐट्रिब्यूट जैसा दिखता है, पर याद रखता है कि उसे किसने पढ़ा। उसे बदलें, तो उससे निकली हर चीज़ पुरानी हो जाती है; जिन विजेटों ने उसे पेंट किया था, वे फिर से पेंट होते हैं। यह सब [`navkit.reactive`](../../reference/navkit/reactive.md) में है।

| घोषणा | यह क्या है |
|---|---|
| [`reactive(default)`](../../reference/navkit/reactive.md#reactive) | एक स्रोत: वह मान जो आप देते हैं |
| [`computed`](../../reference/navkit/reactive.md#computed) | दूसरों से निकला मान, जो उनके बदलने के बाद पढ़े जाने पर फिर से गणना किया जाता है |
| [`bind(expression)`](../../reference/navkit/reactive.md#bind) | *किसी एक इंस्टेंस* का रिएक्टिव ऐट्रिब्यूट जो एक एक्सप्रेशन का अनुसरण करता है |
| [`effect(obj, function)`](../../reference/navkit/reactive.md#effect) | एक साइड इफ़ेक्ट जो अपने इनपुट बदलने के बाद फिर से चलता है |

## `reactive` और `computed`

<!-- test -->
```python
from navkit.reactive import computed, reactive


class Selection:
    names: tuple[str, ...] = reactive(())
    cursor: int = reactive(0)

    @computed
    def current(self) -> str | None:
        return self.names[self.cursor] if self.names else None


selection = Selection()
selection.names = ("a.txt", "b.txt")
selection.cursor = 1
assert selection.current == "b.txt"  # recomputed on read, once
```

`__dict__` वाला कोई भी ऑब्जेक्ट इन्हें रख सकता है; [`Widget`](../../reference/navkit/widget.md#widget) पर किसी भी रिएक्टिव ऐट्रिब्यूट का बदलाव रीपेंट माँगता है। म्यूटेबल डिफ़ॉल्ट `factory=` से दें: `entries: list = reactive(factory=list)`।

**हर लेखन की जाँच एनोटेशन से की जाती है।** `count: int = reactive(0)` एक `str` को [`ReactiveTypeError`](../../reference/navkit/reactive.md#reactivetypeerror) (एक `TypeError`) के साथ अस्वीकार करता है। जाँच छोड़ने के लिए `Any` एनोटेट करें, या एनोटेशन बिल्कुल न दें।

## कलेक्शन बदले जाने चाहिए

बदलाव तब पकड़ा जाता है जब ऐट्रिब्यूट को कोई *अलग* मान दिया जाता है। किसी लिस्ट को उसी जगह बदलकर वापस मान देने से कुछ नहीं बदलता।

```python
panel.entries.append(entry)               # nobody is told
panel.entries = panel.entries             # still nobody: the same object

panel.entries = [*panel.entries, entry]   # a new list: noticed
widget.classes = widget.classes | {"hot"} # frozensets the same way (or add_class())
```

## कंप्यूटेड मान लिख नहीं सकता

कंप्यूटेड मान शुद्ध होता है: उसे किसी भी पल फिर से चलाया जा सकता है, पेंट के बीच में भी। उसके भीतर से किसी रिएक्टिव ऐट्रिब्यूट को मान देने पर [`ReactiveError`](../../reference/navkit/reactive.md#reactiveerror) उठता है। इसके लिए इफ़ेक्ट इस्तेमाल करें।

```python
class Panel(Widget):
    @computed
    def total(self):
        self.status = "counting"  # ReactiveError: Panel.total is computed and may not assign Panel.status
        return sum(entry.size for entry in self.entries)
```

## बाइंडिंग

`obj.attr = bind(lambda obj: ...)` किसी एक इंस्टेंस के ऐट्रिब्यूट को एक एक्सप्रेशन का अनुसरण करवाता है। एक्सप्रेशन को वह ऑब्जेक्ट मिलता है जिसका यह ऐट्रिब्यूट है; यह आलसी ढंग से (lazily) चलता है और तभी फिर से चलता है जब उसके द्वारा पढ़ी गई कोई चीज़ बदली हो। मार्कअप के प्रॉपर्टी एक्सप्रेशन इसी में कंपाइल होते हैं।

<!-- test -->
```python
from navkit.reactive import ReactiveError, bind, is_bound, reactive, unbind
from navkit.widget import Widget

parent = Widget(width=80, height=25)
child = parent.add(Widget())
child.width = bind(lambda w: w.parent.width // 2)
assert child.width == 40
parent.width = 100
assert child.width == 50

try:
    child.width = 10  # assigning over a live binding raises
except ReactiveError:
    pass

unbind(child, Widget.width)  # keeps the last value; now assignable again
child.width = 10
assert not is_bound(child, Widget.width)
```

- **सक्रिय बाइंडिंग के ऊपर मान देने पर एक्सेप्शन उठता है।** पहले `unbind()` करें, या उसे बदलने के लिए दूसरा `bind()` दें।
- [`unbind()`](../../reference/navkit/reactive.md#unbind), [`is_bound()`](../../reference/navkit/reactive.md#is_bound) और [`peek()`](../../reference/navkit/reactive.md#peek) ऐट्रिब्यूट को उसके क्लास ऐट्रिब्यूट (`Widget.width`) से पहचानते हैं, स्ट्रिंग से नहीं।
- जो ऐट्रिब्यूट रिएक्टिव नहीं है, उस पर `bind()` बस सहेज लिया जाता है: कुछ भी अनुसरण नहीं करता। उसका repr, `<unassigned binding ...>`, यह बता देता है।
- विजेट की जिस प्रॉपर्टी पर विजेट ख़ुद नेविगेट करता है, जैसे पैनल का `path`, उसे बाइंड नहीं किया जा सकता: उपयोगकर्ता के आगे बढ़ने के साथ उसे मान दिया जाता है। इसके बजाय उसे एक शुरुआती मान दें।

## इफ़ेक्ट

इफ़ेक्ट एक बार तुरंत चलता है (इसी से वह जानता है कि वह क्या पढ़ता है), फिर उन मानों में से किसी के बदलने के बाद दोबारा। यह **इवेंट के बैच के बाद, पेंट से पहले** चलता है, कभी किसी हैंडलर के बीच में नहीं। यह मान दे सकता है, थ्रेड के ज़रिए डिस्क पढ़ सकता है, या कुछ और कर सकता है।

<!-- test -->
```python
from navkit.application import Application
from navkit.events import KeyEvent
from navkit.reactive import effect, reactive
from navkit.widget import Widget
from navigator.testing import FakeTerminal, run_app


class Viewer(Widget):
    path: str = reactive("")
    title: str = reactive("")

    def mounted(self):
        # In mounted(), not __init__: remove() disposes a widget's effects.
        effect(self, Viewer._retitle)

    def _retitle(self):
        self.title = f"View: {self.path or 'nothing'}"

    async def on_key(self, event):
        self.path = "/etc/hosts"
        return True


viewer = Viewer()
run_app(Application(viewer, terminal=FakeTerminal()), [KeyEvent("enter")])
assert viewer.title == "View: /etc/hosts"
```

**इफ़ेक्ट `mounted()` में होने चाहिए**, हर उस विजेट के लिए जिसे हटाया और वापस रखा जा सकता है: [`remove()`](../../reference/navkit/widget.md#widgetremove) पूरे सबट्री के इफ़ेक्ट नष्ट कर देता है, और वापस रखा गया विजेट फिर से माउंट होता है। `effect()` एक हैंडल लौटाता है जिसका `dispose()` उसे पहले ही रोक देता है।

किसी इफ़ेक्ट के भीतर किसी मान पर निर्भर हुए बिना उसे पढ़ने के लिए [`peek(obj, Class.attr)`](../../reference/navkit/reactive.md#peek) इस्तेमाल करें, आम तौर पर उसी ऐट्रिब्यूट के लिए जिसे इफ़ेक्ट मान देने वाला है।

## ऐप्लिकेशन के बिना टेस्टिंग

जब कोई लूप नहीं चल रहा, तो कतार में लगे इफ़ेक्ट कोई नहीं चलाता। जो टेस्ट किसी मॉडल को सीधे बदलता है, वह assert करने से पहले [`settle()`](../../reference/navigator/testing.md#settle) बुलाता है।

<!-- test -->
```python
from navkit.reactive import effect, reactive
from navigator.testing import settle


class Model:
    query: str = reactive("")


model = Model()
searches = []
effect(model, lambda m: searches.append(m.query))
model.query = "*.py"
assert searches == [""]  # queued, not run
settle()
assert searches == ["", "*.py"]
```
