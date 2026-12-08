<!-- source: 2211cbe34092 -->
# Mga component

Ang component ay iisang widget class, na isinulat sa markup, sa Python, o sa pareho. Tinatalakay ng pahinang ito kung
paano nagtutugma ang dalawang kalahati, saan inilalagay ang mga file at paano sila bina-build.

## Ang mga file

Ang `navml/widgets/dialog/label/` ay naglalaman ng isang component na may parehong kalahati:

```text
label/
    __init__.py      re-exports Label
    label.nml        the markup half: declarations and children
    label.py         the hand-written half: painting, methods, handlers
    label_nml.py     generated from label.nml -- never edit
    label.pyi        generated type stub -- never edit
```

Ibinibigay ng `from navml.widgets.dialog.label import Label` ang pinagsamang class. Sa pag-import, nagiging base ng
kalahating sinulat ng kamay ang generated na class, kaya nakikita ng `label.py` ang bawat property at anak na
idinedeklara ng markup.

Mapagpapalit ang tatlong hugis para sa sinumang nag-i-import ng component:

| Hugis | Halimbawa | Kailan |
|---|---|---|
| markup lamang | [`Field`](../../reference/navml/widgets/dialog/field/field.md#field) | nagdedeklara at naglalagay lamang ito ng mga anak |
| Python lamang | [`CheckBoxes`](../../reference/navml/widgets/dialog/check_boxes/check_boxes.md#checkboxes) | wala itong idinedeklara na mas mahusay sanang sasabihin ng markup |
| pareho | [`Label`](../../reference/navml/widgets/dialog/label/label.md#label), [`Dialog`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialog) | mayroon itong mga anak *at* nagpi-paint, o nangangailangan ng mga method |

## Ang dalawang kalahati

Ang kalahating markup:

```nml
from navml.widgets.dialog.control import Control

#: A caption that belongs to the control beside it.
Label(Control):
    #: The caption, with one ``~A~`` run marking the letter that reaches it.
    property text: ""

    #: ``left``, ``center`` or ``right``.
    property align: "left"
```

Pinangangalanan ng kalahating sinulat ng kamay ang parehong class at ang parehong base gaya ng markup, hindi kailanman
ang generated na class:

```python
# label.py
from navkit.screen import Surface
from navml.widgets.dialog.control import Control


class Label(Control):
    """A caption that belongs to the control beside it."""

    def render(self, surface: Surface) -> None:
        surface.draw_text(0, 0, self.text, self.style, self.width)
```

- Tinatawag muna ng isang `__init__` na sinulat ng kamay ang `super().__init__(**kwargs)`; umiiral na ang bawat anak na
  may `id` pagkatapos nito.
- Dumarating bilang mga keyword argument ang mga idineklarang property ng component:
  `Label(text="~N~ame", link=entry)`. Nagre-raise ng exception ang hindi kilalang keyword.
- Tumatakbo ang [`Component.built()`](../../reference/navml/component.md#componentbuilt) kapag umiiral na ang buong
  puno, kasama ang mga anak ng isang derived na dokumento. I-override ito para sa gawaing nangangailangan ng bawat anak
  pero hindi ng isang application.
- Ang property na binabasa ng mga expression ng markup ay kailangang idineklara sa markup (`property`), hindi lamang sa
  Python.

## Mga direktoryo at `__init__.py`

Bawat component ay may direktoryong ipinangalan sa module nito, at inuulit ng mga file ang pangalang iyon. Nire-re-export
ng `__init__.py` ng direktoryo ang class:

```python
"""The ``Label`` component."""

from navml.widgets.dialog.label.label import Label

__all__ = ["Label"]
```

Nirerehistro ng isang package ng mga component ang sarili nito nang isang beses, sa sarili nitong `__init__.py`, para
matagpuan ang markup nito sa pag-import:

```python
import navml

navml.register(__name__)
```

Nakapangkat ang mga component (`navml/widgets/dialog/`, `navml/widgets/menu/`, `navigator/widgets/manager/`). Ang
`__init__.py` ng isang pangkat ay may docstring lamang at wala nang iba: ang pag-import ng isang component ay hindi
dapat mag-import ng mga kapitbahay nito, dahil ini-import ng pag-build ng isang dokumento ang mga component na
ginagamit nito.

## Pag-build

Pagkatapos i-edit ang anumang `.nml`, mag-generate muli. Pangalanan ang bawat package na may markup:

```sh
./venv/bin/python -m navml build navkit navml navigator
./venv/bin/python -m navml build --check navkit navml navigator
```

Walang isinusulat ang `--check` at lumalabas ito nang may 1 kapag hindi na tumutugma ang isang generated na file sa
markup nito. Kinokopya rin ng `.pyi` stub ang mga method at import ng kalahating sinulat ng kamay, kaya ang pag-edit
ng `.py` ng isang component (o ng isa sa mga mixin nito) ay maaari ring magpaluma rito: mag-build muli pagkatapos noon
din.

- Nagsisimula ang generated na file sa `# navml: generated` at ino-overwrite lamang ito kung ganoon nga.
- Huwag kailanman i-edit ang `*_nml.py` o `.pyi` nang manu-mano; papalitan sila ng susunod na build.
- Ang bare na `python -m navml build` ay nagbi-build lamang ng naka-install na package na `navml`.

Ang parehong build ay isang function, ang [`navml.build.build()`](../../reference/navml/build.md#build). Nagbi-build
ito ng component sa isang pansamantalang package at ginagamit ito:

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

## Pagmula sa isang component

Nagmumula ang isang dokumento sa ibang component gaya ng anumang class. Binubuo ang sarili nitong mga anak pagkatapos
ng sa base, at sine-set ng mga linya ng property nito ang idinedeklara ng base:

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

Ina-assign ng `modal_width: 52` ang isang property na pinagmumulan ng base ng binding ng geometry nito. Kung isusulat
ang `width: 52` sa halip, ia-assign ito sa ibabaw ng binding ng base at magre-raise ng exception.

## Mga component na Python lamang

Ang component na walang markup ay isang karaniwang class sa isang direktoryo ng component, na may parehong
`__init__.py`. Tumatanggap ito ng mga keyword argument gaya ng anumang `Widget`:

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

## Paghahati ng malaking class sa mga mixin

Ang kalahating sinulat ng kamay na masyadong malaki para sa isang file ay hinahati ayon sa feature sa mga module na
[`Mixin`](../../reference/navkit/widget.md#mixin) sa direktoryo ng component. Mga method lamang ang laman ng bawat isa;
nananatili sa class ang state, ang `keys` at ang `checks`.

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

- Nauuna ang mga mixin sa mga base; huli ang base ng markup.
- Hindi maaaring magdeklara ang isang mixin ng `keys`, `checks`, `enables` o anumang `reactive`/`computed`;
  tinatanggihan iyon sa pag-import.
- Bawat method na `on_*` ay `async def`, sa mixin man o saanman.
- Ang mga helper na pinagsasaluhan ng ilang mixin ay inilalagay sa isang kapatid na module (`helpers.py`), hindi sa
  `.py` ng class, na magiging isang import cycle.
- Ang hinating class na Python lamang (walang `.nml`) ay nakakakuha ng generated na `<stem>_surface.pyi` na
  ini-import ng mga mixin nito bilang `_Base` sa ilalim ng `TYPE_CHECKING`; isinusulat ito ng `navml build`.
