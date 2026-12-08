<!-- source: 2211cbe34092 -->
# کمپوننٹس

کمپوننٹ ایک ویجٹ کلاس ہے، جو مارک اپ میں، Python میں، یا دونوں میں لکھی جاتی ہے۔ یہ صفحہ بتاتا ہے کہ دونوں نصف آپس میں کیسے جڑتے ہیں، فائلیں کہاں جاتی ہیں اور انہیں بلڈ کیسے کیا جاتا ہے۔

## فائلیں

`navml/widgets/dialog/label/` میں ایک کمپوننٹ ہے جس کے دونوں نصف موجود ہیں:

```text
label/
    __init__.py      re-exports Label
    label.nml        the markup half: declarations and children
    label.py         the hand-written half: painting, methods, handlers
    label_nml.py     generated from label.nml -- never edit
    label.pyi        generated type stub -- never edit
```

`from navml.widgets.dialog.label import Label` ضم شدہ کلاس دیتا ہے۔ امپورٹ ہوتے وقت جنریٹ شدہ کلاس ہاتھ سے لکھی گئی کلاس کی بیس کلاس بن جاتی ہے، اس لیے `label.py` ہر وہ پراپرٹی اور چائلڈ دیکھتا ہے جس کا اعلان مارک اپ کرتا ہے۔

کمپوننٹ امپورٹ کرنے والے کے لیے تینوں شکلیں ایک دوسرے کی جگہ لے سکتی ہیں:

