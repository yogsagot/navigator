<!-- source: 2211cbe34092 -->
# Բաղադրիչներ

Բաղադրիչը մեկ վիջեթի դաս է՝ գրված նշագրմամբ, Python-ով կամ երկուսով։ Այս էջը բացատրում է, թե ինչպես են կեսերը համադրվում, որտեղ են դրվում ֆայլերը և ինչպես կառուցել դրանք։

## Ֆայլերը

`navml/widgets/dialog/label/` թղթապանակը պարունակում է երկու կեսով բաղադրիչ.

```text
label/
    __init__.py      re-exports Label
    label.nml        the markup half: declarations and children
    label.py         the hand-written half: painting, methods, handlers
    label_nml.py     generated from label.nml -- never edit
    label.pyi        generated type stub -- never edit
```

`from navml.widgets.dialog.label import Label` տողը տալիս է միաձուլված դասը։ Ներմուծման ժամանակ գեներացված դասը դառնում է ձեռքով գրված դասի բազային դասը, ուստի `label.py` ֆայլը տեսնում է յուրաքանչյուր հատկություն և երեխա, որը հայտարարում է նշագրումը։

Երեք ձևերը փոխարինելի են նրա համար, ով ներմուծում է բաղադրիչը.

| Ձև | Օրինակ | Երբ |
|---|---|---|
| միայն նշագրում | [`Field`](../../reference/navml/widgets/dialog/field/field.md#field) | այն միայն հայտարարում և տեղադրում է երեխաներ |
| միայն Python | [`CheckBoxes`](../../reference/navml/widgets/dialog/check_boxes/check_boxes.md#checkboxes) | այն չի հայտարարում ոչինչ, որը նշագրումն ավելի լավ կասեր |
| երկուսն էլ | [`Label`](../../reference/navml/widgets/dialog/label/label.md#label), [`Dialog`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialog) | այն ունի երեխաներ *և* նկարում է, կամ մեթոդների կարիք ունի |

## Երկու կեսերը

Նշագրման կեսը.

```nml
from navml.widgets.dialog.control import Control

#: A caption that belongs to the control beside it.
Label(Control):
    #: The caption, with one ``~A~`` run marking the letter that reaches it.
    property text: ""

    #: ``left``, ``center`` or ``right``.
    property align: "left"
```

Ձեռքով գրված կեսն անվանում է նույն դասը և նույն բազային դասը, ինչ նշագրումը, երբեք՝ գեներացված դասը.

```python
# label.py
from navkit.screen import Surface
from navml.widgets.dialog.control import Control


class Label(Control):
    """A caption that belongs to the control beside it."""

    def render(self, surface: Surface) -> None:
        surface.draw_text(0, 0, self.text, self.style, self.width)
```

- Ձեռքով գրված `__init__` մեթոդը նախ կանչում է `super().__init__(**kwargs)`. դրանից հետո `id` ունեցող յուրաքանչյուր երեխա արդեն գոյություն ունի։
- Բաղադրիչի հայտարարված հատկությունները ստացվում են որպես անվանված արգումենտներ. `Label(text="~N~ame", link=entry)`։ Անհայտ անվանված արգումենտը բացառություն է նետում։
- [`Component.built()`](../../reference/navml/component.md#componentbuilt) մեթոդը կատարվում է, երբ ամբողջ ծառը, ներառյալ ժառանգող փաստաթղթի երեխաները, արդեն գոյություն ունի։ Վերասահմանեք այն այն աշխատանքի համար, որին պետք են բոլոր երեխաները, բայց ոչ հավելվածը։
- Հատկությունը, որը կարդում են նշագրման արտահայտությունները, պետք է հայտարարված լինի նշագրման մեջ (`property`), ոչ միայն Python-ում։

## Թղթապանակներ և `__init__.py`

Յուրաքանչյուր բաղադրիչ ստանում է իր մոդուլի անունով թղթապանակ, և ֆայլերը կրկնում են այդ անունը։ Թղթապանակի `__init__.py` ֆայլը վերաարտահանում (re-export) է դասը.

```python
"""The ``Label`` component."""

from navml.widgets.dialog.label.label import Label

__all__ = ["Label"]
```

Բաղադրիչների փաթեթը գրանցվում է մեկ անգամ՝ իր սեփական `__init__.py` ֆայլում, որպեսզի նրա նշագրումը գտնվի ներմուծման ժամանակ.

```python
import navml

navml.register(__name__)
```

Բաղադրիչները խմբավորված են (`navml/widgets/dialog/`, `navml/widgets/menu/`, `navigator/widgets/manager/`)։ Խմբի `__init__.py` ֆայլը պարունակում է docstring և ուրիշ ոչինչ. մեկ բաղադրիչ ներմուծելը չպետք է ներմուծի նրա հարևաններին, քանի որ փաստաթղթի կառուցումը ներմուծում է այն բաղադրիչները, որոնք նա օգտագործում է։

## Կառուցում

Ցանկացած `.nml` ֆայլ խմբագրելուց հետո վերագեներացրեք։ Նշեք նշագրում պարունակող յուրաքանչյուր փաթեթ.

```sh
./venv/bin/python -m navml build navkit navml navigator
./venv/bin/python -m navml build --check navkit navml navigator
```

`--check` տարբերակը ոչինչ չի գրում և ավարտվում է 1 կոդով, երբ գեներացված ֆայլն այլևս չի համապատասխանում իր նշագրմանը։ `.pyi` ստաբը (stub) նաև պատճենում է ձեռքով գրված կեսի մեթոդներն ու ներմուծումները, ուստի բաղադրիչի `.py` ֆայլը (կամ նրա mixin դասերից մեկը) խմբագրելը նույնպես կարող է այն հնեցնել. դրանից հետո նույնպես վերակառուցեք։

- Գեներացված ֆայլը սկսվում է `# navml: generated` տողով և վերագրանցվում է միայն այն դեպքում, եթե այդպես է սկսվում։
- Երբեք ձեռքով մի խմբագրեք `*_nml.py` կամ `.pyi` ֆայլերը. հաջորդ կառուցումը դրանք փոխարինում է։
- Պարզ `python -m navml build` հրամանը կառուցում է միայն տեղադրված `navml` փաթեթը։

Նույն կառուցումը հասանելի է որպես ֆունկցիա՝ [`navml.build.build()`](../../reference/navml/build.md#build)։ Այս օրինակը կառուցում է բաղադրիչ ժամանակավոր փաթեթում և օգտագործում այն.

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

## Բաղադրիչից ժառանգում

Փաստաթուղթը ժառանգում է մեկ այլ բաղադրիչից, ինչպես ցանկացած դասից։ Նրա սեփական երեխաները կառուցվում են բազային դասի երեխաներից հետո, և նրա հատկությունների տողերը սահմանում են այն, ինչ հայտարարում է բազային դասը.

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

`modal_width: 52` տողը վերագրում է հատկություն, որից բազային դասը կապում է իր երկրաչափությունը։ Դրա փոխարեն `width: 52` գրելը կվերագրեր բազային դասի կապման վրա և բացառություն կնետեր։

## Միայն Python-ով բաղադրիչներ

Առանց նշագրման բաղադրիչը սովորական դաս է բաղադրիչի թղթապանակում՝ նույն `__init__.py` ֆայլով։ Այն ընդունում է անվանված արգումենտներ այնպես, ինչպես ցանկացած `Widget` դաս.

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

## Մեծ դասի բաժանումը mixin դասերի

Ձեռքով գրված կեսը, որը չափազանց մեծ է մեկ ֆայլի համար, ըստ հնարավորությունների բաժանվում է [`Mixin`](../../reference/navkit/widget.md#mixin) մոդուլների՝ բաղադրիչի թղթապանակում։ Յուրաքանչյուրը պարունակում է միայն մեթոդներ. վիճակը, `keys` և `checks` ատրիբուտները մնում են դասում։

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

- Բազային դասերի ցուցակում mixin դասերը առաջինն են, իսկ նշագրման բազային դասը՝ վերջինը։
- Mixin դասը չի կարող հայտարարել `keys`, `checks`, `enables` կամ որևէ `reactive`/`computed`. դա մերժվում է ներմուծման ժամանակ։
- Յուրաքանչյուր `on_*` մեթոդ `async def` է՝ mixin դասում, ինչպես և ամենուր։
- Մի քանի mixin դասերի ընդհանուր օգնական ֆունկցիաները դրվում են հարևան մոդուլում (`helpers.py`), ոչ թե դասի `.py` ֆայլում, ինչը կառաջացներ ներմուծման ցիկլ։
- Բաժանված միայն Python-ով դասը (առանց `.nml` ֆայլի) ստանում է գեներացված `<stem>_surface.pyi` ֆայլ, որը նրա mixin դասերը ներմուծում են որպես `_Base`՝ `TYPE_CHECKING` պայմանի ներքո. այն գրում է `navml build` հրամանը։
