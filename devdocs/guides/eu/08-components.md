<!-- source: 2211cbe34092 -->
# Osagaiak

Osagai bat widget-klase bakar bat da, markaketan, Python-en edo bietan idatzia. Orri honek azaltzen du erdiak nola
egokitzen diren, fitxategiak non jartzen diren eta nola eraikitzen diren.

## Fitxategiak

`navml/widgets/dialog/label/` karpetak bi erdiak dituen osagai bat dauka:

```text
label/
    __init__.py      re-exports Label
    label.nml        the markup half: declarations and children
    label.py         the hand-written half: painting, methods, handlers
    label_nml.py     generated from label.nml -- never edit
    label.pyi        generated type stub -- never edit
```

`from navml.widgets.dialog.label import Label` lerroak klase batua ematen du. Inportatzean, sortutako klasea eskuz
idatzitakoaren oinarri bihurtzen da; beraz, `label.py` fitxategiak markaketak deklaratzen dituen propietate eta haur
guztiak ikusten ditu.

Hiru formak elkarren ordezkagarriak dira osagaia inportatzen duenarentzat:

| Forma | Adibidea | Noiz |
|---|---|---|
| markaketa soilik | [`Field`](../../reference/navml/widgets/dialog/field/field.md#field) | haurrak deklaratu eta kokatu besterik ez du egiten |
| Python soilik | [`CheckBoxes`](../../reference/navml/widgets/dialog/check_boxes/check_boxes.md#checkboxes) | markaketak hobeto esango lukeen ezer ez du deklaratzen |
| biak | [`Label`](../../reference/navml/widgets/dialog/label/label.md#label), [`Dialog`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialog) | haurrak ditu *eta* margotu egiten du, edo metodoak behar ditu |

## Bi erdiak

Markaketa-erdia:

```nml
from navml.widgets.dialog.control import Control

#: A caption that belongs to the control beside it.
Label(Control):
    #: The caption, with one ``~A~`` run marking the letter that reaches it.
    property text: ""

    #: ``left``, ``center`` or ``right``.
    property align: "left"
```

Eskuz idatzitako erdiak markaketaren klase eta oinarri berberak izendatzen ditu, inoiz ez sortutako klasea:

```python
# label.py
from navkit.screen import Surface
from navml.widgets.dialog.control import Control


class Label(Control):
    """A caption that belongs to the control beside it."""

    def render(self, surface: Surface) -> None:
        surface.draw_text(0, 0, self.text, self.style, self.width)
```

- Eskuz idatzitako `__init__` batek `super().__init__(**kwargs)` deitzen du lehenik; horren ondoren badago `id` bat
  duen haur oro.
- Osagai baten deklaratutako propietateak gako-argumentu gisa iristen dira: `Label(text="~N~ame", link=entry)`.
  Gako-argumentu ezezagun batek salbuespena jaurtitzen du.
- [`Component.built()`](../../reference/navml/component.md#componentbuilt) metodoa zuhaitz osoa existitzen denean
  exekutatzen da, eratorritako dokumentu baten haurrak barne. Gainidatzi haur guztiak behar dituen baina aplikaziorik
  behar ez duen lanerako.
- Markaketaren adierazpenek irakurtzen duten propietatea markaketan deklaratu behar da (`property`), ez Python-en
  bakarrik.

## Karpetak eta `__init__.py`

Osagai bakoitzak bere moduluaren izeneko karpeta bat du, eta fitxategiek izen hori errepikatzen dute. Karpetaren
`__init__.py` fitxategiak klasea berresportatzen du:

```python
"""The ``Label`` component."""

from navml.widgets.dialog.label.label import Label

__all__ = ["Label"]
```

Osagai-pakete batek bere burua behin erregistratzen du, bere `__init__.py` fitxategian, inportatzean haren markaketa
aurki dadin:

```python
import navml

navml.register(__name__)
```

Osagaiak taldeetan biltzen dira (`navml/widgets/dialog/`, `navml/widgets/menu/`, `navigator/widgets/manager/`).
Talde baten `__init__.py` fitxategiak docstring bat dauka, eta beste ezer ez: osagai bat inportatzeak ez ditu haren
auzokideak inportatu behar, dokumentu bat eraikitzeak erabiltzen dituen osagaiak inportatzen dituelako.

## Eraikitzea

Edozein `.nml` editatu ondoren, sortu berriro. Izendatu markaketa duen pakete oro:

```sh
./venv/bin/python -m navml build navkit navml navigator
./venv/bin/python -m navml build --check navkit navml navigator
```

`--check` aukerak ez du ezer idazten, eta 1 kodearekin irteten da sortutako fitxategi bat bere markaketarekin bat ez
datorrenean. `.pyi` stub-ak eskuz idatzitako erdiaren metodoak eta inportazioak ere kopiatzen ditu; beraz, osagai
baten `.py` fitxategia (edo haren mixinetako bat) editatzeak ere zaharkitu dezake: eraiki berriro horren ondoren ere.

- Sortutako fitxategi bat `# navml: generated` lerroarekin hasten da, eta hala hasten bada bakarrik gainidazten da.
- Ez editatu inoiz `*_nml.py` edo `.pyi` fitxategiak eskuz; hurrengo eraikitzeak ordezten ditu.
- `python -m navml build` soilak instalatutako `navml` paketea bakarrik eraikitzen du.

Eraikitze bera funtzio bat ere bada, [`navml.build.build()`](../../reference/navml/build.md#build). Adibide honek
osagai bat eraikitzen du behin-behineko pakete batean, eta erabili egiten du:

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

## Osagai batetik eratortzea

Dokumentu bat beste osagai batetik eratortzen da, edozein klase bezala. Haren haurrak oinarriarenen ondoren eraikitzen
dira, eta haren propietate-lerroek oinarriak deklaratzen duena ezartzen dute:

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

`modal_width: 52` lerroak oinarriak bere geometria lotzeko erabiltzen duen propietate bat esleitzen du. Horren ordez
`width: 52` idazteak oinarriaren loturaren gainean esleituko luke, eta salbuespena jaurtiko luke.

## Python soileko osagaiak

Markaketarik gabeko osagai bat osagai-karpeta bateko klase arrunt bat da, `__init__.py` berberarekin. Gako-argumentuak
edozein `Widget` klasek bezala hartzen ditu:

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

## Klase handi bat mixinetan zatitzea

Fitxategi bakarrerako handiegia den eskuz idatzitako erdia ezaugarrien arabera zatitzen da, osagai-karpetako
[`Mixin`](../../reference/navkit/widget.md#mixin) moduluetan. Bakoitzak metodoak bakarrik ditu; egoera, `keys` eta
`checks` klasean geratzen dira.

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

- Mixinak lehenak doaz oinarrien artean; markaketaren oinarria, azkena.
- Mixin batek ezin ditu `keys`, `checks`, `enables` edo `reactive`/`computed` deklaratu; inportatzean baztertu egiten
  da.
- `on_*` metodo oro `async def` da, mixin batean beste edonon bezala.
- Hainbat mixinek partekatzen dituzten laguntzaileak modulu anai batean doaz (`helpers.py`), ez klasearen `.py`
  fitxategian, inportazio-ziklo bat sortuko litzatekeelako.
- Zatitutako Python soileko klase batek (`.nml` gabe) sortutako `<stem>_surface.pyi` fitxategi bat jasotzen du, eta
  haren mixinek `_Base` gisa inportatzen dute `TYPE_CHECKING` barruan; `navml build` komandoak idazten du.
