<!-- source: 2211cbe34092 -->
# कम्पोनेन्ट

कम्पोनेन्ट भनेको मार्कअपमा, Python मा, वा दुवैमा लेखिएको एउटा विजेट क्लास हो। यो पृष्ठले आधा भागहरू कसरी मिल्छन्, फाइलहरू कहाँ जान्छन् र तिनलाई कसरी बिल्ड गर्ने भनेर बताउँछ।

## फाइलहरू

`navml/widgets/dialog/label/` मा दुवै आधा भाग भएको कम्पोनेन्ट छ:

```text
label/
    __init__.py      re-exports Label
    label.nml        the markup half: declarations and children
    label.py         the hand-written half: painting, methods, handlers
    label_nml.py     generated from label.nml -- never edit
    label.pyi        generated type stub -- never edit
```

`from navml.widgets.dialog.label import Label` ले मर्ज गरिएको क्लास दिन्छ। इम्पोर्ट हुँदा जेनेरेट गरिएको क्लास हातले लेखिएको क्लासको बेस बन्छ, त्यसैले `label.py` ले मार्कअपले घोषणा गर्ने हरेक प्रोपर्टी र बच्चा विजेट देख्छ।

कम्पोनेन्ट इम्पोर्ट गर्नेका लागि तीनै आकार एकअर्काको सट्टा चल्छन्:

