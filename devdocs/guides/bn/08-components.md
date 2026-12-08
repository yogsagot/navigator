<!-- source: 2211cbe34092 -->
# কম্পোনেন্ট

একটি কম্পোনেন্ট হলো একটি উইজেট ক্লাস, যা মার্কআপে, Python-এ বা দুটিতেই লেখা। এই পাতায় আছে অংশ দুটি কীভাবে মেলে, ফাইলগুলো কোথায় থাকে এবং কীভাবে সেগুলো বিল্ড করতে হয়।

## ফাইলগুলো

`navml/widgets/dialog/label/`-এ দুটি অংশসহ একটি কম্পোনেন্ট আছে:

```text
label/
    __init__.py      re-exports Label
    label.nml        the markup half: declarations and children
    label.py         the hand-written half: painting, methods, handlers
    label_nml.py     generated from label.nml -- never edit
    label.pyi        generated type stub -- never edit
```

`from navml.widgets.dialog.label import Label` মেশানো ক্লাসটি দেয়। ইমপোর্টের সময় জেনারেট করা ক্লাসটি হাতে লেখা ক্লাসের বেস হয়ে যায়, তাই `label.py` মার্কআপের ঘোষণা করা প্রতিটি প্রপার্টি ও চাইল্ড দেখতে পায়।

যে কম্পোনেন্টটি ইমপোর্ট করে, তার কাছে তিনটি রূপই বিনিময়যোগ্য:

