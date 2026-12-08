<!-- source: 2211cbe34092 -->
# Componenten

Een component is één widgetklasse, geschreven in opmaak, in Python of in beide. Deze pagina behandelt hoe de helften
in elkaar passen, waar de bestanden komen en hoe u ze bouwt.

## De bestanden

`navml/widgets/dialog/label/` bevat een component met beide helften:

```text
label/
    __init__.py      re-exports Label
    label.nml        the markup half: declarations and children
    label.py         the hand-written half: painting, methods, handlers
    label_nml.py     generated from label.nml -- never edit
    label.pyi        generated type stub -- never edit
```

`from navml.widgets.dialog.label import Label` geeft de samengevoegde klasse. Bij het importeren wordt de
gegenereerde klasse de basis van de handgeschreven klasse, zodat `label.py` elke eigenschap en elk kind ziet dat de
opmaak declareert.

De drie vormen zijn uitwisselbaar voor wie de component importeert:

| Vorm | Voorbeeld | Wanneer |
|---|---|---|
| alleen opmaak | [`Field`](../../reference/navml/widgets/dialog/field/field.md#field) | hij declareert alleen kinderen en plaatst ze |
| alleen Python | [`CheckBoxes`](../../reference/navml/widgets/dialog/check_boxes/check_boxes.md#checkboxes) | hij declareert niets wat opmaak beter zou zeggen |
| beide | [`Label`](../../reference/navml/widgets/dialog/label/label.md#label), [`Dialog`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialog) | hij heeft kinderen *en* tekent, of heeft methoden nodig |

## De twee helften

De opmaakhelft:

```nml
from navml.widgets.dialog.control import Control

#: A caption that belongs to the control beside it.
Label(Control):
    #: The caption, with one ``~A~`` run marking the letter that reaches it.
    property text: ""

    #: ``left``, ``center`` or ``right``.
    property align: "left"
```

De handgeschreven helft noemt dezelfde klasse en dezelfde basis als de opmaak, nooit de gegenereerde klasse:

```python
# label.py
from navkit.screen import Surface
from navml.widgets.dialog.control import Control


class Label(Control):
    """A caption that belongs to the control beside it."""

    def render(self, surface: Surface) -> None:
        surface.draw_text(0, 0, self.text, self.style, self.width)
```

- Een handgeschreven `__init__` roept eerst `super().__init__(**kwargs)` aan; elk kind met een `id` bestaat daarna.
- De gedeclareerde eigenschappen van een component komen binnen als keywordargumenten:
  `Label(text="~N~ame", link=entry)`. Een onbekend keyword werpt een exceptie op.
- [`Component.built()`](../../reference/navml/component.md#componentbuilt) wordt uitgevoerd zodra de hele boom
  bestaat, de kinderen van een afgeleid document inbegrepen. Overschrijf deze methode voor werk dat elk kind nodig
  heeft, maar geen applicatie.
- Een eigenschap die de expressies van de opmaak lezen, moet in de opmaak gedeclareerd zijn (`property`), niet alleen
  in Python.

## Mappen en `__init__.py`

Elke component krijgt een map die naar zijn module is genoemd, en de bestanden herhalen die naam. De `__init__.py` van
de map exporteert de klasse opnieuw:

```python
"""The ``Label`` component."""

from navml.widgets.dialog.label.label import Label

__all__ = ["Label"]
```

Een pakket met componenten registreert zichzelf één keer, in zijn eigen `__init__.py`, zodat zijn opmaak bij het
importeren wordt gevonden:

```python
import navml

navml.register(__name__)
```

Componenten worden gegroepeerd (`navml/widgets/dialog/`, `navml/widgets/menu/`, `navigator/widgets/manager/`). De
`__init__.py` van een groep bevat een docstring en verder niets: het importeren van één component mag zijn buren niet
importeren, omdat het bouwen van een document de componenten importeert die het gebruikt.

## Bouwen

Genereer opnieuw na het bewerken van een `.nml`-bestand. Noem elk pakket dat opmaak bevat:

```sh
./venv/bin/python -m navml build navkit navml navigator
./venv/bin/python -m navml build --check navkit navml navigator
```

`--check` schrijft niets en eindigt met 1 wanneer een gegenereerd bestand niet meer overeenkomt met zijn opmaak. De
`.pyi`-stub kopieert ook de methoden en imports van de handgeschreven helft, dus het bewerken van de `.py` van een
component (of van een van zijn mixins) kan hem ook verouderd maken: bouw daarna ook opnieuw.

- Een gegenereerd bestand begint met `# navml: generated` en wordt alleen overschreven als dat zo is.
- Bewerk `*_nml.py` of `.pyi` nooit met de hand; de volgende build vervangt ze.
- De kale `python -m navml build` bouwt alleen het geïnstalleerde pakket `navml`.

Dezelfde build is een functie, [`navml.build.build()`](../../reference/navml/build.md#build). Dit bouwt een
component in een wegwerppakket en gebruikt hem:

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

## Afleiden van een component

Een document leidt van een andere component af zoals van elke klasse. Zijn eigen kinderen worden na die van de basis
gebouwd, en zijn eigenschapsregels stellen in wat de basis declareert:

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

`modal_width: 52` wijst een eigenschap toe waaruit de basis haar geometrie bindt. Wie in plaats daarvan
`width: 52` schrijft, wijst over de binding van de basis heen toe, en dat werpt een exceptie op.

## Componenten in alleen Python

Een component zonder opmaak is een gewone klasse in een componentmap, met dezelfde `__init__.py`. Hij neemt
keywordargumenten aan zoals elke `Widget`:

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

## Een grote klasse opsplitsen in mixins

Een handgeschreven helft die te groot is voor één bestand, wordt per functie opgesplitst in
[`Mixin`](../../reference/navkit/widget.md#mixin)-modules in de componentmap. Elk bevat alleen methoden; toestand,
`keys` en `checks` blijven in de klasse.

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

- De mixins komen eerst in de basisklassen; de basis van de opmaak komt als laatste.
- Een mixin mag geen `keys`, `checks`, `enables` of enige `reactive`/`computed` declareren; dat wordt bij het
  importeren geweigerd.
- Elke `on_*`-methode is `async def`, in een mixin net als overal.
- Hulpfuncties die meerdere mixins delen, horen in een naastgelegen module (`helpers.py`), niet in de `.py` van de
  klasse, wat een importcyclus zou opleveren.
- Een opgesplitste klasse in alleen Python (zonder `.nml`) krijgt een gegenereerde `<stem>_surface.pyi`, die haar
  mixins onder `TYPE_CHECKING` als `_Base` importeren; `navml build` schrijft hem.
