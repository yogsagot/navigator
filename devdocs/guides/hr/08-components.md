<!-- source: 2211cbe34092 -->
# Komponente

Komponenta je jedna klasa widgeta, napisana u označavanju (markup), u Pythonu ili u oba. Ova stranica opisuje kako
se polovice uklapaju, kamo idu datoteke i kako se grade.

## Datoteke

`navml/widgets/dialog/label/` sadrži komponentu s obje polovice:

```text
label/
    __init__.py      re-exports Label
    label.nml        the markup half: declarations and children
    label.py         the hand-written half: painting, methods, handlers
    label_nml.py     generated from label.nml -- never edit
    label.pyi        generated type stub -- never edit
```

`from navml.widgets.dialog.label import Label` daje spojenu klasu. Pri uvozu generirana klasa postaje osnovna klasa
ručno pisane, pa `label.py` vidi svako svojstvo i dijete koje označavanje deklarira.

Tri su oblika međusobno zamjenjiva za onoga tko komponentu uvozi:

| Oblik | Primjer | Kada |
|---|---|---|
| samo označavanje | [`Field`](../../reference/navml/widgets/dialog/field/field.md#field) | samo deklarira i smješta djecu |
| samo Python | [`CheckBoxes`](../../reference/navml/widgets/dialog/check_boxes/check_boxes.md#checkboxes) | ne deklarira ništa što bi označavanje bolje reklo |
| oboje | [`Label`](../../reference/navml/widgets/dialog/label/label.md#label), [`Dialog`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialog) | ima djecu *i* iscrtava, ili treba metode |

## Dvije polovice

Polovica u označavanju:

```nml
from navml.widgets.dialog.control import Control

#: A caption that belongs to the control beside it.
Label(Control):
    #: The caption, with one ``~A~`` run marking the letter that reaches it.
    property text: ""

    #: ``left``, ``center`` or ``right``.
    property align: "left"
```

Ručno pisana polovica imenuje istu klasu i istu osnovnu klasu kao označavanje, nikad generiranu klasu:

```python
# label.py
from navkit.screen import Surface
from navml.widgets.dialog.control import Control


class Label(Control):
    """A caption that belongs to the control beside it."""

    def render(self, surface: Surface) -> None:
        surface.draw_text(0, 0, self.text, self.style, self.width)
```

- Ručno pisani `__init__` najprije poziva `super().__init__(**kwargs)`; nakon toga postoji svako dijete s `id`.
- Deklarirana svojstva komponente stižu kao imenovani argumenti: `Label(text="~N~ame", link=entry)`. Nepoznat
  imenovani argument baca iznimku.
- [`Component.built()`](../../reference/navml/component.md#componentbuilt) izvršava se kada postoji cijelo stablo,
  uključujući djecu izvedenog dokumenta. Nadjačajte je za posao kojem treba svako dijete, ali ne i aplikacija.
- Svojstvo koje čitaju izrazi označavanja mora biti deklarirano u označavanju (`property`), a ne samo u Pythonu.

## Mape i `__init__.py`

Svaka komponenta dobiva mapu nazvanu po svom modulu, a datoteke ponavljaju to ime. `__init__.py` mape ponovno
izvozi klasu:

```python
"""The ``Label`` component."""

from navml.widgets.dialog.label.label import Label

__all__ = ["Label"]
```

Paket komponenti registrira se jednom, u vlastitom `__init__.py`, kako bi se njegovo označavanje pronašlo pri uvozu:

```python
import navml

navml.register(__name__)
```

Komponente su grupirane (`navml/widgets/dialog/`, `navml/widgets/menu/`, `navigator/widgets/manager/`). `__init__.py`
grupe sadrži docstring i ništa drugo: uvoz jedne komponente ne smije uvesti njezine susjede, jer izgradnja
dokumenta uvozi komponente koje on koristi.

## Izgradnja

Nakon uređivanja bilo kojeg `.nml` ponovno generirajte kod. Navedite svaki paket koji sadrži označavanje:

```sh
./venv/bin/python -m navml build navkit navml navigator
./venv/bin/python -m navml build --check navkit navml navigator
```

`--check` ne piše ništa i izlazi s 1 kada generirana datoteka više ne odgovara svom označavanju. Stub `.pyi` kopira i
metode i uvoze ručno pisane polovice, pa i uređivanje `.py` komponente (ili nekog njezina mixina) može ga učiniti
zastarjelim: i nakon toga ponovno gradite.

- Generirana datoteka počinje s `# navml: generated` i prepisuje se samo ako tako počinje.
- Nikad ne uređujte `*_nml.py` ni `.pyi` ručno; sljedeća ih izgradnja zamjenjuje.
- Goli `python -m navml build` gradi samo instalirani paket `navml`.

Ista je izgradnja dostupna i kao funkcija, [`navml.build.build()`](../../reference/navml/build.md#build). Ovo gradi
komponentu u privremenom paketu i koristi je:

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

## Izvođenje iz komponente

Dokument se izvodi iz druge komponente kao iz bilo koje klase. Njegova se djeca grade nakon djece osnovne klase, a
njegovi retci svojstava postavljaju ono što osnovna klasa deklarira:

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

`modal_width: 52` dodjeljuje svojstvo iz kojeg osnovna klasa veže svoju geometriju. Kad biste umjesto toga napisali
`width: 52`, dodijelili biste preko vezanja osnovne klase i bacila bi se iznimka.

## Komponente samo u Pythonu

Komponenta bez označavanja obična je klasa u mapi komponente, s istim `__init__.py`. Prima imenovane argumente kao
i svaki `Widget`:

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

## Dijeljenje velike klase na mixine

Ručno pisana polovica prevelika za jednu datoteku dijeli se po značajkama na module
[`Mixin`](../../reference/navkit/widget.md#mixin) u mapi komponente. Svaki sadrži samo metode; stanje, `keys` i
`checks` ostaju u klasi.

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

- Mixini dolaze prvi među osnovnim klasama; osnovna klasa iz označavanja dolazi posljednja.
- Mixin ne smije deklarirati `keys`, `checks`, `enables` ni bilo koji `reactive`/`computed`; to se odbija pri uvozu.
- Svaka metoda `on_*` jest `async def`, u mixinu kao i bilo gdje drugdje.
- Pomoćne funkcije koje dijeli nekoliko mixina idu u susjedni modul (`helpers.py`), a ne u `.py` klase, jer bi to bio
  kružni uvoz.
- Podijeljena klasa samo u Pythonu (bez `.nml`) dobiva generirani `<stem>_surface.pyi`, koji njezini mixini uvoze
  kao `_Base` pod `TYPE_CHECKING`; piše ga `navml build`.
