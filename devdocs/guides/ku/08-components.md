<!-- source: 2211cbe34092 -->
# Pêkhate

Pêkhate (component) yek class-a widgetê ye, bi nîşankirinê (markup), bi Python an bi herduyan hatiye nivîsandin. Ev
rûpel dibêje nîv çawa li hev tên, pel diçin ku derê û çawa tên avakirin.

## Pel

`navml/widgets/dialog/label/` pêkhateyekê bi herdu nîvan digire:

```text
label/
    __init__.py      re-exports Label
    label.nml        the markup half: declarations and children
    label.py         the hand-written half: painting, methods, handlers
    label_nml.py     generated from label.nml -- never edit
    label.pyi        generated type stub -- never edit
```

`from navml.widgets.dialog.label import Label` class-a yekkirî dide. Di importê de, class-a çêkirî (generated) dibe
bingeha ya bi destan nivîsandî, ji ber vê `label.py` her taybetmendî û zaroka ku nîşankirin diyar dike dibîne.

Ji bo kesê ku pêkhateyê import dike, sê şikl dikarin şûna hev bigirin:

| Şikl | Mînak | Kengî |
|---|---|---|
| tenê nîşankirin | [`Field`](../../reference/navml/widgets/dialog/field/field.md#field) | ew tenê zarokan diyar dike û datîne |
| tenê Python | [`CheckBoxes`](../../reference/navml/widgets/dialog/check_boxes/check_boxes.md#checkboxes) | tiştekî ku nîşankirin wê baştir bibêje diyar nake |
| herdu | [`Label`](../../reference/navml/widgets/dialog/label/label.md#label), [`Dialog`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialog) | zarokên wê hene *û* xêz dike, an metodan hewce dike |

## Herdu nîv

Nîvê nîşankirinê:

```nml
from navml.widgets.dialog.control import Control

#: A caption that belongs to the control beside it.
Label(Control):
    #: The caption, with one ``~A~`` run marking the letter that reaches it.
    property text: ""

    #: ``left``, ``center`` or ``right``.
    property align: "left"
```

Nîvê bi destan nivîsandî heman class û heman bingehê wekî nîşankirinê bi nav dike, qet ne class-a çêkirî:

```python
# label.py
from navkit.screen import Surface
from navml.widgets.dialog.control import Control


class Label(Control):
    """A caption that belongs to the control beside it."""

    def render(self, surface: Surface) -> None:
        surface.draw_text(0, 0, self.text, self.style, self.width)
```

- `__init__` a bi destan nivîsandî pêşî `super().__init__(**kwargs)` bang dike; piştî wê her zarokeke bi `id` heye.
- Taybetmendiyên diyarkirî yên pêkhateyekê wekî argûmanên keyword tên: `Label(text="~N~ame", link=entry)`.
  Keyword-eke nenas îstîsnayekê davêje.
- [`Component.built()`](../../reference/navml/component.md#componentbuilt) carekê dimeşe gava tevahiya darê,
  zarokên belgeyeke derxistî jî tê de, hebe. Wê ji bo karê ku her zarokê hewce dike lê ne sepanekê override bike.
- Taybetmendiyeke ku îfadeyên nîşankirinê dixwînin divê di nîşankirinê de (`property`) were diyarkirin, ne tenê di
  Python de.

## Peldank û `__init__.py`

Her pêkhate peldankeke bi navê modula xwe digire, û pel wî navî dubare dikin. `__init__.py` a peldankê class-ê ji nû
ve export dike:

```python
"""The ``Label`` component."""

from navml.widgets.dialog.label.label import Label

__all__ = ["Label"]
```

Pakêteke pêkhateyan xwe carekê, di `__init__.py` a xwe de, tomar dike, da ku nîşankirina wê di importê de were
dîtin:

```python
import navml

navml.register(__name__)
```

Pêkhate tên komkirin (`navml/widgets/dialog/`, `navml/widgets/menu/`, `navigator/widgets/manager/`). `__init__.py` a
komekê docstringek digire û tiştekî din na: import kirina pêkhateyekê divê cîranên wê import neke, ji ber ku
avakirina belgeyekê pêkhateyên ku bi kar tîne import dike.

## Avakirin

Piştî guherandina her `.nml`, ji nû ve çêke. Her pakêta ku nîşankirinê digire bi nav bike:

```sh
./venv/bin/python -m navml build navkit navml navigator
./venv/bin/python -m navml build --check navkit navml navigator
```

`--check` tiştekî nanivîse û gava pelekî çêkirî êdî li nîşankirina xwe nayê bi 1 derdikeve. Stub-a `.pyi` metod û
importên nîvê bi destan nivîsandî jî kopî dike, ji ber vê guherandina `.py` a pêkhateyekê (an yek ji mixinên wê) jî
dikare wê kevn bike: piştî wê jî ji nû ve ava bike.

- Pelekî çêkirî bi `# navml: generated` dest pê dike û tenê gava wisa dest pê bike tê nivîsandin li ser.
- Qet `*_nml.py` an `.pyi` bi destan neguherîne; avakirina din şûna wan digire.
- `python -m navml build` a tazî tenê pakêta `navml` a sazkirî ava dike.

Heman avakirin fonksiyonek e jî, [`navml.build.build()`](../../reference/navml/build.md#build). Ev pêkhateyekê di
pakêteke yekcar de ava dike û bi kar tîne:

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

## Derxistin ji pêkhateyekê

Belgeyek wekî her class-ê ji pêkhateyeke din tê derxistin. Zarokên wê yên xwe piştî yên bingehê tên avakirin, û
rêzên taybetmendiyên wê tiştê ku bingeh diyar dike datînin:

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

`modal_width: 52` nirxê dide taybetmendiyeke ku bingeh geometriya xwe jê girê dide. Nivîsandina `width: 52` li şûna
wê dê li ser girêdana bingehê nirx bide û îstîsnayekê bavêje.

## Pêkhateyên tenê Python

Pêkhateyeke bê nîşankirin class-eke asayî ye di peldankeke pêkhateyê de, bi heman `__init__.py`. Ew argûmanên keyword
wekî her `Widget` digire:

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

## Parçekirina class-eke mezin bo mixinan

Nîvekî bi destan nivîsandî ku ji bo pelekî pir mezin e li gorî fonksiyonê tê parçekirin bo modulên
[`Mixin`](../../reference/navkit/widget.md#mixin) di peldanka pêkhateyê de. Her yek tenê metodan digire; rewş, `keys`
û `checks` di class-ê de dimînin.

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

- Mixin di nav bingehan de pêşî tên; bingeha nîşankirinê dawî tê.
- Mixin nikare `keys`, `checks`, `enables` an tu `reactive`/`computed` diyar bike; ev di importê de tê redkirin.
- Her metoda `on_*` `async def` e, di mixinekê de jî wekî li her derê.
- Alîkarên ku çend mixin parve dikin di modulekê hevalbir (`helpers.py`) de ne, ne di `.py` a class-ê de, ku dê
  bibe xeleka importê (import cycle).
- Class-eke tenê Python a parçekirî (bê `.nml`) `<stem>_surface.pyi`-yeke çêkirî digire ku mixinên wê di bin
  `TYPE_CHECKING` de wekî `_Base` import dikin; `navml build` wê dinivîse.
