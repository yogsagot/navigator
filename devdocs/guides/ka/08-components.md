<!-- source: 2211cbe34092 -->
# კომპონენტები

კომპონენტი ერთი ვიჯეტის კლასია, დაწერილი მარკირებით, Python-ით ან ორივეთი. ეს გვერდი აღწერს, როგორ ერგება ნახევრები
ერთმანეთს, სად მიდის ფაილები და როგორ აიწყობა ისინი.

## ფაილები

`navml/widgets/dialog/label/` შეიცავს კომპონენტს ორივე ნახევრით:

```text
label/
    __init__.py      re-exports Label
    label.nml        the markup half: declarations and children
    label.py         the hand-written half: painting, methods, handlers
    label_nml.py     generated from label.nml -- never edit
    label.pyi        generated type stub -- never edit
```

`from navml.widgets.dialog.label import Label` გაერთიანებულ კლასს იძლევა. იმპორტისას გენერირებული კლასი ხელით
დაწერილის საბაზო კლასი ხდება, ამიტომ `label.py` ხედავს ყოველ თვისებასა და შვილს, რომელსაც მარკირება აცხადებს.

სამი ფორმა ურთიერთშენაცვლებადია მისთვის, ვინც კომპონენტს იმპორტს უკეთებს:

| ფორმა | მაგალითი | როდის |
|---|---|---|
| მხოლოდ მარკირება | [`Field`](../../reference/navml/widgets/dialog/field/field.md#field) | იგი მხოლოდ აცხადებს და ათავსებს შვილებს |
| მხოლოდ Python | [`CheckBoxes`](../../reference/navml/widgets/dialog/check_boxes/check_boxes.md#checkboxes) | იგი არაფერს აცხადებს, რასაც მარკირება უკეთ იტყოდა |
| ორივე | [`Label`](../../reference/navml/widgets/dialog/label/label.md#label), [`Dialog`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialog) | მას აქვს შვილები *და* ხატავს, ან მეთოდები სჭირდება |

## ორი ნახევარი

მარკირების ნახევარი:

```nml
from navml.widgets.dialog.control import Control

#: A caption that belongs to the control beside it.
Label(Control):
    #: The caption, with one ``~A~`` run marking the letter that reaches it.
    property text: ""

    #: ``left``, ``center`` or ``right``.
    property align: "left"
```

ხელით დაწერილი ნახევარი იმავე კლასსა და იმავე საბაზო კლასს ასახელებს, რასაც მარკირება, და არასოდეს გენერირებულ
კლასს:

```python
# label.py
from navkit.screen import Surface
from navml.widgets.dialog.control import Control


class Label(Control):
    """A caption that belongs to the control beside it."""

    def render(self, surface: Surface) -> None:
        surface.draw_text(0, 0, self.text, self.style, self.width)
```

- ხელით დაწერილი `__init__` პირველ რიგში იძახებს `super().__init__(**kwargs)`-ს; მის შემდეგ `id`-ის მქონე ყოველი
  შვილი უკვე არსებობს.
- კომპონენტის გამოცხადებული თვისებები საკვანძო არგუმენტებად მოდის: `Label(text="~N~ame", link=entry)`. უცნობი
  საკვანძო არგუმენტი გამონაკლისს აგდებს.
- [`Component.built()`](../../reference/navml/component.md#componentbuilt) სრულდება მას შემდეგ, რაც მთელი ხე,
  წარმოებული დოკუმენტის შვილების ჩათვლით, არსებობს. გადაფარეთ იგი სამუშაოსთვის, რომელსაც ყველა შვილი სჭირდება,
  მაგრამ აპლიკაცია არა.
- თვისება, რომელსაც მარკირების გამოსახულებები კითხულობს, მარკირებაში უნდა იყოს გამოცხადებული (`property`) და არა
  მხოლოდ Python-ში.

## საქაღალდეები და `__init__.py`

ყოველი კომპონენტი იღებს საქაღალდეს, რომელსაც მისი მოდულის სახელი ჰქვია, და ფაილები ამ სახელს იმეორებს. საქაღალდის
`__init__.py` კლასს ხელახლა ექსპორტს უკეთებს:

```python
"""The ``Label`` component."""

from navml.widgets.dialog.label.label import Label

__all__ = ["Label"]
```

კომპონენტების პაკეტი თავს ერთხელ არეგისტრირებს, საკუთარ `__init__.py`-ში, რათა მისი მარკირება იმპორტისას
მოიძებნოს:

```python
import navml

navml.register(__name__)
```

კომპონენტები დაჯგუფებულია (`navml/widgets/dialog/`, `navml/widgets/menu/`, `navigator/widgets/manager/`). ჯგუფის
`__init__.py` შეიცავს docstring-ს და მეტს არაფერს: ერთი კომპონენტის იმპორტმა მისი მეზობლების იმპორტი არ უნდა
გამოიწვიოს, რადგან დოკუმენტის აწყობა იმ კომპონენტების იმპორტს აკეთებს, რომლებსაც ის იყენებს.

## აწყობა

ნებისმიერი `.nml`-ის რედაქტირების შემდეგ ხელახლა გაუშვით გენერაცია. დაასახელეთ ყოველი პაკეტი, რომელიც მარკირებას
შეიცავს:

```sh
./venv/bin/python -m navml build navkit navml navigator
./venv/bin/python -m navml build --check navkit navml navigator
```

`--check` არაფერს წერს და 1-ით სრულდება, როცა გენერირებული ფაილი თავის მარკირებას აღარ შეესაბამება. სტაბი `.pyi`
ხელით დაწერილი ნახევრის მეთოდებსა და იმპორტებსაც აკოპირებს, ამიტომ კომპონენტის `.py`-ის (ან მისი რომელიმე
მიქსინის) რედაქტირებამაც შეიძლება გააძველოს იგი: ამის შემდეგაც ხელახლა ააწყვეთ.

- გენერირებული ფაილი იწყება `# navml: generated`-ით და გადაიწერება მხოლოდ მაშინ, თუ ასე იწყება.
- `*_nml.py`-სა და `.pyi`-ს ხელით არასოდეს შეცვალოთ; შემდეგი აწყობა მათ ჩაანაცვლებს.
- შიშველი `python -m navml build` მხოლოდ დაინსტალირებულ პაკეტ `navml`-ს აწყობს.

იგივე აწყობა ფუნქციაცაა, [`navml.build.build()`](../../reference/navml/build.md#build). ეს კოდი კომპონენტს
დროებით პაკეტში აწყობს და იყენებს:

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

## კომპონენტიდან მემკვიდრეობა

დოკუმენტი სხვა კომპონენტიდან ისევე მემკვიდრეობს, როგორც ნებისმიერი კლასი. მისი საკუთარი შვილები საბაზოს შვილების
შემდეგ აიგება, ხოლო მისი თვისების სტრიქონები აყენებს იმას, რასაც საბაზო კლასი აცხადებს:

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

`modal_width: 52` ანიჭებს თვისებას, საიდანაც საბაზო კლასი თავის გეომეტრიას მიაბამს. მის ნაცვლად `width: 52`-ის
დაწერა საბაზო კლასის მიბმაზე მინიჭება იქნებოდა და გამონაკლისს ააგდებდა.

## მხოლოდ Python-ის კომპონენტები

კომპონენტი მარკირების გარეშე ჩვეულებრივი კლასია კომპონენტის საქაღალდეში, იმავე `__init__.py`-ით. იგი საკვანძო
არგუმენტებს ისევე იღებს, როგორც ნებისმიერი `Widget`:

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

## დიდი კლასის მიქსინებად დაყოფა

ხელით დაწერილი ნახევარი, რომელიც ერთი ფაილისთვის ზედმეტად დიდია, ფუნქციების მიხედვით იყოფა
[`Mixin`](../../reference/navkit/widget.md#mixin) მოდულებად კომპონენტის საქაღალდეში. თითოეული მხოლოდ მეთოდებს
შეიცავს; მდგომარეობა, `keys` და `checks` კლასში რჩება.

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

- მიქსინები საბაზო კლასებში პირველები მოდის; მარკირების საბაზო კლასი ბოლოა.
- მიქსინს არ შეუძლია გამოაცხადოს `keys`, `checks`, `enables` ან რაიმე `reactive`/`computed`; ეს იმპორტისას
  უარყოფილია.
- ყოველი `on_*` მეთოდი არის `async def`, მიქსინშიც, როგორც ყველგან.
- დამხმარე ფუნქციები, რომლებსაც რამდენიმე მიქსინი იზიარებს, მეზობელ მოდულში მიდის (`helpers.py`) და არა კლასის
  `.py`-ში, რაც იმპორტის ციკლი იქნებოდა.
- დაყოფილი, მხოლოდ Python-ის კლასი (`.nml`-ის გარეშე) იღებს გენერირებულ `<stem>_surface.pyi`-ს, რომელსაც მისი
  მიქსინები `TYPE_CHECKING`-ის ქვეშ `_Base`-ად იმპორტირებენ; მას `navml build` წერს.
