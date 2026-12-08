<!-- source: 2211cbe34092 -->
# Komponendid

Komponent on üks vidinaklass, kirjutatud märgistuses, Pythonis või mõlemas. See leht räägib, kuidas pooled kokku
sobivad, kuhu failid lähevad ja kuidas neid ehitada.

## Failid

`navml/widgets/dialog/label/` sisaldab mõlema poolega komponenti:

```text
label/
    __init__.py      re-exports Label
    label.nml        the markup half: declarations and children
    label.py         the hand-written half: painting, methods, handlers
    label_nml.py     generated from label.nml -- never edit
    label.pyi        generated type stub -- never edit
```

`from navml.widgets.dialog.label import Label` annab liidetud klassi. Importimisel saab genereeritud klassist käsitsi
kirjutatud klassi baas, nii et `label.py` näeb iga omadust ja alamvidinat, mille märgistus deklareerib.

Kolm kuju on komponendi importija jaoks omavahel asendatavad:

| Kuju | Näide | Millal |
|---|---|---|
| ainult märgistus | [`Field`](../../reference/navml/widgets/dialog/field/field.md#field) | see ainult deklareerib ja paigutab alamvidinaid |
| ainult Python | [`CheckBoxes`](../../reference/navml/widgets/dialog/check_boxes/check_boxes.md#checkboxes) | see ei deklareeri midagi, mida märgistus paremini ütleks |
| mõlemad | [`Label`](../../reference/navml/widgets/dialog/label/label.md#label), [`Dialog`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialog) | sel on alamvidinad *ja* see joonistab või vajab meetodeid |

## Kaks poolt

Märgistuse pool:

```nml
from navml.widgets.dialog.control import Control

#: A caption that belongs to the control beside it.
Label(Control):
    #: The caption, with one ``~A~`` run marking the letter that reaches it.
    property text: ""

    #: ``left``, ``center`` or ``right``.
    property align: "left"
```

Käsitsi kirjutatud pool nimetab sama klassi ja sama baasi mis märgistus, mitte kunagi genereeritud klassi:

```python
# label.py
from navkit.screen import Surface
from navml.widgets.dialog.control import Control


class Label(Control):
    """A caption that belongs to the control beside it."""

    def render(self, surface: Surface) -> None:
        surface.draw_text(0, 0, self.text, self.style, self.width)
```

- Käsitsi kirjutatud `__init__` kutsub kõigepealt `super().__init__(**kwargs)`; pärast seda on olemas iga `id`-ga
  alamvidin.
- Komponendi deklareeritud omadused saabuvad nimeliste argumentidena: `Label(text="~N~ame", link=entry)`. Tundmatu
  nimeline argument tõstatab erindi.
- [`Component.built()`](../../reference/navml/component.md#componentbuilt) käivitub, kui kogu puu, sealhulgas tuletatud
  dokumendi alamvidinad, on olemas. Kirjutage see üle töö jaoks, mis vajab kõiki alamvidinaid, aga mitte rakendust.
- Omadus, mida märgistuse avaldised loevad, peab olema deklareeritud märgistuses (`property`), mitte ainult Pythonis.

## Kataloogid ja `__init__.py`

Iga komponent saab oma mooduli järgi nimetatud kataloogi ja failid kordavad seda nime. Kataloogi `__init__.py`
ekspordib klassi edasi:

```python
"""The ``Label`` component."""

from navml.widgets.dialog.label.label import Label

__all__ = ["Label"]
```

Komponentide pakett registreerib end üks kord, oma `__init__.py` failis, nii et selle märgistus leitakse importimisel:

```python
import navml

navml.register(__name__)
```

Komponendid on rühmitatud (`navml/widgets/dialog/`, `navml/widgets/menu/`, `navigator/widgets/manager/`). Rühma
`__init__.py` sisaldab dokumentatsioonistringi ja mitte midagi muud: ühe komponendi importimine ei tohi importida selle
naabreid, sest dokumendi ehitamine impordib komponendid, mida see kasutab.

## Ehitamine

Pärast mis tahes `.nml`-faili muutmist genereerige uuesti. Nimetage iga pakett, milles on märgistust:

```sh
./venv/bin/python -m navml build navkit navml navigator
./venv/bin/python -m navml build --check navkit navml navigator
```

`--check` ei kirjuta midagi ja lõpetab koodiga 1, kui genereeritud fail ei vasta enam oma märgistusele. `.pyi`-tüübifail
kopeerib ka käsitsi kirjutatud poole meetodid ja impordid, nii et komponendi `.py`-faili (või mõne selle mixini)
muutmine võib samuti muuta selle aegunuks: ehitage ka pärast seda uuesti.

- Genereeritud fail algab reaga `# navml: generated` ja kirjutatakse üle ainult siis, kui see nii algab.
- Ärge kunagi muutke faile `*_nml.py` ega `.pyi` käsitsi; järgmine ehitus asendab need.
- Paljas `python -m navml build` ehitab ainult paigaldatud `navml` paketi.

Sama ehitus on ka funktsioon, [`navml.build.build()`](../../reference/navml/build.md#build). See ehitab komponendi
ühekordses paketis ja kasutab seda:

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

## Komponendist tuletamine

Dokument tuletatakse teisest komponendist nagu iga klass. Selle enda alamvidinad ehitatakse pärast baasi omi ja selle
omaduste read seavad seda, mida baas deklareerib:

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

`modal_width: 52` omistab omaduse, millest baas oma geomeetria seob. Kui kirjutada selle asemel `width: 52`, omistataks
see baasi sidumise üle ja tõstatataks erind.

## Ainult Pythonis kirjutatud komponendid

Märgistuseta komponent on tavaline klass komponendi kataloogis, sama `__init__.py`-ga. See võtab nimelisi argumente
nagu iga `Widget`:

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

## Suure klassi jagamine mixiniteks

Käsitsi kirjutatud pool, mis on ühe faili jaoks liiga suur, jagatakse funktsioonide kaupa
[`Mixin`](../../reference/navkit/widget.md#mixin)-mooduliteks komponendi kataloogis. Igaüks sisaldab ainult meetodeid;
olek, `keys` ja `checks` jäävad klassi.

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

- Mixinid tulevad baaside loendis esimesena; märgistuse baas tuleb viimasena.
- Mixin ei tohi deklareerida `keys`, `checks`, `enables` ega ühtki `reactive`/`computed` väärtust; see lükatakse
  importimisel tagasi.
- Iga `on_*` meetod on `async def`, nii mixinis kui kõikjal mujal.
- Abifunktsioonid, mida mitu mixinit jagavad, lähevad naabermoodulisse (`helpers.py`), mitte klassi `.py`-faili, mis
  tekitaks impordiringi.
- Jagatud ainult Pythonis kirjutatud klass (ilma `.nml`-failita) saab genereeritud faili `<stem>_surface.pyi`, mida selle
  mixinid impordivad `TYPE_CHECKING` all kui `_Base`; selle kirjutab `navml build`.
