<!-- source: 2211cbe34092 -->
# Komponenter

En komponent er én widgetklasse, skrevet i markup, i Python eller i begge dele. Denne side handler om, hvordan
halvdelene passer sammen, hvor filerne skal ligge, og hvordan de bygges.

## Filerne

`navml/widgets/dialog/label/` rummer en komponent med begge halvdele:

```text
label/
    __init__.py      re-exports Label
    label.nml        the markup half: declarations and children
    label.py         the hand-written half: painting, methods, handlers
    label_nml.py     generated from label.nml -- never edit
    label.pyi        generated type stub -- never edit
```

`from navml.widgets.dialog.label import Label` giver den sammenflettede klasse. Ved importen bliver den genererede
klasse basis for den håndskrevne, så `label.py` ser hver egenskab og hvert barn, som markuppen erklærer.

De tre former kan udskiftes frit for den, der importerer komponenten:

| Form | Eksempel | Hvornår |
|---|---|---|
| kun markup | [`Field`](../../reference/navml/widgets/dialog/field/field.md#field) | den erklærer og placerer kun børn |
| kun Python | [`CheckBoxes`](../../reference/navml/widgets/dialog/check_boxes/check_boxes.md#checkboxes) | den erklærer intet, som markup ville sige bedre |
| begge | [`Label`](../../reference/navml/widgets/dialog/label/label.md#label), [`Dialog`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialog) | den har børn *og* tegner, eller har brug for metoder |

## De to halvdele

Markup-halvdelen:

```nml
from navml.widgets.dialog.control import Control

#: A caption that belongs to the control beside it.
Label(Control):
    #: The caption, with one ``~A~`` run marking the letter that reaches it.
    property text: ""

    #: ``left``, ``center`` or ``right``.
    property align: "left"
```

Den håndskrevne halvdel navngiver den samme klasse og den samme base som markuppen, aldrig den genererede klasse:

```python
# label.py
from navkit.screen import Surface
from navml.widgets.dialog.control import Control


class Label(Control):
    """A caption that belongs to the control beside it."""

    def render(self, surface: Surface) -> None:
        surface.draw_text(0, 0, self.text, self.style, self.width)
```

- En håndskrevet `__init__` kalder `super().__init__(**kwargs)` først; hvert barn med et `id` findes efter det kald.
- En komponents erklærede egenskaber ankommer som nøgleordsargumenter: `Label(text="~N~ame", link=entry)`. Et ukendt
  nøgleord rejser en undtagelse.
- [`Component.built()`](../../reference/navml/component.md#componentbuilt) kører, når hele træet findes, inklusive et
  afledt dokuments børn. Overskriv den til arbejde, der har brug for alle børn, men ikke for en applikation.
- En egenskab, som markuppens udtryk læser, skal erklæres i markuppen (`property`), ikke kun i Python.

## Mapper og `__init__.py`

Hver komponent får en mappe, der er opkaldt efter dens modul, og filerne gentager det navn. Mappens `__init__.py`
re-eksporterer klassen:

```python
"""The ``Label`` component."""

from navml.widgets.dialog.label.label import Label

__all__ = ["Label"]
```

En pakke af komponenter registrerer sig selv én gang i sin egen `__init__.py`, så dens markup findes ved import:

```python
import navml

navml.register(__name__)
```

Komponenterne grupperes (`navml/widgets/dialog/`, `navml/widgets/menu/`, `navigator/widgets/manager/`). En gruppes
`__init__.py` rummer en docstring og intet andet: at importere én komponent må ikke importere dens naboer, fordi
bygningen af et dokument importerer de komponenter, det bruger.

## Bygning

Generér igen efter at have redigeret en `.nml`. Navngiv hver pakke, der indeholder markup:

```sh
./venv/bin/python -m navml build navkit navml navigator
./venv/bin/python -m navml build --check navkit navml navigator
```

`--check` skriver intet og afslutter med 1, når en genereret fil ikke længere svarer til sin markup. `.pyi`-stubben
kopierer også den håndskrevne halvdels metoder og importer, så redigering af en komponents `.py` (eller en af dens
mixins) også kan gøre den forældet: byg igen efter det også.

- En genereret fil begynder med `# navml: generated` og overskrives kun, hvis den gør det.
- Redigér aldrig `*_nml.py` eller `.pyi` i hånden; den næste bygning erstatter dem.
- Det bare `python -m navml build` bygger kun den installerede `navml`-pakke.

Den samme bygning findes som en funktion, [`navml.build.build()`](../../reference/navml/build.md#build). Dette bygger
en komponent i en midlertidig pakke og bruger den:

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

## At aflede fra en komponent

Et dokument afleder fra en anden komponent som fra enhver klasse. Dets egne børn bygges efter basens, og dets
egenskabslinjer sætter det, basen erklærer:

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

`modal_width: 52` tildeler en egenskab, som basen binder sin geometri fra. At skrive `width: 52` i stedet ville
tildele hen over basens binding og rejse en undtagelse.

## Komponenter kun i Python

En komponent uden markup er en almindelig klasse i en komponentmappe med den samme `__init__.py`. Den tager
nøgleordsargumenter på samme måde som enhver `Widget`:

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

## At dele en stor klasse op i mixins

En håndskrevet halvdel, der er for stor til én fil, deles efter funktion op i [`Mixin`](../../reference/navkit/widget.md#mixin)-moduler
i komponentmappen. Hvert af dem rummer kun metoder; tilstand, `keys` og `checks` bliver i klassen.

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

- Mixins kommer først blandt baserne; markuppens base kommer sidst.
- En mixin må ikke erklære `keys`, `checks`, `enables` eller nogen `reactive`/`computed`; det afvises ved import.
- Hver `on_*`-metode er `async def`, i en mixin som alle andre steder.
- Hjælpefunktioner, som flere mixins deler, placeres i et søskendemodul (`helpers.py`), ikke i klassens `.py`, hvilket
  ville give en cirkulær import.
- En opdelt klasse kun i Python (uden `.nml`) får en genereret `<stem>_surface.pyi`, som dens mixins importerer som
  `_Base` under `TYPE_CHECKING`; `navml build` skriver den.
