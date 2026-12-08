<!-- source: 2211cbe34092 -->
# Komponensek

A komponens egyetlen widgetosztály, jelölésben, Pythonban vagy mindkettőben megírva. Ez az oldal arról szól, hogyan
illeszkednek össze a felek, hová kerülnek a fájlok, és hogyan kell őket buildelni.

## A fájlok

A `navml/widgets/dialog/label/` egy mindkét féllel rendelkező komponenst tartalmaz:

```text
label/
    __init__.py      re-exports Label
    label.nml        the markup half: declarations and children
    label.py         the hand-written half: painting, methods, handlers
    label_nml.py     generated from label.nml -- never edit
    label.pyi        generated type stub -- never edit
```

A `from navml.widgets.dialog.label import Label` az egyesített osztályt adja. Importáláskor a generált osztály lesz a
kézzel írt osztály alaposztálya, így a `label.py` lát minden tulajdonságot és gyermeket, amelyet a jelölés deklarál.

A három alak felcserélhető annak szemében, aki a komponenst importálja:

| Alak | Példa | Mikor |
|---|---|---|
| csak jelölés | [`Field`](../../reference/navml/widgets/dialog/field/field.md#field) | csak deklarál és gyermekeket helyez el |
| csak Python | [`CheckBoxes`](../../reference/navml/widgets/dialog/check_boxes/check_boxes.md#checkboxes) | semmit sem deklarál, amit a jelölés jobban kifejezne |
| mindkettő | [`Label`](../../reference/navml/widgets/dialog/label/label.md#label), [`Dialog`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialog) | gyermekei *és* rajzolása is van, vagy metódusokra van szüksége |

## A két fél

A jelölő fél:

```nml
from navml.widgets.dialog.control import Control

#: A caption that belongs to the control beside it.
Label(Control):
    #: The caption, with one ``~A~`` run marking the letter that reaches it.
    property text: ""

    #: ``left``, ``center`` or ``right``.
    property align: "left"
```

A kézzel írt fél ugyanazt az osztályt és ugyanazt az alaposztályt nevezi meg, mint a jelölés, soha nem a generált
osztályt:

```python
# label.py
from navkit.screen import Surface
from navml.widgets.dialog.control import Control


class Label(Control):
    """A caption that belongs to the control beside it."""

    def render(self, surface: Surface) -> None:
        surface.draw_text(0, 0, self.text, self.style, self.width)
```

- A kézzel írt `__init__` először a `super().__init__(**kwargs)` hívást végzi; utána minden `id` értékkel rendelkező
  gyermek létezik.
- A komponens deklarált tulajdonságai kulcsszavas argumentumként érkeznek: `Label(text="~N~ame", link=entry)`. Az
  ismeretlen kulcsszó kivételt dob.
- A [`Component.built()`](../../reference/navml/component.md#componentbuilt) akkor fut le, amikor az egész fa létezik,
  a származtatott dokumentum gyermekeit is beleértve. Írja felül olyan munkához, amelyhez minden gyermek kell, de
  alkalmazás nem.
- Azt a tulajdonságot, amelyet a jelölés kifejezései olvasnak, a jelölésben kell deklarálni (`property`), nem csak
  Pythonban.

## Könyvtárak és az `__init__.py`

Minden komponens saját könyvtárat kap, amely a moduljáról kapja a nevét, és a fájlok ezt a nevet ismétlik. A könyvtár
`__init__.py` fájlja újraexportálja az osztályt:

```python
"""The ``Label`` component."""

from navml.widgets.dialog.label.label import Label

__all__ = ["Label"]
```

A komponensek csomagja egyszer regisztrálja magát, a saját `__init__.py` fájljában, így a jelölése importáláskor
megtalálható:

```python
import navml

navml.register(__name__)
```

A komponensek csoportokba rendeződnek (`navml/widgets/dialog/`, `navml/widgets/menu/`, `navigator/widgets/manager/`).
Egy csoport `__init__.py` fájlja egy docstringet tartalmaz, és semmi mást: egy komponens importálása nem importálhatja
a szomszédait, mert egy dokumentum buildelése importálja az általa használt komponenseket.

## Buildelés

Bármely `.nml` szerkesztése után generáljon újra. Nevezzen meg minden csomagot, amely jelölést tartalmaz:

```sh
./venv/bin/python -m navml build navkit navml navigator
./venv/bin/python -m navml build --check navkit navml navigator
```

A `--check` semmit sem ír, és 1-es kóddal lép ki, ha egy generált fájl már nem egyezik a jelölésével. A `.pyi` stub a
kézzel írt fél metódusait és importjait is átmásolja, így egy komponens `.py` fájljának (vagy valamelyik mixinjének)
szerkesztése is elavulttá teheti: ezután is buildeljen újra.

- A generált fájl `# navml: generated` sorral kezdődik, és csak akkor íródik felül, ha így kezdődik.
- Soha ne szerkessze kézzel a `*_nml.py` vagy a `.pyi` fájlokat; a következő build lecseréli őket.
- A puszta `python -m navml build` csak a telepített `navml` csomagot buildeli.

Ugyanez a build függvényként is elérhető: [`navml.build.build()`](../../reference/navml/build.md#build). Az alábbi kód
egy eldobható csomagban buildel egy komponenst, és használja:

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

## Származtatás egy komponensből

Egy dokumentum ugyanúgy származhat egy másik komponensből, mint bármely osztály. A saját gyermekei az alaposztály
gyermekei után épülnek fel, és a tulajdonságsorai azt állítják be, amit az alaposztály deklarál:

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

A `modal_width: 52` egy olyan tulajdonságot állít be, amelyből az alaposztály a geometriáját köti. Ha helyette
`width: 52` sort írna, az felülírná az alaposztály kötését, és kivételt dobna.

## Csak Pythonban írt komponensek

A jelölés nélküli komponens egy közönséges osztály egy komponenskönyvtárban, ugyanolyan `__init__.py` fájllal.
Ugyanúgy kulcsszavas argumentumokat fogad, mint bármely `Widget`:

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

## Egy nagy osztály felbontása mixinekre

Az egy fájlhoz túl nagy kézzel írt felet funkciók szerint [`Mixin`](../../reference/navkit/widget.md#mixin)
modulokra kell bontani a komponens könyvtárában. Mindegyik csak metódusokat tartalmaz; az állapot, a `keys` és a
`checks` az osztályban marad.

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

- A mixinek állnak elöl az alaposztályok között; a jelölés alaposztálya az utolsó.
- Egy mixin nem deklarálhat `keys`, `checks`, `enables` attribútumot, sem `reactive`/`computed` értéket; ezt az
  importálás elutasítja.
- Minden `on_*` metódus `async def`, mixinben is, mint bárhol máshol.
- A több mixin által közösen használt segédfüggvények egy testvérmodulba (`helpers.py`) kerülnek, nem az osztály
  `.py` fájljába, mert az importkört okozna.
- Egy felbontott, csak Pythonban írt osztály (`.nml` nélkül) kap egy generált `<stem>_surface.pyi` fájlt, amelyet a
  mixinjei `_Base` néven importálnak `TYPE_CHECKING` alatt; ezt a `navml build` írja.
