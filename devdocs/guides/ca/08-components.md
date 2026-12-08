<!-- source: 2211cbe34092 -->
# Components

Un component és una classe de giny, escrita en marcatge, en Python o en tots dos. Aquesta pàgina explica com encaixen
les meitats, on van els fitxers i com es construeixen.

## Els fitxers

`navml/widgets/dialog/label/` conté un component amb totes dues meitats:

```text
label/
    __init__.py      re-exports Label
    label.nml        the markup half: declarations and children
    label.py         the hand-written half: painting, methods, handlers
    label_nml.py     generated from label.nml -- never edit
    label.pyi        generated type stub -- never edit
```

`from navml.widgets.dialog.label import Label` dona la classe fusionada. En importar-la, la classe generada esdevé la
base de l'escrita a mà, de manera que `label.py` veu totes les propietats i tots els fills que declara el marcatge.

Les tres formes són intercanviables per a qui importa el component:

| Forma | Exemple | Quan |
|---|---|---|
| només marcatge | [`Field`](../../reference/navml/widgets/dialog/field/field.md#field) | només declara i col·loca fills |
| només Python | [`CheckBoxes`](../../reference/navml/widgets/dialog/check_boxes/check_boxes.md#checkboxes) | no declara res que el marcatge digués millor |
| tots dos | [`Label`](../../reference/navml/widgets/dialog/label/label.md#label), [`Dialog`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialog) | té fills *i* pinta, o necessita mètodes |

## Les dues meitats

La meitat de marcatge:

```nml
from navml.widgets.dialog.control import Control

#: A caption that belongs to the control beside it.
Label(Control):
    #: The caption, with one ``~A~`` run marking the letter that reaches it.
    property text: ""

    #: ``left``, ``center`` or ``right``.
    property align: "left"
```

La meitat escrita a mà anomena la mateixa classe i la mateixa base que el marcatge, mai la classe generada:

```python
# label.py
from navkit.screen import Surface
from navml.widgets.dialog.control import Control


class Label(Control):
    """A caption that belongs to the control beside it."""

    def render(self, surface: Surface) -> None:
        surface.draw_text(0, 0, self.text, self.style, self.width)
```

- Un `__init__` escrit a mà crida primer `super().__init__(**kwargs)`; després d'això ja existeix cada fill amb un
  `id`.
- Les propietats declarades d'un component arriben com a arguments amb nom: `Label(text="~N~ame", link=entry)`. Un
  argument amb nom desconegut llança una excepció.
- [`Component.built()`](../../reference/navml/component.md#componentbuilt) s'executa quan ja existeix tot l'arbre,
  inclosos els fills d'un document derivat. Sobreescriviu-lo per a la feina que necessita tots els fills però no una
  aplicació.
- Una propietat que llegeixen les expressions del marcatge s'ha de declarar al marcatge (`property`), no només a
  Python.

## Directoris i `__init__.py`

Cada component té un directori amb el nom del seu mòdul, i els fitxers repeteixen aquest nom. L'`__init__.py` del
directori torna a exportar la classe:

```python
"""The ``Label`` component."""

from navml.widgets.dialog.label.label import Label

__all__ = ["Label"]
```

Un paquet de components es registra una sola vegada, al seu propi `__init__.py`, perquè el seu marcatge es trobi en
importar-lo:

```python
import navml

navml.register(__name__)
```

Els components s'agrupen (`navml/widgets/dialog/`, `navml/widgets/menu/`, `navigator/widgets/manager/`).
L'`__init__.py` d'un grup conté una docstring i res més: importar un component no ha d'importar els seus veïns,
perquè construir un document importa els components que usa.

## Construcció

Després d'editar qualsevol `.nml`, torneu a generar. Anomeneu cada paquet que conté marcatge:

```sh
./venv/bin/python -m navml build navkit navml navigator
./venv/bin/python -m navml build --check navkit navml navigator
```

`--check` no escriu res i surt amb 1 quan un fitxer generat ja no correspon al seu marcatge. L'stub `.pyi` també
copia els mètodes i les importacions de la meitat escrita a mà, de manera que editar el `.py` d'un component (o un dels
seus mixins) també el pot deixar desfasat: torneu a construir també després d'això.

- Un fitxer generat comença amb `# navml: generated` i només se sobreescriu si és així.
- No editeu mai `*_nml.py` ni `.pyi` a mà; la construcció següent els substitueix.
- El `python -m navml build` sense arguments només construeix el paquet `navml` instal·lat.

La mateixa construcció és una funció, [`navml.build.build()`](../../reference/navml/build.md#build). Aquest exemple
construeix un component en un paquet d'un sol ús i el fa servir:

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

## Derivar d'un component

Un document deriva d'un altre component com de qualsevol classe. Els seus propis fills es construeixen després dels de
la base, i les seves línies de propietat assignen el que declara la base:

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

`modal_width: 52` assigna una propietat de la qual la base vincula la seva geometria. Escriure `width: 52` en lloc
d'això assignaria per sobre de la vinculació de la base i llançaria una excepció.

## Components només en Python

Un component sense marcatge és una classe normal en un directori de component, amb el mateix `__init__.py`. Pren
arguments amb nom com qualsevol `Widget`:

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

## Dividir una classe gran en mixins

Una meitat escrita a mà massa gran per a un sol fitxer es divideix per funcionalitats en mòduls
[`Mixin`](../../reference/navkit/widget.md#mixin) (classes de barreja) dins del directori del component. Cadascun
només conté mètodes; l'estat, `keys` i `checks` es queden a la classe.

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

- Els mixins van primer a les bases; la base del marcatge va l'última.
- Un mixin no pot declarar `keys`, `checks`, `enables` ni cap `reactive`/`computed`; això es rebutja en importar-lo.
- Tot mètode `on_*` és `async def`, tant en un mixin com a qualsevol altre lloc.
- Les funcions auxiliars que comparteixen diversos mixins van en un mòdul germà (`helpers.py`), no al `.py` de la
  classe, cosa que seria una importació circular.
- Una classe només en Python dividida (sense `.nml`) rep un `<stem>_surface.pyi` generat que els seus mixins importen
  com a `_Base` sota `TYPE_CHECKING`; l'escriu `navml build`.
