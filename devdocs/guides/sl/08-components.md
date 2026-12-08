<!-- source: 2211cbe34092 -->
# Komponente

Komponenta je en razred gradnika, napisan v oznakah, v Pythonu ali v obojem. Ta stran opisuje, kako se polovici
ujemata, kam sodijo datoteke in kako jih zgradite.

## Datoteke

`navml/widgets/dialog/label/` vsebuje komponento z obema polovicama:

```text
label/
    __init__.py      re-exports Label
    label.nml        the markup half: declarations and children
    label.py         the hand-written half: painting, methods, handlers
    label_nml.py     generated from label.nml -- never edit
    label.pyi        generated type stub -- never edit
```

`from navml.widgets.dialog.label import Label` vrne združeni razred. Ob uvozu postane generirani razred osnovni razred
ročno napisanega, zato `label.py` vidi vsako lastnost in vsakega otroka, ki ju deklarirajo oznake.

Za tistega, ki komponento uvozi, so vse tri oblike zamenljive:

| Oblika | Primer | Kdaj |
|---|---|---|
| samo oznake | [`Field`](../../reference/navml/widgets/dialog/field/field.md#field) | le deklarira in postavlja otroke |
| samo Python | [`CheckBoxes`](../../reference/navml/widgets/dialog/check_boxes/check_boxes.md#checkboxes) | ne deklarira ničesar, kar bi oznake povedale bolje |
| oboje | [`Label`](../../reference/navml/widgets/dialog/label/label.md#label), [`Dialog`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialog) | ima otroke *in* riše ali potrebuje metode |

## Polovici

Polovica v oznakah:

```nml
from navml.widgets.dialog.control import Control

#: A caption that belongs to the control beside it.
Label(Control):
    #: The caption, with one ``~A~`` run marking the letter that reaches it.
    property text: ""

    #: ``left``, ``center`` or ``right``.
    property align: "left"
```

Ročno napisana polovica poimenuje isti razred in isti osnovni razred kot oznake, nikoli generiranega razreda:

```python
# label.py
from navkit.screen import Surface
from navml.widgets.dialog.control import Control


class Label(Control):
    """A caption that belongs to the control beside it."""

    def render(self, surface: Surface) -> None:
        surface.draw_text(0, 0, self.text, self.style, self.width)
```

- Ročno napisan `__init__` najprej pokliče `super().__init__(**kwargs)`; po tem obstaja vsak otrok z `id`.
- Deklarirane lastnosti komponente prispejo kot imenski argumenti: `Label(text="~N~ame", link=entry)`. Neznan imenski
  argument sproži izjemo.
- [`Component.built()`](../../reference/navml/component.md#componentbuilt) se izvede, ko obstaja celotno drevo,
  vključno z otroki izpeljanega dokumenta. Preglasite ga za delo, ki potrebuje vse otroke, ne pa tudi aplikacije.
- Lastnost, ki jo berejo izrazi v oznakah, mora biti deklarirana v oznakah (`property`), ne le v Pythonu.

## Mape in `__init__.py`

Vsaka komponenta dobi mapo, poimenovano po svojem modulu, datoteke pa to ime ponovijo. `__init__.py` mape ponovno
izvozi razred:

```python
"""The ``Label`` component."""

from navml.widgets.dialog.label.label import Label

__all__ = ["Label"]
```

Paket komponent se registrira enkrat, v svojem `__init__.py`, da se njegove oznake najdejo ob uvozu:

```python
import navml

navml.register(__name__)
```

Komponente so združene v skupine (`navml/widgets/dialog/`, `navml/widgets/menu/`, `navigator/widgets/manager/`).
`__init__.py` skupine vsebuje docstring in nič drugega: uvoz ene komponente ne sme uvoziti njenih sosed, ker gradnja
dokumenta uvozi komponente, ki jih uporablja.

## Gradnja

Po urejanju katere koli datoteke `.nml` znova generirajte kodo. Navedite vsak paket, ki vsebuje oznake:

```sh
./venv/bin/python -m navml build navkit navml navigator
./venv/bin/python -m navml build --check navkit navml navigator
```

`--check` ne zapiše ničesar in vrne izhodno kodo 1, ko generirana datoteka ne ustreza več svojim oznakam. Datoteka
s tipi `.pyi` (stub) prepiše tudi metode in uvoze ročno napisane polovice, zato lahko tudi urejanje datoteke `.py` komponente (ali
katerega od njenih mešalnih razredov (mixin)) povzroči, da je zastarela: tudi po tem jo znova zgradite.

- Generirana datoteka se začne z `# navml: generated` in se prepiše le, če se tako začne.
- `*_nml.py` ali `.pyi` nikoli ne urejajte ročno; naslednja gradnja ju nadomesti.
- Golo `python -m navml build` zgradi le nameščeni paket `navml`.

Ista gradnja je tudi funkcija, [`navml.build.build()`](../../reference/navml/build.md#build). Ta primer zgradi
komponento v začasnem paketu in jo uporabi:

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

## Izpeljava iz komponente

Dokument se izpelje iz druge komponente kot iz katerega koli razreda. Njegovi lastni otroci se zgradijo za otroki
osnovnega razreda, njegove vrstice lastnosti pa nastavijo, kar deklarira osnovni razred:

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

`modal_width: 52` priredi lastnost, iz katere osnovni razred veže svojo geometrijo. Če bi namesto tega zapisali
`width: 52`, bi to priredilo čez vezavo osnovnega razreda in sprožilo izjemo.

## Komponente samo v Pythonu

Komponenta brez oznak je navaden razred v mapi komponente, z enakim `__init__.py`. Imenske argumente sprejema tako
kot kateri koli `Widget`:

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

## Razdelitev velikega razreda na mešalne razrede

Ročno napisana polovica, prevelika za eno datoteko, se po funkcionalnostih razdeli na module z mešalnimi razredi
([`Mixin`](../../reference/navkit/widget.md#mixin)) v mapi komponente. Vsak vsebuje le metode; stanje, `keys` in
`checks` ostanejo v razredu.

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

- Mešalni razredi so med osnovnimi razredi prvi; osnovni razred iz oznak je zadnji.
- Mešalni razred ne sme deklarirati `keys`, `checks`, `enables` ali kakršne koli `reactive`/`computed`; to je ob
  uvozu zavrnjeno.
- Vsaka metoda `on_*` je `async def`, v mešalnem razredu kot povsod drugje.
- Pomožne funkcije, ki si jih deli več mešalnih razredov, sodijo v sosednji modul (`helpers.py`), ne v `.py`
  razreda, saj bi to povzročilo krožni uvoz.
- Razdeljen razred samo v Pythonu (brez `.nml`) dobi generirano `<stem>_surface.pyi`, ki ga njegovi mešalni razredi
  uvozijo kot `_Base` pod `TYPE_CHECKING`; zapiše ga `navml build`.
