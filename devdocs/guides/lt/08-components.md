<!-- source: 2211cbe34092 -->
# Komponentai

Komponentas yra viena valdiklio klasė, parašyta žymėjimo kalba, Python arba abiem. Šiame puslapyje aprašoma, kaip
pusės dera tarpusavyje, kur dedami failai ir kaip juos sukurti.

## Failai

`navml/widgets/dialog/label/` laiko komponentą su abiem pusėmis:

```text
label/
    __init__.py      re-exports Label
    label.nml        the markup half: declarations and children
    label.py         the hand-written half: painting, methods, handlers
    label_nml.py     generated from label.nml -- never edit
    label.pyi        generated type stub -- never edit
```

`from navml.widgets.dialog.label import Label` duoda sujungtą klasę. Importuojant sugeneruota klasė tampa ranka rašytos
klasės baze, todėl `label.py` mato kiekvieną savybę ir vaiką, kuriuos aprašo žymėjimas.

Tam, kas komponentą importuoja, visos trys formos yra lygiavertės:

| Forma | Pavyzdys | Kada |
|---|---|---|
| tik žymėjimas | [`Field`](../../reference/navml/widgets/dialog/field/field.md#field) | jis tik aprašo ir išdėsto vaikus |
| tik Python | [`CheckBoxes`](../../reference/navml/widgets/dialog/check_boxes/check_boxes.md#checkboxes) | jis neaprašo nieko, ką žymėjimas pasakytų geriau |
| abu | [`Label`](../../reference/navml/widgets/dialog/label/label.md#label), [`Dialog`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialog) | jis turi vaikų *ir* piešia arba jam reikia metodų |

## Dvi pusės

Žymėjimo pusė:

```nml
from navml.widgets.dialog.control import Control

#: A caption that belongs to the control beside it.
Label(Control):
    #: The caption, with one ``~A~`` run marking the letter that reaches it.
    property text: ""

    #: ``left``, ``center`` or ``right``.
    property align: "left"
```

Ranka rašyta pusė įvardija tą pačią klasę ir tą pačią bazę kaip žymėjimas, niekada ne sugeneruotą klasę:

```python
# label.py
from navkit.screen import Surface
from navml.widgets.dialog.control import Control


class Label(Control):
    """A caption that belongs to the control beside it."""

    def render(self, surface: Surface) -> None:
        surface.draw_text(0, 0, self.text, self.style, self.width)
```

- Ranka rašytas `__init__` pirmiausia iškviečia `super().__init__(**kwargs)`; po to egzistuoja kiekvienas vaikas su
  `id`.
- Komponento aprašytos savybės ateina kaip raktiniai argumentai: `Label(text="~N~ame", link=entry)`. Nežinomas
  raktinis argumentas iškelia išimtį.
- [`Component.built()`](../../reference/navml/component.md#componentbuilt) paleidžiamas, kai egzistuoja visas medis,
  įskaitant paveldinčio dokumento vaikus. Perrašykite jį darbui, kuriam reikia visų vaikų, bet nereikia programos.
- Savybė, kurią skaito žymėjimo išraiškos, turi būti aprašyta žymėjime (`property`), ne tik Python kode.

## Katalogai ir `__init__.py`

Kiekvienas komponentas gauna katalogą, pavadintą pagal jo modulį, ir failai kartoja tą vardą. Katalogo `__init__.py`
reeksportuoja klasę:

```python
"""The ``Label`` component."""

from navml.widgets.dialog.label.label import Label

__all__ = ["Label"]
```

Komponentų paketas vieną kartą užsiregistruoja savo paties `__init__.py`, kad importuojant būtų rastas jo žymėjimas:

```python
import navml

navml.register(__name__)
```

Komponentai grupuojami (`navml/widgets/dialog/`, `navml/widgets/menu/`, `navigator/widgets/manager/`). Grupės
`__init__.py` turi tik dokumentacijos eilutę (docstring) ir nieko daugiau: importuojant vieną komponentą negalima
importuoti jo kaimynų, nes kuriant dokumentą importuojami jo naudojami komponentai.

## Kūrimas

Pakeitę bet kurį `.nml`, sugeneruokite iš naujo. Įvardykite kiekvieną paketą, kuriame yra žymėjimo:

```sh
./venv/bin/python -m navml build navkit navml navigator
./venv/bin/python -m navml build --check navkit navml navigator
```

`--check` nieko nerašo ir baigiasi kodu 1, kai sugeneruotas failas nebeatitinka savo žymėjimo. `.pyi` aprašas (stub)
taip pat kopijuoja ranka rašytos pusės metodus ir importus, todėl ir komponento `.py` (ar vienos iš jo priemaišų, mixin)
pakeitimas gali jį pasendinti: po to taip pat sukurkite iš naujo.

- Sugeneruotas failas prasideda `# navml: generated` ir perrašomas tik tada, jei taip prasideda.
- Niekada neredaguokite `*_nml.py` ar `.pyi` ranka; kitas kūrimas juos pakeis.
- Plikas `python -m navml build` sukuria tik įdiegtą `navml` paketą.

Tas pats kūrimas yra ir funkcija, [`navml.build.build()`](../../reference/navml/build.md#build). Šis pavyzdys sukuria
komponentą laikiname pakete ir jį naudoja:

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

## Paveldėjimas iš komponento

Dokumentas paveldi iš kito komponento kaip bet kuri klasė. Jo paties vaikai kuriami po bazės vaikų, o jo savybių
eilutės nustato tai, ką aprašo bazė:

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

`modal_width: 52` priskiria savybę, iš kurios bazė susieja savo geometriją. Jei vietoj to būtų parašyta `width: 52`,
būtų priskirta per bazės susiejimą ir iškelta išimtis.

## Komponentai tik Python kalba

Komponentas be žymėjimo yra įprasta klasė komponento kataloge su tokiu pat `__init__.py`. Ji priima raktinius
argumentus taip, kaip bet kuris `Widget`:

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

## Didelės klasės skaidymas į priemaišas

Ranka rašyta pusė, per didelė vienam failui, pagal funkcijas suskaidoma į
[`Mixin`](../../reference/navkit/widget.md#mixin) (priemaišų) modulius komponento kataloge. Kiekviename yra tik
metodai; būsena, `keys` ir `checks` lieka klasėje.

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

- Priemaišos bazių sąraše eina pirmos; žymėjimo bazė -- paskutinė.
- Priemaiša negali aprašyti `keys`, `checks`, `enables` ar jokio `reactive`/`computed`; tai atmetama importuojant.
- Kiekvienas `on_*` metodas yra `async def`, priemaišoje kaip ir visur.
- Pagalbinės funkcijos, kurias naudoja kelios priemaišos, dedamos į gretimą modulį (`helpers.py`), o ne į klasės
  `.py`, nes tai būtų importų ciklas.
- Suskaidyta tik Python klasė (be `.nml`) gauna sugeneruotą `<stem>_surface.pyi`, kurį jos priemaišos importuoja kaip
  `_Base` po `TYPE_CHECKING`; jį rašo `navml build`.
