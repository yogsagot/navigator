<!-- source: 2211cbe34092 -->
# مؤلفه‌ها

یک مؤلفه یک کلاس ویجت است که با نشانه‌گذاری، با Python یا با هر دو نوشته شده است. این صفحه نشان می‌دهد این دو نیمه چگونه با هم جفت می‌شوند، فایل‌ها کجا قرار می‌گیرند و چگونه ساخته می‌شوند.

## فایل‌ها

`navml/widgets/dialog/label/` مؤلفه‌ای با هر دو نیمه را در خود دارد:

```text
label/
    __init__.py      re-exports Label
    label.nml        the markup half: declarations and children
    label.py         the hand-written half: painting, methods, handlers
    label_nml.py     generated from label.nml -- never edit
    label.pyi        generated type stub -- never edit
```

`from navml.widgets.dialog.label import Label` کلاس ادغام‌شده را می‌دهد. هنگام import، کلاسِ تولیدشده کلاس پایهٔ کلاسِ دست‌نویس می‌شود، پس `label.py` همهٔ ویژگی‌ها و فرزندانی را که نشانه‌گذاری اعلام می‌کند می‌بیند.

برای کسی که مؤلفه را وارد می‌کند، این سه شکل جایگزین یکدیگرند:

| شکل | نمونه | چه زمانی |
|---|---|---|
| تنها نشانه‌گذاری | [`Field`](../../reference/navml/widgets/dialog/field/field.md#field) | تنها فرزندانی را اعلام می‌کند و جای می‌دهد |
| تنها Python | [`CheckBoxes`](../../reference/navml/widgets/dialog/check_boxes/check_boxes.md#checkboxes) | چیزی اعلام نمی‌کند که نشانه‌گذاری بهتر بگوید |
| هر دو | [`Label`](../../reference/navml/widgets/dialog/label/label.md#label)، [`Dialog`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialog) | فرزندانی دارد *و* رسم می‌کند، یا به متدها نیاز دارد |

## دو نیمه

نیمهٔ نشانه‌گذاری:

```nml
from navml.widgets.dialog.control import Control

#: A caption that belongs to the control beside it.
Label(Control):
    #: The caption, with one ``~A~`` run marking the letter that reaches it.
    property text: ""

    #: ``left``, ``center`` or ``right``.
    property align: "left"
```

نیمهٔ دست‌نویس همان کلاس و همان کلاس پایهٔ نشانه‌گذاری را نام می‌برد، هرگز کلاسِ تولیدشده را:

```python
# label.py
from navkit.screen import Surface
from navml.widgets.dialog.control import Control


class Label(Control):
    """A caption that belongs to the control beside it."""

    def render(self, surface: Surface) -> None:
        surface.draw_text(0, 0, self.text, self.style, self.width)
```

- یک `__init__` دست‌نویس ابتدا `super().__init__(**kwargs)` را فرا می‌خواند؛ پس از آن هر فرزندی که `id` دارد وجود دارد.
- ویژگی‌های اعلام‌شدهٔ یک مؤلفه به‌صورت آرگومان‌های کلیدی (keyword) می‌رسند: `Label(text="~N~ame", link=entry)`. یک آرگومان کلیدی ناشناخته استثنا پرتاب می‌کند.
- [`Component.built()`](../../reference/navml/component.md#componentbuilt) زمانی اجرا می‌شود که کل درخت، از جمله فرزندانِ یک سندِ مشتق‌شده، وجود داشته باشد. آن را برای کاری بازنویسی کنید که به همهٔ فرزندان نیاز دارد اما به برنامه نه.
- ویژگی‌ای که عبارت‌های نشانه‌گذاری آن را می‌خوانند باید در نشانه‌گذاری (`property`) اعلام شود، نه تنها در Python.

## پوشه‌ها و `__init__.py`

هر مؤلفه پوشه‌ای به نام ماژولش می‌گیرد و فایل‌ها همان نام را تکرار می‌کنند. `__init__.py` پوشه کلاس را دوباره صادر (re-export) می‌کند:

```python
"""The ``Label`` component."""

from navml.widgets.dialog.label.label import Label

__all__ = ["Label"]
```

یک بستهٔ مؤلفه‌ها یک بار، در `__init__.py` خودش، خود را ثبت می‌کند تا نشانه‌گذاری‌اش هنگام import پیدا شود:

```python
import navml

navml.register(__name__)
```

مؤلفه‌ها گروه‌بندی می‌شوند (`navml/widgets/dialog/`، `navml/widgets/menu/`، `navigator/widgets/manager/`). `__init__.py` یک گروه تنها یک docstring دارد و هیچ چیز دیگر: وارد کردن یک مؤلفه نباید همسایگانش را وارد کند، چون ساختن یک سند مؤلفه‌هایی را که به کار می‌برد وارد می‌کند.

## ساخت

پس از ویرایش هر `.nml`، دوباره تولید کنید. هر بسته‌ای را که نشانه‌گذاری دارد نام ببرید:

```sh
./venv/bin/python -m navml build navkit navml navigator
./venv/bin/python -m navml build --check navkit navml navigator
```

`--check` چیزی نمی‌نویسد و وقتی فایلی تولیدشده دیگر با نشانه‌گذاری‌اش جور نیست با کد 1 خارج می‌شود. فایل `.pyi` متدها و importهای نیمهٔ دست‌نویس را نیز کپی می‌کند، پس ویرایش `.py` یک مؤلفه (یا یکی از میکسین‌های (mixin) آن) نیز می‌تواند آن را کهنه کند: پس از آن هم دوباره بسازید.

- یک فایل تولیدشده با `# navml: generated` آغاز می‌شود و تنها در این صورت بازنویسی می‌شود.
- هرگز `*_nml.py` یا `.pyi` را دستی ویرایش نکنید؛ ساخت بعدی جایشان را می‌گیرد.
- `python -m navml build` بدون آرگومان تنها بستهٔ نصب‌شدهٔ `navml` را می‌سازد.

همین ساخت یک تابع نیز هست، [`navml.build.build()`](../../reference/navml/build.md#build). این نمونه مؤلفه‌ای را در یک بستهٔ موقت می‌سازد و از آن استفاده می‌کند:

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

## مشتق کردن از یک مؤلفه

یک سند مانند هر کلاسی از مؤلفه‌ای دیگر مشتق می‌شود. فرزندانِ خودش پس از فرزندانِ کلاس پایه ساخته می‌شوند و سطرهای ویژگی‌اش آنچه را کلاس پایه اعلام کرده مقدار می‌دهند:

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

`modal_width: 52` به ویژگی‌ای مقدار می‌دهد که کلاس پایه هندسه‌اش را از آن پیوند می‌دهد. نوشتن `width: 52` به جای آن، روی پیوندِ کلاس پایه مقدار می‌دهد و استثنا پرتاب می‌کند.

## مؤلفه‌های تنها Python

مؤلفه‌ای بدون نشانه‌گذاری کلاسی معمولی در یک پوشهٔ مؤلفه است، با همان `__init__.py`. مانند هر `Widget` آرگومان‌های کلیدی می‌گیرد:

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

## تقسیم یک کلاس بزرگ به میکسین‌ها

نیمهٔ دست‌نویسی که برای یک فایل بیش از حد بزرگ است، بر اساس قابلیت به ماژول‌های [`Mixin`](../../reference/navkit/widget.md#mixin) در پوشهٔ مؤلفه تقسیم می‌شود. هر کدام تنها متد دارند؛ حالت، `keys` و `checks` در کلاس می‌مانند.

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

- میکسین‌ها در فهرست کلاس‌های پایه اول می‌آیند؛ کلاس پایهٔ نشانه‌گذاری آخر می‌آید.
- یک میکسین نمی‌تواند `keys`، `checks`، `enables` یا هیچ `reactive`/`computed`ی اعلام کند؛ این هنگام import رد می‌شود.
- هر متد `on_*` همان `async def` است، در میکسین مانند هر جای دیگر.
- کمک‌تابع‌هایی که چند میکسین مشترکاً به کار می‌برند در یک ماژول هم‌جوار (`helpers.py`) قرار می‌گیرند، نه در `.py` کلاس، که به یک چرخهٔ import می‌انجامد.
- یک کلاسِ تنها Python که تقسیم شده (بدون `.nml`) یک `<stem>_surface.pyi` تولیدشده می‌گیرد که میکسین‌هایش آن را زیر `TYPE_CHECKING` به‌صورت `_Base` وارد می‌کنند؛ `navml build` آن را می‌نویسد.
