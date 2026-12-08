<!-- source: 2211cbe34092 -->
# Komponentët

Një komponent është një klasë widget-i, e shkruar në shënjim, në Python ose në të dyja. Kjo faqe tregon si
përputhen gjysmat, ku vendosen skedarët dhe si ndërtohen.

## Skedarët

`navml/widgets/dialog/label/` mban një komponent me të dyja gjysmat:

```text
label/
    __init__.py      re-exports Label
    label.nml        the markup half: declarations and children
    label.py         the hand-written half: painting, methods, handlers
    label_nml.py     generated from label.nml -- never edit
    label.pyi        generated type stub -- never edit
```

`from navml.widgets.dialog.label import Label` jep klasën e bashkuar. Gjatë importit, klasa e gjeneruar bëhet baza e
asaj të shkruar me dorë, kështu që `label.py` sheh çdo veti dhe fëmijë që deklaron shënjimi.

Tri format janë të këmbyeshme për këdo që e importon komponentin:

| Forma | Shembull | Kur |
|---|---|---|
| vetëm shënjim | [`Field`](../../reference/navml/widgets/dialog/field/field.md#field) | vetëm deklaron dhe vendos fëmijë |
| vetëm Python | [`CheckBoxes`](../../reference/navml/widgets/dialog/check_boxes/check_boxes.md#checkboxes) | nuk deklaron asgjë që shënjimi do ta thoshte më mirë |
| të dyja | [`Label`](../../reference/navml/widgets/dialog/label/label.md#label), [`Dialog`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialog) | ka fëmijë *dhe* vizaton, ose i duhen metoda |

## Dy gjysmat

Gjysma e shënjimit:

```nml
from navml.widgets.dialog.control import Control

#: A caption that belongs to the control beside it.
Label(Control):
    #: The caption, with one ``~A~`` run marking the letter that reaches it.
    property text: ""

    #: ``left``, ``center`` or ``right``.
    property align: "left"
```

Gjysma e shkruar me dorë emërton të njëjtën klasë dhe të njëjtën bazë si shënjimi, kurrë klasën e gjeneruar:

```python
# label.py
from navkit.screen import Surface
from navml.widgets.dialog.control import Control


class Label(Control):
    """A caption that belongs to the control beside it."""

    def render(self, surface: Surface) -> None:
        surface.draw_text(0, 0, self.text, self.style, self.width)
```

- Një `__init__` i shkruar me dorë thërret së pari `super().__init__(**kwargs)`; pas tij ekziston çdo fëmijë me `id`.
- Vetitë e deklaruara të një komponenti vijnë si argumente me emër: `Label(text="~N~ame", link=entry)`. Një argument
  me emër i panjohur ngre një përjashtim.
- [`Component.built()`](../../reference/navml/component.md#componentbuilt) ekzekutohet pasi të ekzistojë e gjithë
  pema, përfshirë fëmijët e një dokumenti të trashëguar. Mbishkruajeni për punë që ka nevojë për çdo fëmijë, por jo
  për një aplikacion.
- Një veti që e lexojnë shprehjet e shënjimit duhet të deklarohet në shënjim (`property`), jo vetëm në Python.

## Dosjet dhe `__init__.py`

Çdo komponent merr një dosje me emrin e modulit të tij, dhe skedarët e përsërisin atë emër. `__init__.py` i dosjes
e rieksporton klasën:

```python
"""The ``Label`` component."""

from navml.widgets.dialog.label.label import Label

__all__ = ["Label"]
```

Një paketë komponentësh regjistrohet vetë një herë, në `__init__.py` e saj, që shënjimi i saj të gjendet gjatë
importit:

```python
import navml

navml.register(__name__)
```

Komponentët grupohen (`navml/widgets/dialog/`, `navml/widgets/menu/`, `navigator/widgets/manager/`). `__init__.py` i
një grupi mban një docstring dhe asgjë tjetër: importimi i një komponenti nuk duhet të importojë fqinjët e tij,
sepse ndërtimi i një dokumenti importon komponentët që ai përdor.

## Ndërtimi

Pas redaktimit të çdo `.nml`, rigjeneroni. Emërtoni çdo paketë që mban shënjim:

```sh
./venv/bin/python -m navml build navkit navml navigator
./venv/bin/python -m navml build --check navkit navml navigator
```

`--check` nuk shkruan asgjë dhe del me 1 kur një skedar i gjeneruar nuk përputhet më me shënjimin e tij. Cungu `.pyi`
kopjon gjithashtu metodat dhe importet e gjysmës së shkruar me dorë, kështu që redaktimi i `.py` të një komponenti
(ose të një prej mixin-eve të tij) mund ta bëjë atë të vjetëruar: rindërtoni edhe pas kësaj.

- Një skedar i gjeneruar fillon me `# navml: generated` dhe mbishkruhet vetëm nëse fillon kështu.
- Kurrë mos i redaktoni me dorë `*_nml.py` ose `.pyi`; ndërtimi i radhës i zëvendëson.
- `python -m navml build` pa argumente ndërton vetëm paketën e instaluar `navml`.

I njëjti ndërtim është edhe funksion, [`navml.build.build()`](../../reference/navml/build.md#build). Ky shembull
ndërton një komponent në një paketë të përkohshme dhe e përdor:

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

## Trashëgimi nga një komponent

Një dokument trashëgon nga një komponent tjetër si nga çdo klasë. Fëmijët e tij ndërtohen pas atyre të bazës, dhe
rreshtat e tij të vetive caktojnë atë që deklaron baza:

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

`modal_width: 52` cakton një veti nga e cila baza lidh gjeometrinë e saj. Nëse do të shkruanit `width: 52`, do të
caktonit mbi lidhjen e bazës dhe do të ngrihej një përjashtim.

## Komponentët vetëm në Python

Një komponent pa shënjim është një klasë e zakonshme në një dosje komponenti, me të njëjtin `__init__.py`. Ai merr
argumente me emër ashtu si çdo `Widget`:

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

## Ndarja e një klase të madhe në mixin-e

Një gjysmë e shkruar me dorë, shumë e madhe për një skedar, ndahet sipas veçorive në module
[`Mixin`](../../reference/navkit/widget.md#mixin) (klasa përzierëse) në dosjen e komponentit. Secili mban vetëm
metoda; gjendja, `keys` dhe `checks` mbeten në klasë.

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

- Mixin-et vijnë të parët te bazat; baza e shënjimit vjen e fundit.
- Një mixin nuk mund të deklarojë `keys`, `checks`, `enables` ose ndonjë `reactive`/`computed`; kjo refuzohet gjatë
  importit.
- Çdo metodë `on_*` është `async def`, në një mixin si kudo tjetër.
- Ndihmësit që i ndajnë disa mixin-e shkojnë në një modul fqinj (`helpers.py`), jo në `.py` të klasës, gjë që do të
  ishte një cikël importesh.
- Një klasë vetëm në Python e ndarë (pa `.nml`) merr një `<stem>_surface.pyi` të gjeneruar, të cilin mixin-et e saj e
  importojnë si `_Base` nën `TYPE_CHECKING`; e shkruan `navml build`.
