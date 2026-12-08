<!-- source: 2211cbe34092 -->
# Vijenzi

Kijenzi ni darasa moja la wijeti, lililoandikwa kwa markup, kwa Python, au kwa vyote viwili. Ukurasa huu unaeleza jinsi nusu hizo zinavyoshikamana, faili zinakwenda wapi na jinsi ya kuzijenga.

## Faili

`navml/widgets/dialog/label/` hushikilia kijenzi chenye nusu zote mbili:

```text
label/
    __init__.py      re-exports Label
    label.nml        the markup half: declarations and children
    label.py         the hand-written half: painting, methods, handlers
    label_nml.py     generated from label.nml -- never edit
    label.pyi        generated type stub -- never edit
```

`from navml.widgets.dialog.label import Label` hutoa darasa lililounganishwa. Wakati wa uingizaji, darasa lililozalishwa huwa darasa msingi la lile lililoandikwa kwa mkono, kwa hiyo `label.py` huona kila sifa na kila mtoto ambao markup hutangaza.

Maumbo matatu yanabadilishana kwa yeyote anayeingiza kijenzi:

| Umbo | Mfano | Lini |
|---|---|---|
| markup pekee | [`Field`](../../reference/navml/widgets/dialog/field/field.md#field) | hutangaza na kuweka watoto tu |
| Python pekee | [`CheckBoxes`](../../reference/navml/widgets/dialog/check_boxes/check_boxes.md#checkboxes) | haitangazi chochote ambacho markup ingesema vizuri zaidi |
| vyote viwili | [`Label`](../../reference/navml/widgets/dialog/label/label.md#label), [`Dialog`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialog) | kina watoto *na* huchora, au kinahitaji mbinu |

## Nusu mbili

Nusu ya markup:

```nml
from navml.widgets.dialog.control import Control

#: A caption that belongs to the control beside it.
Label(Control):
    #: The caption, with one ``~A~`` run marking the letter that reaches it.
    property text: ""

    #: ``left``, ``center`` or ``right``.
    property align: "left"
```

Nusu iliyoandikwa kwa mkono hutaja darasa lile lile na darasa msingi lile lile kama markup, kamwe si darasa lililozalishwa:

```python
# label.py
from navkit.screen import Surface
from navml.widgets.dialog.control import Control


class Label(Control):
    """A caption that belongs to the control beside it."""

    def render(self, surface: Surface) -> None:
        surface.draw_text(0, 0, self.text, self.style, self.width)
```

- `__init__` iliyoandikwa kwa mkono huita `super().__init__(**kwargs)` kwanza; kila mtoto mwenye `id` yupo baada yake.
- Sifa zilizotangazwa za kijenzi hufika kama hoja za maneno muhimu (keyword arguments): `Label(text="~N~ame", link=entry)`. Hoja isiyojulikana hutupa hitilafu.
- [`Component.built()`](../../reference/navml/component.md#componentbuilt) huendeshwa mara mti mzima, pamoja na watoto wa hati inayorithi, unapokuwepo. Ibatilishe kwa kazi inayohitaji kila mtoto lakini si programu.
- Sifa ambayo semi za markup husoma lazima itangazwe katika markup (`property`), si katika Python pekee.

## Folda na `__init__.py`

Kila kijenzi hupata folda yenye jina la moduli yake, na faili hurudia jina hilo. `__init__.py` ya folda hiyo huhamisha darasa nje tena (re-export):

```python
"""The ``Label`` component."""

from navml.widgets.dialog.label.label import Label

__all__ = ["Label"]
```

Kifurushi cha vijenzi hujisajili mara moja, katika `__init__.py` yake yenyewe, ili markup yake ipatikane wakati wa uingizaji:

```python
import navml

navml.register(__name__)
```

Vijenzi hupangwa katika makundi (`navml/widgets/dialog/`, `navml/widgets/menu/`, `navigator/widgets/manager/`). `__init__.py` ya kundi hushikilia docstring na si kingine: kuingiza kijenzi kimoja hakupaswi kuingiza majirani zake, kwa sababu kujenga hati huingiza vijenzi inavyotumia.

## Kujenga

Baada ya kuhariri `.nml` yoyote, zalisha upya. Taja kila kifurushi kinachoshikilia markup:

```sh
./venv/bin/python -m navml build navkit navml navigator
./venv/bin/python -m navml build --check navkit navml navigator
```

`--check` haiandiki chochote na hutoka na 1 wakati faili iliyozalishwa hailingani tena na markup yake. Stub ya `.pyi` pia hunakili mbinu na uingizaji wa nusu iliyoandikwa kwa mkono, kwa hiyo kuhariri `.py` ya kijenzi (au mojawapo ya mixin zake) kunaweza kuifanya ipitwe na wakati pia: jenga upya baada ya hilo vilevile.

- Faili iliyozalishwa huanza kwa `# navml: generated` na huandikwa juu yake tu ikiwa inaanza hivyo.
- Kamwe usihariri `*_nml.py` au `.pyi` kwa mkono; ujenzi unaofuata huzibadilisha.
- `python -m navml build` pekee hujenga kifurushi cha `navml` kilichosakinishwa tu.

Ujenzi huo huo ni kitendakazi, [`navml.build.build()`](../../reference/navml/build.md#build). Hiki hujenga kijenzi katika kifurushi cha muda na kukitumia:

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

## Kurithi kutoka kwa kijenzi

Hati hurithi kutoka kwa kijenzi kingine kama darasa lolote. Watoto wake wenyewe hujengwa baada ya wale wa darasa msingi, na mistari yake ya sifa huweka kile ambacho darasa msingi hutangaza:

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

`modal_width: 52` hugawa sifa ambayo darasa msingi hufunga jiometri yake kutoka kwayo. Kuandika `width: 52` badala yake kungegawa juu ya ufungaji wa darasa msingi na kutupa hitilafu.

## Vijenzi vya Python pekee

Kijenzi kisicho na markup ni darasa la kawaida katika folda ya kijenzi, chenye `__init__.py` ile ile. Huchukua hoja za maneno muhimu kama `Widget` yoyote:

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

## Kugawa darasa kubwa katika mixin

Nusu iliyoandikwa kwa mkono iliyo kubwa mno kwa faili moja hugawanywa kwa vipengele katika moduli za [`Mixin`](../../reference/navkit/widget.md#mixin) ndani ya folda ya kijenzi. Kila moja hushikilia mbinu pekee; hali, `keys` na `checks` hubaki katika darasa.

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

- Mixin huja kwanza katika madarasa msingi; darasa msingi la markup huja mwisho.
- Mixin haiwezi kutangaza `keys`, `checks`, `enables` wala `reactive`/`computed` yoyote; hilo hukataliwa wakati wa uingizaji.
- Kila mbinu ya `on_*` ni `async def`, katika mixin kama mahali pengine popote.
- Visaidizi ambavyo mixin kadhaa hushiriki huwekwa katika moduli jirani (`helpers.py`), si katika `.py` ya darasa, jambo ambalo lingekuwa mzunguko wa uingizaji.
- Darasa la Python pekee lililogawanywa (bila `.nml`) hupata `<stem>_surface.pyi` iliyozalishwa ambayo mixin zake huiingiza kama `_Base` chini ya `TYPE_CHECKING`; `navml build` huiandika.
