<!-- source: 2211cbe34092 -->
# Komponenter

En komponent er én widgetklasse, skrevet i markering, i Python eller i begge. Denne siden viser hvordan halvdelene
passer sammen, hvor filene ligger og hvordan de bygges.

## Filene

`navml/widgets/dialog/label/` inneholder en komponent med begge halvdeler:

```text
label/
    __init__.py      re-exports Label
    label.nml        the markup half: declarations and children
    label.py         the hand-written half: painting, methods, handlers
    label_nml.py     generated from label.nml -- never edit
    label.pyi        generated type stub -- never edit
```

`from navml.widgets.dialog.label import Label` gir den flettede klassen. Ved import blir den genererte klassen
baseklassen til den håndskrevne, så `label.py` ser hver egenskap og hvert barn som markeringen deklarerer.

De tre formene er utskiftbare for den som importerer komponenten:

| Form | Eksempel | Når |
|---|---|---|
| bare markering | [`Field`](../../reference/navml/widgets/dialog/field/field.md#field) | den bare deklarerer og plasserer barn |
| bare Python | [`CheckBoxes`](../../reference/navml/widgets/dialog/check_boxes/check_boxes.md#checkboxes) | den deklarerer ingenting som markering ville sagt bedre |
| begge | [`Label`](../../reference/navml/widgets/dialog/label/label.md#label), [`Dialog`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialog) | den har barn *og* tegner, eller trenger metoder |

## De to halvdelene

Markeringshalvdelen:

```nml
from navml.widgets.dialog.control import Control

#: A caption that belongs to the control beside it.
Label(Control):
    #: The caption, with one ``~A~`` run marking the letter that reaches it.
    property text: ""

    #: ``left``, ``center`` or ``right``.
    property align: "left"
```

Den håndskrevne halvdelen navngir samme klasse og samme baseklasse som markeringen, aldri den genererte klassen:

```python
# label.py
from navkit.screen import Surface
from navml.widgets.dialog.control import Control


class Label(Control):
    """A caption that belongs to the control beside it."""

    def render(self, surface: Surface) -> None:
        surface.draw_text(0, 0, self.text, self.style, self.width)
```

- En håndskrevet `__init__` kaller `super().__init__(**kwargs)` først; hvert barn med en `id` finnes etter det.
- En komponents deklarerte egenskaper kommer som nøkkelordargumenter: `Label(text="~N~ame", link=entry)`. Et ukjent
  nøkkelord kaster et unntak.
- [`Component.built()`](../../reference/navml/component.md#componentbuilt) kjører når hele treet finnes, med barna
  til et avledet dokument. Overstyr den for arbeid som trenger hvert barn, men ikke et program.
- En egenskap som markeringens uttrykk leser, må deklareres i markeringen (`property`), ikke bare i Python.

## Kataloger og `__init__.py`

Hver komponent får en katalog oppkalt etter modulen sin, og filene gjentar det navnet. Katalogens `__init__.py`
re-eksporterer klassen:

```python
"""The ``Label`` component."""

from navml.widgets.dialog.label.label import Label

__all__ = ["Label"]
```

En pakke med komponenter registrerer seg selv én gang, i sin egen `__init__.py`, slik at markeringen dens blir funnet
ved import:

```python
import navml

navml.register(__name__)
```

Komponentene er gruppert (`navml/widgets/dialog/`, `navml/widgets/menu/`, `navigator/widgets/manager/`). En gruppes
`__init__.py` inneholder en docstring og ingenting annet: å importere én komponent må ikke importere naboene, fordi
bygging av et dokument importerer komponentene det bruker.

## Bygging

Generer på nytt etter at du har redigert en `.nml`. Navngi hver pakke som inneholder markering:

```sh
./venv/bin/python -m navml build navkit navml navigator
./venv/bin/python -m navml build --check navkit navml navigator
```

`--check` skriver ingenting og avslutter med 1 når en generert fil ikke lenger stemmer med markeringen sin. `.pyi`-stubben
kopierer også den håndskrevne halvdelens metoder og importer, så det å redigere en komponents `.py` (eller en av
mixinene dens) kan også gjøre den utdatert: bygg på nytt etter det også.

- En generert fil begynner med `# navml: generated` og overskrives bare hvis den gjør det.
- Rediger aldri `*_nml.py` eller `.pyi` for hånd; neste bygging erstatter dem.
- Den nakne `python -m navml build` bygger bare den installerte `navml`-pakken.

Den samme byggingen er en funksjon, [`navml.build.build()`](../../reference/navml/build.md#build). Dette bygger en
komponent i en midlertidig pakke og bruker den:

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

## Arve fra en komponent

Et dokument arver fra en annen komponent som fra en hvilken som helst klasse. Dets egne barn bygges etter
baseklassens, og egenskapslinjene setter det baseklassen deklarerer:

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

`modal_width: 52` tilordner en egenskap som baseklassen binder geometrien sin fra. Å skrive `width: 52` i stedet ville
tilordne over baseklassens binding og kaste et unntak.

## Komponenter bare i Python

En komponent uten markering er en vanlig klasse i en komponentkatalog, med den samme `__init__.py`. Den tar
nøkkelordargumenter slik enhver `Widget` gjør:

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

## Dele en stor klasse i mixiner

En håndskrevet halvdel som er for stor for én fil, deles etter funksjon i
[`Mixin`](../../reference/navkit/widget.md#mixin)-moduler i komponentkatalogen. Hver inneholder bare metoder; tilstand,
`keys` og `checks` blir i klassen.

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

- Mixinene kommer først blant baseklassene; markeringens baseklasse kommer sist.
- En mixin kan ikke deklarere `keys`, `checks`, `enables` eller noen `reactive`/`computed`; det avvises ved import.
- Hver `on_*`-metode er `async def`, i en mixin som overalt ellers.
- Hjelpefunksjoner som flere mixiner deler, legges i en søskenmodul (`helpers.py`), ikke i klassens `.py`, noe som
  ville gitt en importsyklus.
- En oppdelt klasse bare i Python (uten `.nml`) får en generert `<stem>_surface.pyi` som mixinene importerer som
  `_Base` under `TYPE_CHECKING`; `navml build` skriver den.
