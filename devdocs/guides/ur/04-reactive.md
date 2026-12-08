<!-- source: 6222934c4d1d -->
# ری ایکٹو ویلیوز

ری ایکٹو ایٹریبیوٹ دیکھنے میں سادہ ایٹریبیوٹ جیسا ہوتا ہے لیکن یاد رکھتا ہے کہ اسے کس نے پڑھا۔ اسے بدلیں، تو اس سے اخذ کی گئی ہر چیز پرانی ہو جاتی ہے؛ جن ویجٹس نے اسے ڈرا کیا تھا وہ دوبارہ ڈرا ہوتے ہیں۔ یہ سب [`navkit.reactive`](../../reference/navkit/reactive.md) میں ہے۔

| اعلان | یہ کیا ہے |
|---|---|
| [`reactive(default)`](../../reference/navkit/reactive.md#reactive) | ایک ماخذ: وہ ویلیو جو آپ دیتے ہیں |
| [`computed`](../../reference/navkit/reactive.md#computed) | دوسری ویلیوز سے اخذ کی گئی ویلیو، جو ان کے بدلنے کے بعد پڑھے جانے پر دوبارہ حساب ہوتی ہے |
| [`bind(expression)`](../../reference/navkit/reactive.md#bind) | *ایک انسٹینس* کا ری ایکٹو ایٹریبیوٹ جو کسی ایکسپریشن کے پیچھے چلتا ہے |
| [`effect(obj, function)`](../../reference/navkit/reactive.md#effect) | ایک سائیڈ ایفیکٹ جو اپنے ان پٹس بدلنے کے بعد دوبارہ چلتا ہے |

## `reactive` اور `computed`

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

`__dict__` والا کوئی بھی آبجیکٹ انہیں رکھ سکتا ہے؛ [`Widget`](../../reference/navkit/widget.md#widget) پر کسی بھی ری ایکٹو ایٹریبیوٹ کی تبدیلی دوبارہ ڈرا کرنے کی درخواست کرتی ہے۔ قابلِ تبدیلی (mutable) ڈیفالٹ `factory=` سے دیں: `entries: list = reactive(factory=list)`۔

**ہر رائٹ کو اینوٹیشن کے مطابق جانچا جاتا ہے۔** `count: int = reactive(0)` کسی `str` کو [`ReactiveTypeError`](../../reference/navkit/reactive.md#reactivetypeerror) (ایک `TypeError`) کے ساتھ رد کر دیتا ہے۔ یہ جانچ چھوڑنے کے لیے `Any` اینوٹیشن دیں، یا کوئی اینوٹیشن نہ دیں۔

## کلیکشنز کو بدل کر نیا دینا ضروری ہے

تبدیلی اس وقت محسوس کی جاتی ہے جب ایٹریبیوٹ کو *مختلف* ویلیو دی جائے۔ کسی لسٹ کو اپنی جگہ پر بدل کر واپس دینے سے کچھ نہیں بدلتا۔

```python
panel.entries.append(entry)               # nobody is told
panel.entries = panel.entries             # still nobody: the same object

panel.entries = [*panel.entries, entry]   # a new list: noticed
widget.classes = widget.classes | {"hot"} # frozensets the same way (or add_class())
```

## کمپیوٹڈ ویلیو رائٹ نہیں کر سکتی

کمپیوٹڈ ویلیو (computed) خالص ہوتی ہے: یہ کسی بھی لمحے دوبارہ چلائی جا سکتی ہے، ڈرا کرنے کے بیچ میں بھی۔ اس کے اندر سے کسی ری ایکٹو ایٹریبیوٹ کو ویلیو دینا [`ReactiveError`](../../reference/navkit/reactive.md#reactiveerror) پھینکتا ہے۔ اس کام کے لیے ایفیکٹ استعمال کریں۔

```python
class Panel(Widget):
    @computed
    def total(self):
        self.status = "counting"  # ReactiveError: Panel.total is computed and may not assign Panel.status
        return sum(entry.size for entry in self.entries)
```

## بائنڈنگز

`obj.attr = bind(lambda obj: ...)` ایک انسٹینس کے ایٹریبیوٹ کو کسی ایکسپریشن کے پیچھے چلاتا ہے۔ ایکسپریشن کو وہ آبجیکٹ ملتا ہے جس کا یہ ایٹریبیوٹ ہے؛ یہ سستی سے (lazily) چلتا ہے اور صرف اس وقت دوبارہ چلتا ہے جب اس کی پڑھی ہوئی کوئی چیز بدلی ہو۔ مارک اپ کی پراپرٹی ایکسپریشنز اسی میں کمپائل ہوتی ہیں۔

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

- **زندہ بائنڈنگ کے اوپر ویلیو دینا ایکسیپشن پھینکتا ہے۔** پہلے `unbind()` کریں، یا اسے بدلنے کے لیے دوسرا `bind()` دیں۔
- [`unbind()`](../../reference/navkit/reactive.md#unbind)، [`is_bound()`](../../reference/navkit/reactive.md#is_bound) اور [`peek()`](../../reference/navkit/reactive.md#peek) ایٹریبیوٹ کو اس کے کلاس ایٹریبیوٹ (`Widget.width`) سے پکارتے ہیں، سٹرنگ سے نہیں۔
- ایسے ایٹریبیوٹ پر `bind()` جو ری ایکٹو نہ ہو، بس محفوظ ہو جاتا ہے: کچھ بھی پیچھے نہیں چلتا۔ اس کا repr، `<unassigned binding ...>`، یہ ظاہر کر دیتا ہے۔
- ویجٹ کی وہ پراپرٹی جس پر ویجٹ خود چلتا ہے، جیسے پینل کا `path`، بائنڈ نہیں کی جا سکتی: صارف کے چلنے کے ساتھ اسے ویلیو دی جاتی ہے۔ اس کی بجائے اسے ابتدائی ویلیو دیں۔

## ایفیکٹس

ایفیکٹ (effect) ایک بار فوراً چلتا ہے (اسی طرح اسے پتا چلتا ہے کہ وہ کیا پڑھتا ہے)، پھر ان میں سے کسی ویلیو کے بدلنے کے بعد دوبارہ۔ یہ **ایونٹس کے بیچ کے بعد، ڈرا کرنے سے پہلے** چلتا ہے، کبھی کسی ہینڈلر کے بیچ میں نہیں۔ یہ ویلیو دے سکتا ہے، تھریڈ کے ذریعے ڈسک پڑھ سکتا ہے، یا کچھ بھی اور کر سکتا ہے۔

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

ہر اس ویجٹ کے لیے جسے ہٹایا اور واپس رکھا جا سکتا ہو، **ایفیکٹس `mounted()` میں ہوتے ہیں**: [`remove()`](../../reference/navkit/widget.md#widgetremove) پورے سب ٹری کے ایفیکٹس ختم کر دیتا ہے، اور واپس رکھا گیا ویجٹ دوبارہ ماؤنٹ ہوتا ہے۔ `effect()` ایک ہینڈل لوٹاتا ہے جس کا `dispose()` اسے پہلے روک دیتا ہے۔

ایفیکٹ کے اندر کسی ویلیو کو اس پر انحصار کیے بغیر پڑھنے کے لیے [`peek(obj, Class.attr)`](../../reference/navkit/reactive.md#peek) استعمال کریں، عام طور پر وہ ایٹریبیوٹ جسے ایفیکٹ ویلیو دینے والا ہے۔

## ایپلیکیشن کے بغیر ٹیسٹ کرنا

جب کوئی لوپ نہ چل رہا ہو تو قطار میں پڑے ایفیکٹس کو کوئی نہیں چلاتا۔ جو ٹیسٹ کسی ماڈل کو براہِ راست بدلتا ہے، وہ جانچنے سے پہلے [`settle()`](../../reference/navigator/testing.md#settle) کال کرتا ہے۔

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
