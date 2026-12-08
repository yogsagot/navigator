<!-- source: 2211cbe34092 -->
# कंपोनेंट

कंपोनेंट एक विजेट क्लास है, जो मार्कअप में, Python में या दोनों में लिखी जाती है। यह पृष्ठ बताता है कि दोनों आधे भाग कैसे जुड़ते हैं, फ़ाइलें कहाँ जाती हैं और उन्हें बिल्ड कैसे करते हैं।

## फ़ाइलें

`navml/widgets/dialog/label/` में दोनों आधे भागों वाला एक कंपोनेंट है:

```text
label/
    __init__.py      re-exports Label
    label.nml        the markup half: declarations and children
    label.py         the hand-written half: painting, methods, handlers
    label_nml.py     generated from label.nml -- never edit
    label.pyi        generated type stub -- never edit
```

`from navml.widgets.dialog.label import Label` मर्ज की हुई क्लास देता है। इम्पोर्ट होने पर जनरेट की गई क्लास हाथ से लिखी क्लास की बेस क्लास बन जाती है, इसलिए `label.py` को मार्कअप में घोषित हर प्रॉपर्टी और चाइल्ड दिखता है।

कंपोनेंट को इम्पोर्ट करने वाले के लिए तीनों रूप एक-दूसरे के बदले चल सकते हैं:

