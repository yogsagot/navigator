<!-- source: 2211cbe34092 -->
# Компонентууд

Компонент нь тэмдэглэгээгээр, Python-оор эсвэл хоёулангаар нь бичсэн нэг виджетийн класс юм. Энэ хуудас хагасууд хэрхэн нийлдэг, файлууд хаана байрладаг, тэдгээрийг хэрхэн бүтээхийг тайлбарлана.

## Файлууд

`navml/widgets/dialog/label/` нь хоёр хагастай компонентыг агуулна:

```text
label/
    __init__.py      re-exports Label
    label.nml        the markup half: declarations and children
    label.py         the hand-written half: painting, methods, handlers
    label_nml.py     generated from label.nml -- never edit
    label.pyi        generated type stub -- never edit
```

`from navml.widgets.dialog.label import Label` нь нийлүүлсэн классыг өгнө. Импортлох үед үүсгэсэн класс гараар бичсэн классын үндсэн класс болдог тул `label.py` тэмдэглэгээний зарласан бүх шинж чанар болон хүүхэд виджетийг харна.

Компонентыг импортлогчийн хувьд гурван хэлбэр нь хоорондоо сольж болохуйц:

| Хэлбэр | Жишээ | Хэзээ |
|---|---|---|
| зөвхөн тэмдэглэгээ | [`Field`](../../reference/navml/widgets/dialog/field/field.md#field) | зөвхөн хүүхэд виджетүүдийг зарлаж, байршуулдаг |
| зөвхөн Python | [`CheckBoxes`](../../reference/navml/widgets/dialog/check_boxes/check_boxes.md#checkboxes) | тэмдэглэгээгээр илүү сайн илэрхийлэх юу ч зарладаггүй |
| хоёулаа | [`Label`](../../reference/navml/widgets/dialog/label/label.md#label), [`Dialog`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialog) | хүүхэд виджеттэй *бөгөөд* зурдаг, эсвэл метод шаарддаг |

## Хоёр хагас

Тэмдэглэгээний хагас:

```nml
from navml.widgets.dialog.control import Control

#: A caption that belongs to the control beside it.
Label(Control):
    #: The caption, with one ``~A~`` run marking the letter that reaches it.
    property text: ""

    #: ``left``, ``center`` or ``right``.
    property align: "left"
```

Гараар бичсэн хагас нь тэмдэглэгээтэй ижил класс болон ижил үндсэн классыг нэрлэдэг, үүсгэсэн классыг хэзээ ч биш:

```python
# label.py
from navkit.screen import Surface
from navml.widgets.dialog.control import Control


class Label(Control):
    """A caption that belongs to the control beside it."""

    def render(self, surface: Surface) -> None:
        surface.draw_text(0, 0, self.text, self.style, self.width)
```

- Гараар бичсэн `__init__` эхлээд `super().__init__(**kwargs)`-ийг дуудна; `id`-тай хүүхэд виджет бүр үүний дараа бий болсон байна.
- Компонентын зарласан шинж чанарууд түлхүүр үгт аргумент болж ирнэ: `Label(text="~N~ame", link=entry)`. Үл мэдэгдэх түлхүүр үг онцгой тохиолдол (exception) үүсгэнэ.
- [`Component.built()`](../../reference/navml/component.md#componentbuilt) нь удамшсан баримтын хүүхэд виджетүүдийг оролцуулан бүх мод бий болсны дараа нэг удаа ажиллана. Бүх хүүхэд виджет шаардлагатай боловч програм шаардлагагүй ажилд үүнийг дахин тодорхойлно уу.
- Тэмдэглэгээний илэрхийллүүдийн уншдаг шинж чанарыг зөвхөн Python-д биш, тэмдэглэгээнд (`property`) зарласан байх ёстой.

## Хавтас ба `__init__.py`

Компонент бүр өөрийн модулийн нэрээр нэрлэгдсэн хавтас авах бөгөөд файлууд тэр нэрийг давтана. Хавтасны `__init__.py` нь классыг дахин экспортлоно:

```python
"""The ``Label`` component."""

from navml.widgets.dialog.label.label import Label

__all__ = ["Label"]
```

Компонентуудын багц өөрийн `__init__.py`-д өөрийгөө нэг удаа бүртгүүлдэг тул түүний тэмдэглэгээ импортлох үед олдоно:

```python
import navml

navml.register(__name__)
```

Компонентуудыг бүлэглэдэг (`navml/widgets/dialog/`, `navml/widgets/menu/`, `navigator/widgets/manager/`). Бүлгийн `__init__.py` нь docstring-ээс өөр юу ч агуулахгүй: нэг компонентыг импортлох нь хөршүүдийг нь импортлох ёсгүй, учир нь баримтыг бүтээх нь түүний ашигладаг компонентуудыг импортолдог.

## Бүтээх

Аливаа `.nml`-ийг засварласны дараа дахин үүсгэнэ үү. Тэмдэглэгээ агуулсан багц бүрийг нэрлэнэ:

```sh
./venv/bin/python -m navml build navkit navml navigator
./venv/bin/python -m navml build --check navkit navml navigator
```

`--check` юу ч бичихгүй бөгөөд үүсгэсэн файл тэмдэглэгээтэйгээ таарахаа больсон үед 1 кодоор гарна. `.pyi` stub нь гараар бичсэн хагасын метод болон импортуудыг мөн хуулдаг тул компонентын `.py`-г (эсвэл түүний миксинүүдийн аль нэгийг) засварлах нь мөн түүнийг хуучруулж болно: үүний дараа ч дахин бүтээнэ үү.

- Үүсгэсэн файл `# navml: generated`-ээр эхэлдэг бөгөөд зөвхөн тэгж эхэлсэн тохиолдолд л дарж бичигдэнэ.
- `*_nml.py` эсвэл `.pyi`-г хэзээ ч гараар засварлаж болохгүй; дараагийн бүтээлт тэдгээрийг солино.
- Зүгээр `python -m navml build` нь зөвхөн суулгасан `navml` багцыг бүтээнэ.

Ижил бүтээлт нь функц хэлбэрээр байдаг: [`navml.build.build()`](../../reference/navml/build.md#build). Энэ нь компонентыг түр зуурын багцад бүтээж, ашиглана:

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

## Компонентоос удамших

Баримт өөр компонентоос аливаа классын нэгэн адил удамшина. Түүний өөрийн хүүхэд виджетүүд үндсэн классынхын дараа бүтээгдэх бөгөөд шинж чанарын мөрүүд нь үндсэн классын зарласан зүйлийг тохируулна:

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

`modal_width: 52` нь үндсэн классын геометрээ холбодог шинж чанарт утга онооно. Оронд нь `width: 52` гэж бичвэл үндсэн классын холболтын дээгүүр утга оноож, онцгой тохиолдол үүсгэнэ.

## Зөвхөн Python компонентууд

Тэмдэглэгээгүй компонент нь компонентын хавтас дахь ердийн класс бөгөөд ижил `__init__.py`-тэй. Аливаа `Widget`-ийн нэгэн адил түлхүүр үгт аргумент авна:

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

## Том классыг миксинүүдэд хуваах

Нэг файлд багтахааргүй том гараар бичсэн хагасыг онцлогоор нь компонентын хавтас дахь [`Mixin`](../../reference/navkit/widget.md#mixin) модулиудад хуваана. Тус бүр зөвхөн метод агуулна; төлөв, `keys` болон `checks` нь класст үлдэнэ.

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

- Үндсэн классуудын дунд миксинүүд эхэнд ирнэ; тэмдэглэгээний үндсэн класс хамгийн сүүлд.
- Миксин `keys`, `checks`, `enables` эсвэл аливаа `reactive`/`computed` зарлаж болохгүй; импортлох үед үүнээс татгалзана.
- Бүх `on_*` метод хаа сайгүйн адил миксинд ч `async def` байна.
- Хэд хэдэн миксины хуваалцдаг туслах функцүүд классын `.py`-д биш, хажуугийн модульд (`helpers.py`) байрлана, эс бөгөөс импортын тойрог үүснэ.
- Хуваагдсан зөвхөн Python класс (`.nml`-гүй) үүсгэсэн `<stem>_surface.pyi` авах бөгөөд түүний миксинүүд түүнийг `TYPE_CHECKING` дор `_Base` болгон импортолно; `navml build` үүнийг бичнэ.