| شکل | مثال | کب |
|---|---|---|
| صرف مارک اپ | [`Field`](../../reference/navml/widgets/dialog/field/field.md#field) | یہ صرف چائلڈ ویجٹس کا اعلان کرتا اور انہیں رکھتا ہے |
| صرف Python | [`CheckBoxes`](../../reference/navml/widgets/dialog/check_boxes/check_boxes.md#checkboxes) | یہ ایسی کسی چیز کا اعلان نہیں کرتا جو مارک اپ بہتر طور پر کہہ سکے |
| دونوں | [`Label`](../../reference/navml/widgets/dialog/label/label.md#label)، [`Dialog`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialog) | اس کے چائلڈ ویجٹس بھی ہیں *اور* یہ ڈرا بھی کرتا ہے، یا اسے میتھڈز چاہییں |

## دو نصف

مارک اپ والا نصف:

```nml
from navml.widgets.dialog.control import Control

#: A caption that belongs to the control beside it.
Label(Control):
    #: The caption, with one ``~A~`` run marking the letter that reaches it.
    property text: ""

    #: ``left``, ``center`` or ``right``.
    property align: "left"
```

ہاتھ سے لکھا گیا نصف وہی کلاس اور وہی بیس کلاس نام لیتا ہے جو مارک اپ میں ہے، جنریٹ شدہ کلاس کبھی نہیں:

```python
# label.py
from navkit.screen import Surface
from navml.widgets.dialog.control import Control


class Label(Control):
    """A caption that belongs to the control beside it."""

    def render(self, surface: Surface) -> None:
        surface.draw_text(0, 0, self.text, self.style, self.width)
```

- ہاتھ سے لکھا گیا `__init__` سب سے پہلے `super().__init__(**kwargs)` کال کرتا ہے؛ اس کے بعد `id` والا ہر چائلڈ موجود ہوتا ہے۔
- کمپوننٹ کی اعلان شدہ پراپرٹیز کی ورڈ آرگیومنٹس کی صورت میں آتی ہیں: `Label(text="~N~ame", link=entry)`۔ نامعلوم کی ورڈ ایکسیپشن پھینکتا ہے۔
- [`Component.built()`](../../reference/navml/component.md#componentbuilt) تب ایک بار چلتا ہے جب پورا درخت، اخذ شدہ دستاویز کے چائلڈ ویجٹس سمیت، موجود ہو۔ اسے ایسے کام کے لیے اوور رائیڈ کریں جسے ہر چائلڈ چاہیے مگر ایپلیکیشن نہیں۔
- جو پراپرٹی مارک اپ کے ایکسپریشن پڑھتے ہیں اس کا اعلان مارک اپ میں (`property`) ہونا چاہیے، صرف Python میں نہیں۔

## ڈائریکٹریاں اور `__init__.py`

ہر کمپوننٹ کو اپنے ماڈیول کے نام کی ڈائریکٹری ملتی ہے، اور فائلیں وہی نام دہراتی ہیں۔ ڈائریکٹری کا `__init__.py` کلاس کو دوبارہ ایکسپورٹ کرتا ہے:

```python
"""The ``Label`` component."""

from navml.widgets.dialog.label.label import Label

__all__ = ["Label"]
```

کمپوننٹس کا پیکیج خود کو ایک بار، اپنے `__init__.py` میں رجسٹر کرتا ہے، تاکہ امپورٹ پر اس کا مارک اپ مل جائے:

```python
import navml

navml.register(__name__)
```

کمپوننٹس گروپوں میں رکھے جاتے ہیں (`navml/widgets/dialog/`، `navml/widgets/menu/`، `navigator/widgets/manager/`)۔ گروپ کے `__init__.py` میں ایک docstring ہوتی ہے اور کچھ نہیں: ایک کمپوننٹ امپورٹ کرنے سے اس کے پڑوسی امپورٹ نہیں ہونے چاہییں، کیونکہ کسی دستاویز کو بلڈ کرنا ان کمپوننٹس کو امپورٹ کرتا ہے جو وہ استعمال کرتی ہے۔

## بلڈ کرنا

کوئی بھی `.nml` بدلنے کے بعد دوبارہ جنریٹ کریں۔ مارک اپ رکھنے والے ہر پیکیج کا نام دیں:

```sh
./venv/bin/python -m navml build navkit navml navigator
./venv/bin/python -m navml build --check navkit navml navigator
```

`--check` کچھ نہیں لکھتا اور جب کوئی جنریٹ شدہ فائل اپنے مارک اپ سے میل نہ کھائے تو 1 کے ساتھ ختم ہوتا ہے۔ `.pyi` اسٹب ہاتھ سے لکھے گئے نصف کے میتھڈز اور امپورٹس بھی نقل کرتا ہے، اس لیے کمپوننٹ کی `.py` (یا اس کے کسی مکسن (mixin)) کو بدلنا بھی اسے پرانا کر سکتا ہے: اس کے بعد بھی دوبارہ بلڈ کریں۔

- جنریٹ شدہ فائل `# navml: generated` سے شروع ہوتی ہے اور صرف تب ہی اوور رائٹ ہوتی ہے جب ایسا ہو۔
- `*_nml.py` یا `.pyi` کو کبھی ہاتھ سے نہ بدلیں؛ اگلا بلڈ انہیں بدل دیتا ہے۔
- اکیلا `python -m navml build` صرف انسٹال شدہ `navml` پیکیج بلڈ کرتا ہے۔

یہی بلڈ ایک فنکشن بھی ہے، [`navml.build.build()`](../../reference/navml/build.md#build)۔ یہ ایک عارضی پیکیج میں کمپوننٹ بلڈ کرتا ہے اور اسے استعمال کرتا ہے:

<!-- test -->
```python
import importlib
import sys
import textwrap
from pathlib import Path

from navml.build import build

package = Path("greeting")
component = package / "greeter"
component.mkdir(parents=True)
(package / "__init__.py").write_text("import navml\nnavml.register(__name__)\n")
(component / "__init__.py").write_text("from greeting.greeter.greeter import Greeter\n")
(component / "greeter.nml").write_text(textwrap.dedent("""\
    from navml.widgets.dialog.static_text import StaticText

    Greeter:
        property who: "world"

        StaticText:
            id: line
            width: parent.width
            text: "Hello, " + root.who
"""))
(component / "greeter.py").write_text(textwrap.dedent("""\
    from navkit.widget import Widget


    class Greeter(Widget):
        def shout(self) -> str:
            return self.line.text.upper()
"""))

report = build([package])
assert sorted(p.name for p in report.written) == ["greeter.pyi", "greeter_nml.py"]

sys.path.insert(0, ".")
try:
    from greeting.greeter import Greeter

    greeter = Greeter(who="Ada", width=20)
    assert greeter.line.text == "Hello, Ada"
    greeter.who = "Grace"
    assert greeter.shout() == "HELLO, GRACE"
finally:
    sys.path.remove(".")
    for name in [m for m in sys.modules if m.startswith("greeting")]:
        del sys.modules[name]
    importlib.invalidate_caches()
```

## کمپوننٹ سے اخذ کرنا

دستاویز کسی دوسرے کمپوننٹ سے کسی بھی کلاس کی طرح اخذ ہوتی ہے۔ اس کے اپنے چائلڈ ویجٹس بیس کے چائلڈ ویجٹس کے بعد بنتے ہیں، اور اس کی پراپرٹی لائنیں وہ سیٹ کرتی ہیں جس کا اعلان بیس کرتی ہے:

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.field import Field

#: F7: make a directory.
MkdirDialog(Dialog):
    modal_width: 52
    modal_height: 8
    title: "Make directory"

    Field:
        id: entry
        y: 2
        anchors:
            left: 2
            right: 2
        label_text: "~D~irectory name"
        label_width: 21
        history_id: "mkdir"
```

```python
# mkdir_dialog.py
from typing import Any

from navml.widgets.dialog.dialog import Dialog


class MkdirDialog(Dialog):
    def accept(self) -> Any:
        return self.entry.value.strip() or None
```

`modal_width: 52` ایسی پراپرٹی اسائن کرتا ہے جس سے بیس اپنی جیومیٹری بائنڈ کرتی ہے۔ اس کے بجائے `width: 52` لکھنا بیس کی بائنڈنگ پر اسائن کرتا اور ایکسیپشن پھینکتا۔

## صرف Python والے کمپوننٹس

جس کمپوننٹ کا مارک اپ نہ ہو وہ کمپوننٹ ڈائریکٹری میں ایک عام کلاس ہے، اسی طرح کے `__init__.py` کے ساتھ۔ یہ کی ورڈ آرگیومنٹس اسی طرح لیتا ہے جیسے کوئی بھی `Widget`:

```python
from navkit.reactive import reactive
from navkit.screen import Surface
from navkit.widget import Widget


class Meter(Widget):
    """A bar as wide as *value* out of *total*."""

    value: int = reactive(0)
    total: int = reactive(100)

    def __init__(self, **kwargs) -> None:
        super().__init__(**kwargs)
        self.height = 1

    def render(self, surface: Surface) -> None:
        filled = self.width * self.value // max(1, self.total)
        surface.draw_text(0, 0, "#" * filled, self.style, self.width)
```

## بڑی کلاس کو مکسنز میں بانٹنا

ہاتھ سے لکھا گیا جو نصف ایک فائل کے لیے بہت بڑا ہو اسے فیچر کے لحاظ سے کمپوننٹ ڈائریکٹری میں [`Mixin`](../../reference/navkit/widget.md#mixin) ماڈیولز میں بانٹا جاتا ہے۔ ہر ایک میں صرف میتھڈز ہوتے ہیں؛ حالت، `keys` اور `checks` کلاس ہی میں رہتے ہیں۔

```text
manager/manager/
    manager.nml
    manager.py         class Manager(Copying, Views, Window)
    copying.py         class Copying(_Base)
    views.py           class Views(_Base)
```

```python
# copying.py
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from navigator.widgets.manager.manager import Manager as _Base
else:
    from navkit.widget import Mixin as _Base


class Copying(_Base):
    async def on_copy(self, event) -> bool:
        self.spawn(self.copy_files())
        return True

    async def copy_files(self) -> None:
        ...
```

```python
# manager.py
from navml.widgets.window import Window

from navigator.widgets.manager.manager.copying import Copying
from navigator.widgets.manager.manager.views import Views


class Manager(Copying, Views, Window):
    ...
```

- بیس کلاسوں میں مکسنز پہلے آتے ہیں؛ مارک اپ کی بیس کلاس آخر میں۔
- مکسن `keys`، `checks`، `enables` یا کسی `reactive`/`computed` کا اعلان نہیں کر سکتا؛ امپورٹ پر یہ رد کر دیا جاتا ہے۔
- ہر `on_*` میتھڈ `async def` ہوتا ہے، مکسن میں بھی اور ہر جگہ بھی۔
- کئی مکسنز کے مشترکہ ہیلپرز ایک ساتھی ماڈیول (`helpers.py`) میں جاتے ہیں، کلاس کی `.py` میں نہیں، جس سے امپورٹ کا چکر (import cycle) بن جاتا۔
- بانٹی گئی صرف Python والی کلاس (جس کی `.nml` نہ ہو) کو ایک جنریٹ شدہ `<stem>_surface.pyi` ملتی ہے، جسے اس کے مکسنز `TYPE_CHECKING` کے تحت `_Base` کے طور پر امپورٹ کرتے ہیں؛ `navml build` اسے لکھتا ہے۔