| रूप | उदाहरण | कब |
|---|---|---|
| केवल मार्कअप | [`Field`](../../reference/navml/widgets/dialog/field/field.md#field) | वह केवल चाइल्ड घोषित करता है और उन्हें रखता है |
| केवल Python | [`CheckBoxes`](../../reference/navml/widgets/dialog/check_boxes/check_boxes.md#checkboxes) | वह ऐसा कुछ घोषित नहीं करता जिसे मार्कअप बेहतर कह सके |
| दोनों | [`Label`](../../reference/navml/widgets/dialog/label/label.md#label), [`Dialog`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialog) | उसके चाइल्ड हैं *और* वह पेंट करता है, या उसे मेथड चाहिए |

## दो आधे भाग

मार्कअप वाला आधा भाग:

```nml
from navml.widgets.dialog.control import Control

#: A caption that belongs to the control beside it.
Label(Control):
    #: The caption, with one ``~A~`` run marking the letter that reaches it.
    property text: ""

    #: ``left``, ``center`` or ``right``.
    property align: "left"
```

हाथ से लिखा आधा भाग वही क्लास और वही बेस क्लास बताता है जो मार्कअप बताता है, जनरेट की गई क्लास कभी नहीं:

```python
# label.py
from navkit.screen import Surface
from navml.widgets.dialog.control import Control


class Label(Control):
    """A caption that belongs to the control beside it."""

    def render(self, surface: Surface) -> None:
        surface.draw_text(0, 0, self.text, self.style, self.width)
```

- हाथ से लिखा `__init__` सबसे पहले `super().__init__(**kwargs)` बुलाता है; उसके बाद `id` वाला हर चाइल्ड मौजूद होता है।
- कंपोनेंट की घोषित प्रॉपर्टी कीवर्ड आर्ग्युमेंट के रूप में आती हैं: `Label(text="~N~ame", link=entry)`। अज्ञात कीवर्ड एक्सेप्शन उठाता है।
- [`Component.built()`](../../reference/navml/component.md#componentbuilt) तब एक बार चलता है जब पूरा ट्री, व्युत्पन्न दस्तावेज़ के चाइल्ड सहित, मौजूद हो। उस काम के लिए इसे ओवरराइड कीजिए जिसे हर चाइल्ड चाहिए पर ऐप्लिकेशन नहीं।
- जो प्रॉपर्टी मार्कअप के एक्सप्रेशन पढ़ते हैं, वह मार्कअप में (`property`) घोषित होनी चाहिए, केवल Python में नहीं।

## निर्देशिकाएँ और `__init__.py`

हर कंपोनेंट को उसके मॉड्यूल के नाम वाली एक निर्देशिका मिलती है, और फ़ाइलें वही नाम दोहराती हैं। निर्देशिका का `__init__.py` क्लास को फिर से एक्सपोर्ट करता है:

```python
"""The ``Label`` component."""

from navml.widgets.dialog.label.label import Label

__all__ = ["Label"]
```

कंपोनेंट का पैकेज अपने `__init__.py` में एक बार स्वयं को रजिस्टर करता है, ताकि इम्पोर्ट पर उसका मार्कअप मिल जाए:

```python
import navml

navml.register(__name__)
```

कंपोनेंट समूहों में रखे जाते हैं (`navml/widgets/dialog/`, `navml/widgets/menu/`, `navigator/widgets/manager/`)। समूह के `__init__.py` में एक docstring होती है और कुछ नहीं: एक कंपोनेंट इम्पोर्ट करने से उसके पड़ोसी इम्पोर्ट नहीं होने चाहिए, क्योंकि किसी दस्तावेज़ को बिल्ड करना उसके इस्तेमाल किए कंपोनेंट इम्पोर्ट करता है।

## बिल्ड करना

कोई भी `.nml` बदलने के बाद फिर से जनरेट कीजिए। मार्कअप वाले हर पैकेज का नाम दीजिए:

```sh
./venv/bin/python -m navml build navkit navml navigator
./venv/bin/python -m navml build --check navkit navml navigator
```

`--check` कुछ नहीं लिखता और 1 के साथ बाहर निकलता है जब कोई जनरेट की गई फ़ाइल अपने मार्कअप से मेल नहीं खाती। `.pyi` स्टब हाथ से लिखे आधे भाग के मेथड और इम्पोर्ट भी कॉपी करता है, इसलिए कंपोनेंट की `.py` (या उसके किसी मिक्सिन) को बदलने से भी वह पुराना पड़ सकता है: उसके बाद भी फिर से बिल्ड कीजिए।

- जनरेट की गई फ़ाइल `# navml: generated` से शुरू होती है, और केवल तभी ओवरराइट होती है जब वह ऐसे शुरू हो।
- `*_nml.py` या `.pyi` को कभी हाथ से मत बदलिए; अगला बिल्ड उन्हें बदल देता है।
- अकेला `python -m navml build` केवल इंस्टॉल किया गया `navml` पैकेज बिल्ड करता है।

यही बिल्ड एक फ़ंक्शन भी है, [`navml.build.build()`](../../reference/navml/build.md#build)। यह एक अस्थायी पैकेज में एक कंपोनेंट बिल्ड करता है और उसे इस्तेमाल करता है:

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

## किसी कंपोनेंट से व्युत्पन्न करना

दस्तावेज़ किसी दूसरे कंपोनेंट से किसी भी क्लास की तरह व्युत्पन्न होता है। उसके अपने चाइल्ड बेस के चाइल्ड के बाद बनते हैं, और उसकी प्रॉपर्टी पंक्तियाँ वह सेट करती हैं जो बेस घोषित करता है:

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

`modal_width: 52` वह प्रॉपर्टी असाइन करता है जिससे बेस अपनी ज्यामिति बाइंड करता है। इसके बजाय `width: 52` लिखना बेस की बाइंडिंग के ऊपर असाइन करेगा और एक्सेप्शन उठाएगा।

## केवल Python वाले कंपोनेंट

बिना मार्कअप वाला कंपोनेंट कंपोनेंट निर्देशिका में एक साधारण क्लास है, उसी `__init__.py` के साथ। वह किसी भी `Widget` की तरह कीवर्ड आर्ग्युमेंट लेता है:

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

## बड़ी क्लास को मिक्सिन में बाँटना

जो हाथ से लिखा आधा भाग एक फ़ाइल के लिए बहुत बड़ा है, उसे फ़ीचर के अनुसार कंपोनेंट निर्देशिका में [`Mixin`](../../reference/navkit/widget.md#mixin) मॉड्यूलों में बाँटा जाता है। हर एक में केवल मेथड होते हैं; स्टेट, `keys` और `checks` क्लास में ही रहते हैं।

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

- बेस क्लासों में मिक्सिन पहले आते हैं; मार्कअप की बेस क्लास सबसे अंत में।
- मिक्सिन `keys`, `checks`, `enables` या कोई `reactive`/`computed` घोषित नहीं कर सकता; इसे इम्पोर्ट के समय अस्वीकार किया जाता है।
- हर `on_*` मेथड `async def` होता है, मिक्सिन में भी, कहीं और की तरह।
- कई मिक्सिन जो हेल्पर साझा करते हैं, वे एक सिबलिंग मॉड्यूल (`helpers.py`) में जाते हैं, क्लास की `.py` में नहीं, जिससे इम्पोर्ट चक्र बन जाता।
- बाँटी गई केवल-Python क्लास (बिना `.nml`) को एक जनरेट किया गया `<stem>_surface.pyi` मिलता है, जिसे उसके मिक्सिन `TYPE_CHECKING` के अंतर्गत `_Base` के रूप में इम्पोर्ट करते हैं; `navml build` उसे लिखता है।
