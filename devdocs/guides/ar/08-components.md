<!-- source: 2211cbe34092 -->
# المكوّنات

المكوّن صنف ويدجت واحد، مكتوب بالترميز، أو بـ Python، أو بكليهما. تشرح هذه الصفحة كيف يتلاءم النصفان، وأين توضع الملفات، وكيف تُبنى.

## الملفات

يحتوي `navml/widgets/dialog/label/` على مكوّن بنصفيه:

```text
label/
    __init__.py      re-exports Label
    label.nml        the markup half: declarations and children
    label.py         the hand-written half: painting, methods, handlers
    label_nml.py     generated from label.nml -- never edit
    label.pyi        generated type stub -- never edit
```

يعطي `from navml.widgets.dialog.label import Label` الصنف المدمج. عند الاستيراد يصبح الصنف المولَّد صنفًا أساسيًا للصنف المكتوب يدويًا، لذا يرى `label.py` كل خاصية وكل ابن يصرّح عنهما الترميز.

الأشكال الثلاثة قابلة للتبادل بالنسبة إلى من يستورد المكوّن:

| الشكل | مثال | متى |
|---|---|---|
| ترميز فقط | [`Field`](../../reference/navml/widgets/dialog/field/field.md#field) | لا يفعل إلا أن يصرّح ويضع الأبناء |
| Python فقط | [`CheckBoxes`](../../reference/navml/widgets/dialog/check_boxes/check_boxes.md#checkboxes) | لا يصرّح عن شيء يقوله الترميز بشكل أفضل |
| كلاهما | [`Label`](../../reference/navml/widgets/dialog/label/label.md#label)، [`Dialog`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialog) | له أبناء *ويرسم* أيضًا، أو يحتاج إلى توابع |

## النصفان

نصف الترميز:

```nml
from navml.widgets.dialog.control import Control

#: A caption that belongs to the control beside it.
Label(Control):
    #: The caption, with one ``~A~`` run marking the letter that reaches it.
    property text: ""

    #: ``left``, ``center`` or ``right``.
    property align: "left"
```

النصف المكتوب يدويًا يسمّي الصنف نفسه والصنف الأساسي نفسه كما في الترميز، ولا يسمّي الصنف المولَّد أبدًا:

```python
# label.py
from navkit.screen import Surface
from navml.widgets.dialog.control import Control


class Label(Control):
    """A caption that belongs to the control beside it."""

    def render(self, surface: Surface) -> None:
        surface.draw_text(0, 0, self.text, self.style, self.width)
```

- يستدعي `__init__` المكتوب يدويًا `super().__init__(**kwargs)` أولًا؛ وكل ابن له `id` يكون موجودًا بعده.
- تصل الخصائص المصرَّح عنها في المكوّن وسائطَ مسمّاة: `Label(text="~N~ame", link=entry)`. والوسيط المسمّى غير المعروف يرفع استثناء.
- يعمل [`Component.built()`](../../reference/navml/component.md#componentbuilt) مرة واحدة حين تكون الشجرة كلها موجودة، بما فيها أبناء المستند المشتق. أعد تعريفه للعمل الذي يحتاج إلى كل الأبناء ولا يحتاج إلى تطبيق.
- الخاصية التي تقرؤها تعبيرات الترميز يجب أن يُصرَّح عنها في الترميز (`property`)، لا في Python فقط.

## المجلدات و`__init__.py`

لكل مكوّن مجلد باسم وحدته، والملفات تكرر هذا الاسم. يعيد `__init__.py` الخاص بالمجلد تصدير الصنف:

```python
"""The ``Label`` component."""

from navml.widgets.dialog.label.label import Label

__all__ = ["Label"]
```

حزمة المكوّنات تسجّل نفسها مرة واحدة، في `__init__.py` الخاص بها، لكي يُعثر على ترميزها عند الاستيراد:

```python
import navml

navml.register(__name__)
```

تُجمَّع المكوّنات في مجموعات (`navml/widgets/dialog/`، `navml/widgets/menu/`، `navigator/widgets/manager/`). يحتوي `__init__.py` الخاص بالمجموعة على docstring ولا شيء غيره: يجب ألا يستورد استيراد مكوّن واحد جيرانه، لأن بناء مستند يستورد المكوّنات التي يستخدمها.

## البناء

بعد تحرير أي `.nml`، أعد التوليد. سمِّ كل حزمة تحتوي على ترميز:

```sh
./venv/bin/python -m navml build navkit navml navigator
./venv/bin/python -m navml build --check navkit navml navigator
```

لا يكتب `--check` شيئًا ويخرج بالرمز 1 حين لا يعود ملف مولَّد مطابقًا لترميزه. ملف الأنواع `.pyi` ينسخ أيضًا توابع النصف المكتوب يدويًا واستيراداته، لذا فتحرير `.py` لمكوّن (أو أحد أصناف الخلط (mixin) الخاصة به) قد يجعله قديمًا أيضًا: أعد البناء بعد ذلك كذلك.

- يبدأ الملف المولَّد بـ `# navml: generated` ولا يُكتب فوقه إلا إذا كان كذلك.
- لا تحرر `*_nml.py` أو `.pyi` يدويًا أبدًا؛ فالبناء التالي يستبدلهما.
- الأمر المجرد `python -m navml build` لا يبني إلا حزمة `navml` المثبَّتة.

البناء نفسه متاح دالةً، [`navml.build.build()`](../../reference/navml/build.md#build). هذا يبني مكوّنًا في حزمة مؤقتة ويستخدمه:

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

## الاشتقاق من مكوّن

يشتق المستند من مكوّن آخر كما من أي صنف. يُبنى أبناؤه بعد أبناء الصنف الأساسي، وتضبط أسطر خصائصه ما يصرّح عنه الصنف الأساسي:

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

يسند `modal_width: 52` قيمة إلى خاصية يربط الصنف الأساسي هندسته بها. أما كتابة `width: 52` بدلًا منها فتسند قيمة فوق ربط الصنف الأساسي وترفع استثناء.

## مكوّنات Python فقط

المكوّن الذي لا ترميز له صنف عادي في مجلد مكوّن، مع `__init__.py` نفسه. يأخذ وسائط مسمّاة كما يفعل أي `Widget`:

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

## تقسيم صنف كبير إلى أصناف خلط

النصف المكتوب يدويًا الأكبر من أن يتسع له ملف واحد يُقسَّم بحسب الميزة إلى وحدات [`Mixin`](../../reference/navkit/widget.md#mixin) في مجلد المكوّن. كل منها يحتوي على توابع فقط؛ أما الحالة و`keys` و`checks` فتبقى في الصنف.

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

- أصناف الخلط تأتي أولًا في الأصناف الأساسية؛ والصنف الأساسي للترميز يأتي أخيرًا.
- لا يجوز لصنف الخلط أن يصرّح عن `keys` أو `checks` أو `enables` أو أي `reactive`/`computed`؛ فذلك يُرفض عند الاستيراد.
- كل تابع `on_*` هو `async def`، في صنف الخلط كما في أي مكان.
- الدوال المساعدة التي تتشاركها عدة أصناف خلط توضع في وحدة شقيقة (`helpers.py`)، لا في ملف `.py` الخاص بالصنف، وإلا نشأت حلقة استيراد.
- الصنف المقسَّم المكتوب بـ Python فقط (بلا `.nml`) يحصل على ملف مولَّد `<stem>_surface.pyi` تستورده أصناف الخلط الخاصة به باسم `_Base` تحت `TYPE_CHECKING`؛ ويكتبه `navml build`.