| রূপ | উদাহরণ | কখন |
|---|---|---|
| শুধু মার্কআপ | [`Field`](../../reference/navml/widgets/dialog/field/field.md#field) | এটি শুধু ঘোষণা করে ও চাইল্ড বসায় |
| শুধু Python | [`CheckBoxes`](../../reference/navml/widgets/dialog/check_boxes/check_boxes.md#checkboxes) | এটি এমন কিছু ঘোষণা করে না যা মার্কআপ আরও ভালো বলত |
| দুটিই | [`Label`](../../reference/navml/widgets/dialog/label/label.md#label), [`Dialog`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialog) | এর চাইল্ড আছে *এবং* এটি আঁকে, অথবা এর মেথড দরকার |

## দুটি অংশ

মার্কআপ অংশ:

```nml
from navml.widgets.dialog.control import Control

#: A caption that belongs to the control beside it.
Label(Control):
    #: The caption, with one ``~A~`` run marking the letter that reaches it.
    property text: ""

    #: ``left``, ``center`` or ``right``.
    property align: "left"
```

হাতে লেখা অংশ মার্কআপের মতো একই ক্লাস ও একই বেসের নাম দেয়, কখনো জেনারেট করা ক্লাসের নয়:

```python
# label.py
from navkit.screen import Surface
from navml.widgets.dialog.control import Control


class Label(Control):
    """A caption that belongs to the control beside it."""

    def render(self, surface: Surface) -> None:
        surface.draw_text(0, 0, self.text, self.style, self.width)
```

- হাতে লেখা `__init__` প্রথমে `super().__init__(**kwargs)` ডাকে; এর পরে `id` থাকা প্রতিটি চাইল্ড বিদ্যমান থাকে।
- একটি কম্পোনেন্টের ঘোষিত প্রপার্টিগুলো কীওয়ার্ড আর্গুমেন্ট হিসেবে আসে: `Label(text="~N~ame", link=entry)`। অজানা কীওয়ার্ড এরর তোলে।
- [`Component.built()`](../../reference/navml/component.md#componentbuilt) চলে যখন পুরো ট্রি, ডিরাইভ করা ডকুমেন্টের চাইল্ডসহ, তৈরি হয়ে যায়। এমন কাজের জন্য এটি ওভাররাইড করুন যার প্রতিটি চাইল্ড দরকার, কিন্তু অ্যাপ্লিকেশন দরকার নেই।
- মার্কআপের এক্সপ্রেশন যে প্রপার্টি পড়ে, তা মার্কআপে (`property`) ঘোষণা করতে হবে, শুধু Python-এ নয়।

## ডিরেক্টরি ও `__init__.py`

প্রতিটি কম্পোনেন্ট তার মডিউলের নামে একটি ডিরেক্টরি পায়, এবং ফাইলগুলো সেই নাম পুনরাবৃত্তি করে। ডিরেক্টরির `__init__.py` ক্লাসটিকে রি-এক্সপোর্ট করে:

```python
"""The ``Label`` component."""

from navml.widgets.dialog.label.label import Label

__all__ = ["Label"]
```

কম্পোনেন্টের একটি প্যাকেজ নিজের `__init__.py`-তে একবার নিজেকে রেজিস্টার করে, যাতে ইমপোর্টের সময় তার মার্কআপ খুঁজে পাওয়া যায়:

```python
import navml

navml.register(__name__)
```

কম্পোনেন্টগুলো গ্রুপে রাখা হয় (`navml/widgets/dialog/`, `navml/widgets/menu/`, `navigator/widgets/manager/`)। একটি গ্রুপের `__init__.py`-তে একটি ডকস্ট্রিং থাকে, আর কিছু নয়: একটি কম্পোনেন্ট ইমপোর্ট করলে তার প্রতিবেশীরা ইমপোর্ট হওয়া চলবে না, কারণ একটি ডকুমেন্ট বিল্ড করলে সেটি যে কম্পোনেন্টগুলো ব্যবহার করে সেগুলো ইমপোর্ট হয়।

## বিল্ড করা

যেকোনো `.nml` সম্পাদনার পরে আবার জেনারেট করুন। মার্কআপ থাকা প্রতিটি প্যাকেজের নাম দিন:

```sh
./venv/bin/python -m navml build navkit navml navigator
./venv/bin/python -m navml build --check navkit navml navigator
```

`--check` কিছুই লেখে না এবং কোনো জেনারেট করা ফাইল তার মার্কআপের সঙ্গে আর না মিললে 1 দিয়ে বেরিয়ে যায়। `.pyi` স্টাব হাতে লেখা অংশের মেথড ও ইমপোর্টও কপি করে, তাই একটি কম্পোনেন্টের `.py` (বা তার কোনো মিক্সিন) সম্পাদনা করলেও এটি পুরোনো হয়ে যেতে পারে: সেটির পরেও আবার বিল্ড করুন।

- জেনারেট করা ফাইল `# navml: generated` দিয়ে শুরু হয়, এবং শুধু সেই লাইনটি থাকলেই সেটি ওভাররাইট করা হয়।
- `*_nml.py` বা `.pyi` কখনো হাতে সম্পাদনা করবেন না; পরের বিল্ড সেগুলো প্রতিস্থাপন করে।
- শুধু `python -m navml build` কেবল ইনস্টল করা `navml` প্যাকেজটি বিল্ড করে।

একই বিল্ড একটি ফাংশনও, [`navml.build.build()`](../../reference/navml/build.md#build)। এটি একটি অস্থায়ী প্যাকেজে একটি কম্পোনেন্ট বিল্ড করে এবং সেটি ব্যবহার করে:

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

## একটি কম্পোনেন্ট থেকে ডিরাইভ করা

একটি ডকুমেন্ট অন্য একটি কম্পোনেন্ট থেকে যেকোনো ক্লাসের মতোই ডিরাইভ করে। এর নিজের চাইল্ডগুলো বেসের চাইল্ডদের পরে তৈরি হয়, এবং এর প্রপার্টি লাইনগুলো বেসের ঘোষণা করা জিনিস সেট করে:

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

`modal_width: 52` এমন একটি প্রপার্টি অ্যাসাইন করে যা থেকে বেস তার জ্যামিতি বাইন্ড করে। এর বদলে `width: 52` লিখলে বেসের বাইন্ডিংয়ের ওপর মান অ্যাসাইন হতো এবং এরর উঠত।

## শুধু Python-এর কম্পোনেন্ট

মার্কআপ ছাড়া একটি কম্পোনেন্ট হলো একটি কম্পোনেন্ট ডিরেক্টরিতে একটি সাধারণ ক্লাস, একই `__init__.py`-সহ। এটি যেকোনো `Widget`-এর মতোই কীওয়ার্ড আর্গুমেন্ট নেয়:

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

## একটি বড় ক্লাসকে মিক্সিনে ভাগ করা

একটি ফাইলের জন্য খুব বড় হাতে লেখা অংশ ফিচার অনুযায়ী কম্পোনেন্ট ডিরেক্টরিতে [`Mixin`](../../reference/navkit/widget.md#mixin) মডিউলে ভাগ করা হয়। প্রতিটিতে শুধু মেথড থাকে; অবস্থা, `keys` ও `checks` ক্লাসেই থাকে।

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

- বেসগুলোর মধ্যে মিক্সিনগুলো প্রথমে আসে; মার্কআপের বেস আসে সবার শেষে।
- একটি মিক্সিন `keys`, `checks`, `enables` বা কোনো `reactive`/`computed` ঘোষণা করতে পারে না; ইমপোর্টের সময় তা বাতিল হয়।
- প্রতিটি `on_*` মেথড `async def`, মিক্সিনে যেমন, অন্য সব জায়গাতেও তেমন।
- কয়েকটি মিক্সিনের ভাগ করা হেল্পার একটি পাশের মডিউলে (`helpers.py`) যায়, ক্লাসের `.py`-তে নয়, যা একটি ইমপোর্ট চক্র তৈরি করত।
- ভাগ করা শুধু-Python ক্লাস (কোনো `.nml` নেই) একটি জেনারেট করা `<stem>_surface.pyi` পায়, যা তার মিক্সিনগুলো `TYPE_CHECKING`-এর অধীনে `_Base` হিসেবে ইমপোর্ট করে; `navml build` এটি লেখে।
