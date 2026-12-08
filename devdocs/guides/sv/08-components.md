<!-- source: 2211cbe34092 -->
# Komponenter

En komponent är en widgetklass, skriven i märkspråket, i Python eller i båda. Den här sidan beskriver hur halvorna
passar ihop, var filerna hamnar och hur de byggs.

## Filerna

`navml/widgets/dialog/label/` innehåller en komponent med båda halvorna:

```text
label/
    __init__.py      re-exports Label
    label.nml        the markup half: declarations and children
    label.py         the hand-written half: painting, methods, handlers
    label_nml.py     generated from label.nml -- never edit
    label.pyi        generated type stub -- never edit
```

`from navml.widgets.dialog.label import Label` ger den sammanslagna klassen. Vid importen blir den genererade klassen
bas till den handskrivna, så `label.py` ser varje egenskap och varje barn som markupen deklarerar.

De tre formerna är utbytbara för den som importerar komponenten:

| Form | Exempel | När |
|---|---|---|
| bara märkspråk | [`Field`](../../reference/navml/widgets/dialog/field/field.md#field) | den bara deklarerar och placerar barn |
| bara Python | [`CheckBoxes`](../../reference/navml/widgets/dialog/check_boxes/check_boxes.md#checkboxes) | den deklarerar inget som märkspråket skulle säga bättre |
| båda | [`Label`](../../reference/navml/widgets/dialog/label/label.md#label), [`Dialog`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialog) | den har barn *och* ritar, eller behöver metoder |

## De två halvorna

Märkspråkshalvan:

```nml
from navml.widgets.dialog.control import Control

#: A caption that belongs to the control beside it.
Label(Control):
    #: The caption, with one ``~A~`` run marking the letter that reaches it.
    property text: ""

    #: ``left``, ``center`` or ``right``.
    property align: "left"
```

Den handskrivna halvan namnger samma klass och samma bas som markupen, aldrig den genererade klassen:

```python
# label.py
from navkit.screen import Surface
from navml.widgets.dialog.control import Control


class Label(Control):
    """A caption that belongs to the control beside it."""

    def render(self, surface: Surface) -> None:
        surface.draw_text(0, 0, self.text, self.style, self.width)
```

- En handskriven `__init__` anropar `super().__init__(**kwargs)` först; varje barn med ett `id` finns efter det.
- En komponents deklarerade egenskaper kommer in som nyckelordsargument: `Label(text="~N~ame", link=entry)`. Ett
  okänt nyckelord kastar ett undantag.
- [`Component.built()`](../../reference/navml/component.md#componentbuilt) körs när hela trädet finns, även barnen
  från ett härlett dokument. Åsidosätt den för arbete som behöver alla barn men inte något program.
- En egenskap som markupens uttryck läser måste deklareras i markupen (`property`), inte bara i Python.

## Kataloger och `__init__.py`

Varje komponent får en katalog med samma namn som dess modul, och filerna upprepar det namnet. Katalogens
`__init__.py` exporterar klassen vidare:

```python
"""The ``Label`` component."""

from navml.widgets.dialog.label.label import Label

__all__ = ["Label"]
```

Ett paket med komponenter registrerar sig en gång, i sin egen `__init__.py`, så att dess markup hittas vid importen:

```python
import navml

navml.register(__name__)
```

Komponenterna grupperas (`navml/widgets/dialog/`, `navml/widgets/menu/`, `navigator/widgets/manager/`). En grupps
`__init__.py` innehåller en docstring och inget annat: att importera en komponent får inte importera dess grannar,
eftersom bygget av ett dokument importerar de komponenter det använder.

## Bygga

Generera om efter varje ändring av en `.nml`. Ange varje paket som innehåller markup:

```sh
./venv/bin/python -m navml build navkit navml navigator
./venv/bin/python -m navml build --check navkit navml navigator
```

`--check` skriver ingenting och avslutar med 1 när en genererad fil inte längre stämmer med sin markup. Stubben
`.pyi` kopierar också den handskrivna halvans metoder och importer, så att ändra en komponents `.py` (eller en av
dess mixiner) kan också göra den inaktuell: bygg om efter det också.

- En genererad fil börjar med `# navml: generated` och skrivs bara över om den gör det.
- Redigera aldrig `*_nml.py` eller `.pyi` för hand; nästa bygge ersätter dem.
- Det ensamma `python -m navml build` bygger bara det installerade paketet `navml`.

Samma bygge finns som funktion, [`navml.build.build()`](../../reference/navml/build.md#build). Det här bygger en
komponent i ett tillfälligt paket och använder den:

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

## Att ärva från en komponent

Ett dokument ärver från en annan komponent som från vilken klass som helst. Dess egna barn byggs efter basens, och
dess egenskapsrader sätter det som basen deklarerar:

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

`modal_width: 52` tilldelar en egenskap som basen binder sin geometri från. Att skriva `width: 52` i stället skulle
tilldela över basens bindning och kasta ett undantag.

## Komponenter bara i Python

En komponent utan markup är en vanlig klass i en komponentkatalog, med samma `__init__.py`. Den tar
nyckelordsargument på samma sätt som vilken `Widget` som helst:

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

## Att dela upp en stor klass i mixiner

En handskriven halva som är för stor för en fil delas upp efter funktion i
[`Mixin`](../../reference/navkit/widget.md#mixin)-moduler i komponentkatalogen. Varje modul innehåller bara metoder;
tillstånd, `keys` och `checks` stannar i klassen.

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

- Mixinerna kommer först bland baserna; markupens bas kommer sist.
- En mixin får inte deklarera `keys`, `checks`, `enables` eller någon `reactive`/`computed`; det avvisas vid
  importen.
- Varje `on_*`-metod är `async def`, i en mixin som överallt annars.
- Hjälpfunktioner som flera mixiner delar läggs i en syskonmodul (`helpers.py`), inte i klassens `.py`, vilket skulle
  bli en importcykel.
- En uppdelad klass som bara finns i Python (ingen `.nml`) får en genererad `<stem>_surface.pyi` som dess mixiner
  importerar som `_Base` under `TYPE_CHECKING`; `navml build` skriver den.