| आकार | उदाहरण | कहिले |
|---|---|---|
| मार्कअप मात्र | [`Field`](../../reference/navml/widgets/dialog/field/field.md#field) | यसले बच्चा विजेटहरू घोषणा गर्ने र राख्ने मात्र गर्छ |
| Python मात्र | [`CheckBoxes`](../../reference/navml/widgets/dialog/check_boxes/check_boxes.md#checkboxes) | मार्कअपले राम्ररी भन्ने कुनै कुरा यसले घोषणा गर्दैन |
| दुवै | [`Label`](../../reference/navml/widgets/dialog/label/label.md#label), [`Dialog`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialog) | यससँग बच्चा विजेटहरू छन् *र* यसले पेन्ट गर्छ, वा यसलाई मेथडहरू चाहिन्छन् |

## दुई आधा भाग

मार्कअप आधा भाग:

```nml
from navml.widgets.dialog.control import Control

#: A caption that belongs to the control beside it.
Label(Control):
    #: The caption, with one ``~A~`` run marking the letter that reaches it.
    property text: ""

    #: ``left``, ``center`` or ``right``.
    property align: "left"
```

हातले लेखिएको आधा भागले मार्कअपकै क्लास र बेसको नाम लिन्छ, जेनेरेट गरिएको क्लासको कहिल्यै होइन:

```python
# label.py
from navkit.screen import Surface
from navml.widgets.dialog.control import Control


class Label(Control):
    """A caption that belongs to the control beside it."""

    def render(self, surface: Surface) -> None:
        surface.draw_text(0, 0, self.text, self.style, self.width)
```

- हातले लेखिएको `__init__` ले सबैभन्दा पहिले `super().__init__(**kwargs)` बोलाउँछ; त्यसपछि `id` भएको हरेक बच्चा विजेट अस्तित्वमा हुन्छ।
- कम्पोनेन्टका घोषणा गरिएका प्रोपर्टीहरू किवर्ड आर्गुमेन्टका रूपमा आउँछन्: `Label(text="~N~ame", link=entry)`। अज्ञात किवर्डले एक्सेप्सन उठाउँछ।
- [`Component.built()`](../../reference/navml/component.md#componentbuilt) पूरा रूख, डेराइभ गरिएको कागजातका बच्चा विजेटहरूसमेत, बनेपछि एक पटक चल्छ। हरेक बच्चा विजेट चाहिने तर एप्लिकेसन नचाहिने कामका लागि यसलाई ओभरराइड गर्नुहोस्।
- मार्कअपका एक्सप्रेसनहरूले पढ्ने प्रोपर्टी Python मा मात्र होइन, मार्कअपमै (`property`) घोषणा गरिनुपर्छ।

## फोल्डर र `__init__.py`

हरेक कम्पोनेन्टले आफ्नो मोड्युलको नाममा फोल्डर पाउँछ, र फाइलहरूले त्यही नाम दोहोर्‍याउँछन्। फोल्डरको `__init__.py` ले क्लासलाई फेरि एक्सपोर्ट गर्छ:

```python
"""The ``Label`` component."""

from navml.widgets.dialog.label.label import Label

__all__ = ["Label"]
```

कम्पोनेन्टहरूको प्याकेजले आफूलाई आफ्नै `__init__.py` मा एक पटक दर्ता गर्छ, ताकि इम्पोर्ट हुँदा त्यसको मार्कअप भेटियोस्:

```python
import navml

navml.register(__name__)
```

कम्पोनेन्टहरू समूहमा राखिन्छन् (`navml/widgets/dialog/`, `navml/widgets/menu/`, `navigator/widgets/manager/`)। समूहको `__init__.py` मा डकस्ट्रिङ मात्र हुन्छ, अरू केही होइन: एउटा कम्पोनेन्ट इम्पोर्ट गर्दा त्यसका छिमेकीहरू इम्पोर्ट हुनु हुँदैन, किनभने कागजात बिल्ड गर्दा त्यसले प्रयोग गर्ने कम्पोनेन्टहरू इम्पोर्ट हुन्छन्।

## बिल्ड गर्नु

कुनै पनि `.nml` सम्पादन गरेपछि फेरि जेनेरेट गर्नुहोस्। मार्कअप भएका सबै प्याकेजको नाम दिनुहोस्:

```sh
./venv/bin/python -m navml build navkit navml navigator
./venv/bin/python -m navml build --check navkit navml navigator
```

`--check` ले केही लेख्दैन र जेनेरेट गरिएको फाइल आफ्नो मार्कअपसँग मेल नखाँदा 1 सहित बाहिरिन्छ। `.pyi` स्टबले हातले लेखिएको आधा भागका मेथड र इम्पोर्टहरू पनि प्रतिलिपि गर्छ, त्यसैले कम्पोनेन्टको `.py` (वा त्यसको कुनै मिक्सिन) सम्पादन गर्दा पनि यो पुरानो हुन सक्छ: त्यसपछि पनि फेरि बिल्ड गर्नुहोस्।

- जेनेरेट गरिएको फाइल `# navml: generated` बाट सुरु हुन्छ र त्यसो भएमा मात्र अधिलेखन गरिन्छ।
- `*_nml.py` वा `.pyi` लाई हातले कहिल्यै सम्पादन नगर्नुहोस्; अर्को बिल्डले तिनलाई प्रतिस्थापन गर्छ।
- खाली `python -m navml build` ले इन्स्टल गरिएको `navml` प्याकेज मात्र बिल्ड गर्छ।

त्यही बिल्ड एउटा फङ्सन पनि हो, [`navml.build.build()`](../../reference/navml/build.md#build)। यसले फ्याँकिने प्याकेजमा कम्पोनेन्ट बिल्ड गर्छ र त्यसलाई प्रयोग गर्छ:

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

## कम्पोनेन्टबाट डेराइभ गर्नु

कागजात अर्को कम्पोनेन्टबाट कुनै पनि क्लासझैँ डेराइभ हुन्छ। यसका आफ्नै बच्चा विजेटहरू बेसकाहरूपछि बन्छन्, र यसका प्रोपर्टी लाइनहरूले बेसले घोषणा गरेका कुराहरू सेट गर्छन्:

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

`modal_width: 52` ले बेसले आफ्नो ज्यामिति बाइन्ड गर्ने प्रोपर्टीमा मान असाइन गर्छ। त्यसको सट्टा `width: 52` लेख्दा बेसको बाइन्डिङमाथि मान असाइन हुन्थ्यो र एक्सेप्सन उठ्थ्यो।

## Python मात्रका कम्पोनेन्ट

मार्कअप नभएको कम्पोनेन्ट कम्पोनेन्ट फोल्डरमा रहेको साधारण क्लास हो, उही `__init__.py` सहित। यसले कुनै पनि `Widget` ले जस्तै किवर्ड आर्गुमेन्टहरू लिन्छ:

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

## ठूलो क्लासलाई मिक्सिनमा विभाजन गर्नु

एउटा फाइलका लागि धेरै ठूलो हातले लेखिएको आधा भागलाई फिचर अनुसार कम्पोनेन्ट फोल्डरमा [`Mixin`](../../reference/navkit/widget.md#mixin) मोड्युलहरूमा विभाजन गरिन्छ। हरेकमा मेथडहरू मात्र हुन्छन्; अवस्था, `keys` र `checks` क्लासमै रहन्छन्।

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

- बेसहरूमा मिक्सिनहरू पहिले आउँछन्; मार्कअपको बेस अन्तिममा आउँछ।
- मिक्सिनले `keys`, `checks`, `enables` वा कुनै `reactive`/`computed` घोषणा गर्न सक्दैन; इम्पोर्ट हुँदा त्यो अस्वीकार गरिन्छ।
- हरेक `on_*` मेथड `async def` हो, अरू जहाँ जस्तै मिक्सिनमा पनि।
- धेरै मिक्सिनले साझा गर्ने सहायक फङ्सनहरू क्लासको `.py` मा होइन, छेउको मोड्युलमा (`helpers.py`) जान्छन्, किनभने त्यो इम्पोर्ट चक्र बन्थ्यो।
- विभाजित Python मात्रको क्लास (`.nml` नभएको) ले जेनेरेट गरिएको `<stem>_surface.pyi` पाउँछ, जसलाई त्यसका मिक्सिनहरूले `TYPE_CHECKING` मुनि `_Base` का रूपमा इम्पोर्ट गर्छन्; `navml build` ले यसलाई लेख्छ।
