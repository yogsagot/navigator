<!-- source: 6222934c4d1d -->
# रियाक्टिभ मानहरू

रियाक्टिभ एट्रिब्युट साधारण एट्रिब्युटजस्तै देखिन्छ, तर यसलाई कसले पढ्यो भन्ने याद गर्छ। यसलाई बदल्नुहोस्, र यसबाट निकालिएका सबै कुरा पुराना हुन्छन्; यसलाई पेन्ट गरेका विजेटहरू फेरि पेन्ट हुन्छन्। यो सबै [`navkit.reactive`](../../reference/navkit/reactive.md) मा छ।

| घोषणा | यो के हो |
|---|---|
| [`reactive(default)`](../../reference/navkit/reactive.md#reactive) | स्रोत: तपाईंले राख्ने मान |
| [`computed`](../../reference/navkit/reactive.md#computed) | अरूबाट निकालिएको मान, ती बदलिएपछि पढ्दा फेरि गणना हुने |
| [`bind(expression)`](../../reference/navkit/reactive.md#bind) | कुनै अभिव्यक्तिलाई पछ्याउने *एउटा इन्स्ट्यान्सको* रियाक्टिभ एट्रिब्युट |
| [`effect(obj, function)`](../../reference/navkit/reactive.md#effect) | इनपुटहरू बदलिएपछि फेरि चल्ने साइड इफेक्ट |

## `reactive` र `computed`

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

`__dict__` भएको कुनै पनि वस्तुले यिनलाई बोक्न सक्छ; [`Widget`](../../reference/navkit/widget.md#widget) मा, कुनै पनि रियाक्टिभ एट्रिब्युट बदलिँदा फेरि पेन्ट माग्छ। परिवर्तनशील (mutable) पूर्वनिर्धारित मान `factory=` ले दिनुहोस्: `entries: list = reactive(factory=list)`।

**लेखाइलाई एनोटेसनसँग जाँचिन्छ।** `count: int = reactive(0)` ले `str` लाई [`ReactiveTypeError`](../../reference/navkit/reactive.md#reactivetypeerror) (एउटा `TypeError`) सहित अस्वीकार गर्छ। जाँच छाड्न `Any` एनोटेसन दिनुहोस्, वा एनोटेसन नै नदिनुहोस्।

## सङ्ग्रहहरू बदलिनुपर्छ

एट्रिब्युटमा *फरक* मान राख्दा मात्र परिवर्तन थाहा पाइन्छ। लिस्टलाई त्यहीँ परिवर्तन गरेर फेरि राख्दा केही बदलिँदैन।

```python
panel.entries.append(entry)               # nobody is told
panel.entries = panel.entries             # still nobody: the same object

panel.entries = [*panel.entries, entry]   # a new list: noticed
widget.classes = widget.classes | {"hot"} # frozensets the same way (or add_class())
```

## computed ले लेख्न पाउँदैन

computed शुद्ध हुन्छ: यो जुनसुकै बेला फेरि चलाउन सकिन्छ, पेन्टको बीचमा पनि। यसबाट रियाक्टिभ एट्रिब्युटमा मान राख्दा [`ReactiveError`](../../reference/navkit/reactive.md#reactiveerror) उठ्छ। त्यसका लागि इफेक्ट प्रयोग गर्नुहोस्।

```python
class Panel(Widget):
    @computed
    def total(self):
        self.status = "counting"  # ReactiveError: Panel.total is computed and may not assign Panel.status
        return sum(entry.size for entry in self.entries)
```

## बाइन्डिङहरू

`obj.attr = bind(lambda obj: ...)` ले एउटा इन्स्ट्यान्सको एट्रिब्युटलाई कुनै अभिव्यक्ति पछ्याउने बनाउँछ। अभिव्यक्तिले एट्रिब्युटको मालिक वस्तु पाउँछ; यो आवश्यक परेपछि मात्र (lazily) चल्छ र यसले पढेको कुनै कुरा बदलिएमा मात्र फेरि चल्छ। मार्कअपका प्रोपर्टी अभिव्यक्तिहरू यसैमा कम्पाइल हुन्छन्।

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

- **जीवित बाइन्डिङमाथि मान राख्दा एक्सेप्सन उठ्छ।** पहिले `unbind()` गर्नुहोस्, वा त्यसलाई बदल्न अर्को `bind()` राख्नुहोस्।
- [`unbind()`](../../reference/navkit/reactive.md#unbind), [`is_bound()`](../../reference/navkit/reactive.md#is_bound) र [`peek()`](../../reference/navkit/reactive.md#peek) ले एट्रिब्युटलाई स्ट्रिङले होइन, त्यसको क्लास एट्रिब्युटले (`Widget.width`) चिनाउँछन्।
- रियाक्टिभ नभएको एट्रिब्युटमा `bind()` सिधै भण्डार हुन्छ: केही पनि पछ्याउँदैन। यसको repr, `<unassigned binding ...>`, ले यो कुरा खोलिदिन्छ।
- विजेट आफैंले नेभिगेट गर्ने प्रोपर्टी, जस्तै प्यानलको `path`, बाइन्ड गर्न सकिँदैन: प्रयोगकर्ता सर्दै जाँदा यसमा मान राखिन्छ। यसको सट्टा यसलाई सुरुको मान दिनुहोस्।

## इफेक्टहरू

इफेक्ट तुरुन्तै एक पटक चल्छ (यसरी नै यसले आफूले के पढ्छ भनेर थाहा पाउँछ), त्यसपछि ती मानमध्ये कुनै बदलिएपछि फेरि चल्छ। यो **इभेन्टहरूको ब्याचपछि, पेन्टअघि** चल्छ, कहिल्यै ह्यान्डलरको बीचमा होइन। यसले मान राख्न, थ्रेडमार्फत डिस्क पढ्न, वा अरू जे पनि गर्न सक्छ।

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

हटाएर फेरि राख्न सकिने जुनसुकै विजेटका लागि **इफेक्टहरू `mounted()` मा हुन्छन्**: [`remove()`](../../reference/navkit/widget.md#widgetremove) ले पूरै सबट्रीका इफेक्टहरू हटाउँछ, र फेरि राखिएको विजेट फेरि माउन्ट हुन्छ। `effect()` ले एउटा ह्यान्डल फर्काउँछ, जसको `dispose()` ले यसलाई अघि नै रोक्छ।

इफेक्टभित्र कुनै मानमा निर्भर नभई त्यसलाई पढ्न [`peek(obj, Class.attr)`](../../reference/navkit/reactive.md#peek) प्रयोग गर्नुहोस्, प्रायः इफेक्टले मान राख्न लागेको एट्रिब्युट।

## एप्लिकेसनबिना टेस्ट गर्नु

कुनै लुप नचलिरहेको बेला लाममा रहेका इफेक्टहरू कसैले चलाउँदैन। मोडेललाई सिधै बदल्ने टेस्टले assert गर्नुअघि [`settle()`](../../reference/navigator/testing.md#settle) कल गर्छ।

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
