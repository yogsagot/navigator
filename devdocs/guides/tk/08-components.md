<!-- source: 2211cbe34092 -->
# Komponentler

Komponent belgilemede, Python-da ýa-da ikisinde hem ýazylan bir widjet klasydyr. Bu sahypa ýarymlaryň nähili gabat
gelýändigini, faýllaryň nirä goýulýandygyny we olary nähili gurnamalydygyny düşündirýär.

## Faýllar

`navml/widgets/dialog/label/` iki ýarymy hem bolan komponenti saklaýar:

```text
label/
    __init__.py      re-exports Label
    label.nml        the markup half: declarations and children
    label.py         the hand-written half: painting, methods, handlers
    label_nml.py     generated from label.nml -- never edit
    label.pyi        generated type stub -- never edit
```

`from navml.widgets.dialog.label import Label` birleşdirilen klasy berýär. Import edilende döredilen klas el bilen
ýazylan klasyň esasy klasy bolýar, şonuň üçin `label.py` belgilemäniň yglan edýän her häsiýetini we çagasyny görýär.

Komponenti import edýän üçin üç görnüş biri-biriniň ornuny tutup bilýär:

| Görnüş | Mysal | Haçan |
|---|---|---|
| diňe belgileme | [`Field`](../../reference/navml/widgets/dialog/field/field.md#field) | ol diňe yglan edýär we çagalary ýerleşdirýär |
| diňe Python | [`CheckBoxes`](../../reference/navml/widgets/dialog/check_boxes/check_boxes.md#checkboxes) | ol belgilemäniň has gowy aýtjak hiç zadyny yglan etmeýär |
| ikisi hem | [`Label`](../../reference/navml/widgets/dialog/label/label.md#label), [`Dialog`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialog) | onuň çagalary bar *we* ol çyzýar, ýa-da metodlar gerek |

## Iki ýarym

Belgileme ýarymy:

```nml
from navml.widgets.dialog.control import Control

#: A caption that belongs to the control beside it.
Label(Control):
    #: The caption, with one ``~A~`` run marking the letter that reaches it.
    property text: ""

    #: ``left``, ``center`` or ``right``.
    property align: "left"
```

El bilen ýazylan ýarym, belgilemedäki ýaly, şol bir klasy we şol bir esasy klasy atlandyrýar, hiç haçan döredilen
klasy däl:

```python
# label.py
from navkit.screen import Surface
from navml.widgets.dialog.control import Control


class Label(Control):
    """A caption that belongs to the control beside it."""

    def render(self, surface: Surface) -> None:
        surface.draw_text(0, 0, self.text, self.style, self.width)
```

- El bilen ýazylan `__init__` ilki `super().__init__(**kwargs)` çagyrýar; ondan soň `id`-li her çaga bar.
- Komponentiň yglan edilen häsiýetleri açar sözli argumentler bolup gelýär: `Label(text="~N~ame", link=entry)`.
  Näbelli açar söz kadadan çykma döredýär.
- [`Component.built()`](../../reference/navml/component.md#componentbuilt) bütin agaç, önüm resminamanyň çagalary hem
  şol sanda, bar bolanda bir gezek işleýär. Her çaga gerek bolan, ýöne programma gerek bolmadyk iş üçin ony täzeden
  kesgitläň.
- Belgilemäniň aňlatmalarynyň okaýan häsiýeti diňe Python-da däl, belgilemede (`property`) yglan edilmeli.

## Bukjalar we `__init__.py`

Her komponent öz modulynyň adyny göterýän bukja alýar, faýllar hem şol ady gaýtalaýar. Bukjanyň `__init__.py`-ı klasy
gaýtadan eksport edýär:

```python
"""The ``Label`` component."""

from navml.widgets.dialog.label.label import Label

__all__ = ["Label"]
```

Komponentler paketi özüni öz `__init__.py`-ında bir gezek hasaba alýar, şonda onuň belgilemesi import edilende
tapylýar:

```python
import navml

navml.register(__name__)
```

Komponentler toparlara bölünýär (`navml/widgets/dialog/`, `navml/widgets/menu/`, `navigator/widgets/manager/`).
Toparyň `__init__.py`-ı docstring-i saklaýar we başga hiç zady: bir komponenti import etmek onuň goňşularyny import
etmeli däl, sebäbi resminamany gurnamak onuň ulanýan komponentlerini import edýär.

## Gurnamak

Islendik `.nml` redaktirlenenden soň täzeden dörediň. Belgilemesi bolan her paketi atlandyryň:

```sh
./venv/bin/python -m navml build navkit navml navigator
./venv/bin/python -m navml build --check navkit navml navigator
```

`--check` hiç zat ýazmaýar we döredilen faýl belgilemesine indi gabat gelmese 1 bilen çykýar. `.pyi` stub-y el bilen
ýazylan ýarymyň metodlaryny we importlaryny hem göçürýär, şonuň üçin komponentiň `.py`-yny (ýa-da onuň garyndylarynyň
(mixin) birini) redaktirlemek hem ony köneltip biler: şondan soň hem täzeden gurnaň.

- Döredilen faýl `# navml: generated` bilen başlaýar we diňe şeýle başlasa üstünden ýazylýar.
- `*_nml.py` ýa-da `.pyi` faýllaryny hiç haçan el bilen redaktirlemäň; indiki gurnama olary çalşyrýar.
- Ýalaňaç `python -m navml build` diňe gurnalan `navml` paketini gurnaýar.

Şol bir gurnama funksiýa hökmünde hem bar: [`navml.build.build()`](../../reference/navml/build.md#build). Şu mysal
komponenti wagtlaýyn paketde gurnaýar we ulanýar:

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

## Komponentden önmek

Resminama başga bir komponentden islendik klas ýaly önýär. Onuň öz çagalary esasyňkylardan soň gurulýar, häsiýet
setirleri bolsa esasyň yglan edýän zatlaryny belleýär:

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

`modal_width: 52` esasyň öz geometriýasyny baglaýan häsiýetine baha berýär. Onuň ýerine `width: 52` ýazmak esasyň
baglamasynyň üstünden baha berip, kadadan çykma döreder.

## Diňe Python komponentleri

Belgilemesiz komponent komponent bukjasyndaky adaty klasdyr, şol bir `__init__.py` bilen. Ol açar sözli argumentleri
islendik `Widget` ýaly alýar:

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

## Uly klasy garyndylara bölmek

Bir faýla sygmaýan uly el bilen ýazylan ýarym aýratynlyklar boýunça komponent bukjasyndaky
[`Mixin`](../../reference/navkit/widget.md#mixin) modullaryna bölünýär. Olaryň her biri diňe metodlary saklaýar;
ýagdaý, `keys` we `checks` klasda galýar.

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

- Esasy klaslaryň arasynda garyndylar birinji gelýär; belgilemäniň esasy klasy iň soňky.
- Garyndy `keys`, `checks`, `enables` ýa-da hiç bir `reactive`/`computed` yglan edip bilmez; import wagtynda bu ret
  edilýär.
- Her `on_*` metody, islendik ýerdäki ýaly, garyndyda hem `async def`.
- Birnäçe garyndynyň paýlaşýan kömekçi funksiýalary klasyň `.py`-ynda däl-de, goňşy modulda (`helpers.py`) durýar,
  ýogsam import aýlawy bolardy.
- Bölünen diňe Python klasy (`.nml`-siz) döredilen `<stem>_surface.pyi` alýar, onuň garyndylary ony `TYPE_CHECKING`
  astynda `_Base` hökmünde import edýär; ony `navml build` ýazýar.
