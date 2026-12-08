<!-- source: 2211cbe34092 -->
# Komponenti

Komponents ir vīna lūgreika klase, raksteita īzeimēšonā, Python voi obejuos. Itei lopa apraksta, kai obejis pusis
sadorbojās, kur īt faili i kai jūs byuvēt.

## Faili

`navml/widgets/dialog/label/` ītur komponentu ar obejom pusem:

```text
label/
    __init__.py      re-exports Label
    label.nml        the markup half: declarations and children
    label.py         the hand-written half: painting, methods, handlers
    label_nml.py     generated from label.nml -- never edit
    label.pyi        generated type stub -- never edit
```

`from navml.widgets.dialog.label import Label` dūd apvīnuotū klasi. Importejūt ģenerātuo klase kliust par ar rūku
raksteituos klasis bazi, tuoleļ `label.py` redz kotru eipašeibu i bārnu, kuru deklarej īzeimēšona.

Tam, kurs komponentu importej, vysys treis formys ir savstarpeji aizvītojamys:

| Forma | Pīmārs | Kod |
|---|---|---|
| tik īzeimēšona | [`Field`](../../reference/navml/widgets/dialog/field/field.md#field) | jis tik deklarej i izvītoj bārnus |
| tik Python | [`CheckBoxes`](../../reference/navml/widgets/dialog/check_boxes/check_boxes.md#checkboxes) | jis nadeklarej nikuo, kū īzeimēšona pasaceitu lobuok |
| obejis | [`Label`](../../reference/navml/widgets/dialog/label/label.md#label), [`Dialog`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialog) | jam ir bārni *i* jis zeimej, voi jam vajag metožu |

## Obejis pusis

Īzeimēšonys puse:

```nml
from navml.widgets.dialog.control import Control

#: A caption that belongs to the control beside it.
Label(Control):
    #: The caption, with one ``~A~`` run marking the letter that reaches it.
    property text: ""

    #: ``left``, ``center`` or ``right``.
    property align: "left"
```

Ar rūku raksteituo puse nūsauc tū pošu klasi i tū pošu bazi, kai īzeimēšona, nikod na ģenerātū klasi:

```python
# label.py
from navkit.screen import Surface
from navml.widgets.dialog.control import Control


class Label(Control):
    """A caption that belongs to the control beside it."""

    def render(self, surface: Surface) -> None:
        surface.draw_text(0, 0, self.text, self.style, self.width)
```

- Ar rūku raksteits `__init__` vyspyrms izsauc `super().__init__(**kwargs)`; piec tuo ir kotrs bārns ar `id`.
- Komponenta deklarātuos eipašeibys atīt kai atslāgvuordu argumenti: `Label(text="~N~ame", link=entry)`. Nazynoms
  atslāgvuords izraisa izjāmumu.
- [`Component.built()`](../../reference/navml/component.md#componentbuilt) dorbojās vīnu reizi, kod ir vyss kūks, ari
  atvasynuota dokumenta bārni. Puorrakstit jū dorbam, kuram vajag kotra bārna, bet navajag lītuotnis.
- Eipašeibu, kuru lasa īzeimēšonys izteiksmis, juodeklarej īzeimēšonā (`property`), na tik Python kodā.

## Direktorejis i `__init__.py`

Kotrs komponents daboun direktoreju, nūsauktu juo moduļa vuordā, i faili atkuortoj itū vuordu. Direktorejis
`__init__.py` atkuortuoti eksportej klasi:

```python
"""The ``Label`` component."""

from navml.widgets.dialog.label.label import Label

__all__ = ["Label"]
```

Komponentu pakotne registrejās vīnu reizi, sovā `__init__.py`, kab importejūt atrostu juos īzeimēšonu:

```python
import navml

navml.register(__name__)
```

Komponenti ir grupāti (`navml/widgets/dialog/`, `navml/widgets/menu/`, `navigator/widgets/manager/`). Grupys
`__init__.py` ītur dokumentacejis virkni i nikuo cyta: vīna komponenta imports nadreikst importēt juo kaimiņus, jo
dokumenta byuvēšona importej komponentus, kurus jis lītoj.

## Byuvēšona

Piec kotra `.nml` lobuošonys ģenerejit vēļreiz. Nūsaucit kotru pakotni, kurā ir īzeimēšona:

```sh
./venv/bin/python -m navml build navkit navml navigator
./venv/bin/python -m navml build --check navkit navml navigator
```

`--check` nikuo naroksta i beidz ar kodu 1, kod ģenerāts fails vairs naatbylst sovai īzeimēšonai. `.pyi` stubs
puorkopej ari ar rūku raksteituos pusis metodis i importus, tuoleļ komponenta `.py` (voi kura nu juo pīmaisejumu jeb mixin) lobuošona
jū ari var padareit nūvacuojušu: ari piec tuo byuvejit vēļreiz.

- Ģenerāts fails suocās ar `# navml: generated` i tyka puorrakstāts tik tod, ka tai suocās.
- Nikod nalobuojit `*_nml.py` voi `.pyi` ar rūku; nuokamuo byuvēšona jūs aizvītoj.
- Tukšs `python -m navml build` byuvej tik instalātū `navml` pakotni.

Tei pati byuvēšona ir funkceja, [`navml.build.build()`](../../reference/navml/build.md#build). Itys pīmārs byuvej
komponentu īslaiceigā pakotnē i jū lītoj:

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

## Atvasynuošona nu komponenta

Dokuments atvasynoj nu cyta komponenta kai jebkura klase. Juo pošys bārni tyka byuvāti piec bazis bārnim, a juo
eipašeibu rindys īstoda tū, kū deklarej baze:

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

`modal_width: 52` pīškir eipašeibu, nu kuruos baze pīsaista sovu geometreju. Kab vītā rakstātu `width: 52`, tys
pīškiertu par bazis pīsaisti i izraiseitu izjāmumu.

## Komponenti tik Python kodā

Komponents bez īzeimēšonys ir parosta klase komponenta direktorejā, ar taidu pošu `__init__.py`. Jis jam
atslāgvuordu argumentus tai pat, kai jebkurs `Widget`:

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

## Lelys klasis sadaleišona pīmaisejumūs

Ar rūku raksteituo puse, kura ir par lelu vīnam failam, tyka sadaleita piec funkcejom
[`Mixin`](../../reference/navkit/widget.md#mixin) modulūs komponenta direktorejā. Kotrs ītur tik metodis; stuovūklis,
`keys` i `checks` palīk klasē.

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

- Pīmaisejumi bazu sarokstā īt pyrmī; īzeimēšonys baze īt pādejuo.
- Pīmaisejums nadreikst deklarēt `keys`, `checks`, `enables` voi kaidu `reactive`/`computed`; tū atraida importejūt.
- Kotra `on_*` metode ir `async def`, pīmaisejumā tai pat kai vysur.
- Paleigfunkcejis, kuruos lītoj vairuoki pīmaisejumi, īt bruoļa modulī (`helpers.py`), na klasis `.py` failā, kas
  radeitu importu ciklu.
- Sadaleita klase tik Python kodā (bez `.nml`) daboun ģenerātu `<stem>_surface.pyi`, kuru juos pīmaisejumi importej
  kai `_Base` zam `TYPE_CHECKING`; tū roksta `navml build`.
