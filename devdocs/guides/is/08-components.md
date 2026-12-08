<!-- source: 2211cbe34092 -->
# Íhlutir

Íhlutur er einn klasi viðmótshluta, skrifaður í ívafi, í Python eða í hvoru tveggja. Þessi síða fjallar um hvernig
helmingarnir passa saman, hvar skrárnar eiga heima og hvernig þær eru smíðaðar.

## Skrárnar

`navml/widgets/dialog/label/` geymir íhlut með báðum helmingum:

```text
label/
    __init__.py      re-exports Label
    label.nml        the markup half: declarations and children
    label.py         the hand-written half: painting, methods, handlers
    label_nml.py     generated from label.nml -- never edit
    label.pyi        generated type stub -- never edit
```

`from navml.widgets.dialog.label import Label` gefur sameinaða klasann. Við innflutning verður myndaði klasinn að
grunnklasa þess handskrifaða, svo að `label.py` sér hvern eiginleika og hvert barn sem ívafið skilgreinir.

Formin þrjú eru jafngild fyrir þann sem flytur íhlutinn inn:

| Form | Dæmi | Hvenær |
|---|---|---|
| aðeins ívaf | [`Field`](../../reference/navml/widgets/dialog/field/field.md#field) | hann skilgreinir aðeins börn og staðsetur þau |
| aðeins Python | [`CheckBoxes`](../../reference/navml/widgets/dialog/check_boxes/check_boxes.md#checkboxes) | hann skilgreinir ekkert sem ívaf segði betur |
| hvort tveggja | [`Label`](../../reference/navml/widgets/dialog/label/label.md#label), [`Dialog`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialog) | hann hefur börn *og* teiknar, eða þarf aðferðir |

## Helmingarnir tveir

Ívafshelmingurinn:

```nml
from navml.widgets.dialog.control import Control

#: A caption that belongs to the control beside it.
Label(Control):
    #: The caption, with one ``~A~`` run marking the letter that reaches it.
    property text: ""

    #: ``left``, ``center`` or ``right``.
    property align: "left"
```

Handskrifaði helmingurinn nefnir sama klasa og sama grunnklasa og ívafið, aldrei myndaða klasann:

```python
# label.py
from navkit.screen import Surface
from navml.widgets.dialog.control import Control


class Label(Control):
    """A caption that belongs to the control beside it."""

    def render(self, surface: Surface) -> None:
        surface.draw_text(0, 0, self.text, self.style, self.width)
```

- Handskrifað `__init__` kallar fyrst á `super().__init__(**kwargs)`; hvert barn með `id` er til eftir það.
- Skilgreindir eiginleikar íhlutar koma sem lykilorðaviðföng: `Label(text="~N~ame", link=entry)`. Óþekkt lykilorð
  veldur villu.
- [`Component.built()`](../../reference/navml/component.md#componentbuilt) keyrir þegar allt tréð er til, börn
  afleidds skjals meðtalin. Yfirskrifaðu það fyrir vinnu sem þarf öll börnin en ekki forrit.
- Eiginleika sem segðir ívafsins lesa verður að skilgreina í ívafinu (`property`), ekki aðeins í Python.

## Möppur og `__init__.py`

Hver íhlutur fær möppu sem heitir eftir einingu hans, og skrárnar endurtaka það nafn. `__init__.py` möppunnar
endurútflytur klasann:

```python
"""The ``Label`` component."""

from navml.widgets.dialog.label.label import Label

__all__ = ["Label"]
```

Pakki íhluta skráir sig einu sinni, í eigin `__init__.py`, svo að ívaf hans finnist við innflutning:

```python
import navml

navml.register(__name__)
```

Íhlutir eru flokkaðir (`navml/widgets/dialog/`, `navml/widgets/menu/`, `navigator/widgets/manager/`). `__init__.py`
flokks geymir skjölunarstreng (docstring) og ekkert annað: innflutningur eins íhlutar má ekki flytja inn nágranna
hans, því að smíði skjals flytur inn íhlutina sem það notar.

## Smíði

Eftir að hafa breytt einhverju `.nml` skaltu mynda kóðann upp á nýtt. Nefndu alla pakka sem geyma ívaf:

```sh
./venv/bin/python -m navml build navkit navml navigator
./venv/bin/python -m navml build --check navkit navml navigator
```

`--check` skrifar ekkert og hættir með stöðunni 1 þegar mynduð skrá samsvarar ekki lengur ívafi sínu. `.pyi`-stubburinn
afritar líka aðferðir og innflutning handskrifaða helmingsins, svo að breyting á `.py` íhlutar (eða einum
íblöndunarklasa hans) getur líka gert hann úreltan: smíðaðu líka upp á nýtt eftir það.

- Mynduð skrá byrjar á `# navml: generated` og er aðeins nokkurn tíma yfirskrifuð ef hún gerir það.
- Breyttu aldrei `*_nml.py` eða `.pyi` í höndunum; næsta smíði kemur í stað þeirra.
- Bert `python -m navml build` smíðar aðeins uppsetta pakkann `navml`.

Sama smíði er fall, [`navml.build.build()`](../../reference/navml/build.md#build). Þetta smíðar íhlut í einnota pakka
og notar hann:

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

## Að leiða af íhlut

Skjal leiðir af öðrum íhlut eins og af hverjum öðrum klasa. Eigin börn þess eru smíðuð á eftir börnum grunnklasans,
og eiginleikalínur þess stilla það sem grunnklasinn skilgreinir:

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

`modal_width: 52` veitir gildi eiginleika sem grunnklasinn bindur rúmfræði sína við. Ef `width: 52` væri skrifað í
staðinn væri gildi veitt yfir bindingu grunnklasans og það ylli villu.

## Íhlutir eingöngu í Python

Íhlutur án ívafs er venjulegur klasi í íhlutamöppu, með sama `__init__.py`. Hann tekur við lykilorðaviðföngum eins
og hver annar `Widget`:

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

## Að skipta stórum klasa í íblöndunarklasa

Handskrifuðum helmingi sem er of stór fyrir eina skrá er skipt eftir eiginleikum í
[`Mixin`](../../reference/navkit/widget.md#mixin)-einingar, íblöndunarklasa (mixins), í íhlutamöppunni. Hver þeirra
geymir aðeins aðferðir; ástand, `keys` og `checks` eru áfram í klasanum.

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

- Íblöndunarklasarnir koma fyrst í grunnklösunum; grunnklasi ívafsins kemur síðast.
- Íblöndunarklasi má ekki skilgreina `keys`, `checks`, `enables` eða nokkurt `reactive`/`computed`; því er hafnað
  við innflutning.
- Sérhver `on_*`-aðferð er `async def`, í íblöndunarklasa eins og alls staðar annars staðar.
- Hjálparföll sem nokkrir íblöndunarklasar deila fara í systureiningu (`helpers.py`), ekki í `.py` klasans, sem
  myndi valda hringinnflutningi.
- Skiptur klasi eingöngu í Python (án `.nml`) fær myndaða `<stem>_surface.pyi` sem íblöndunarklasar hans flytja inn
  sem `_Base` undir `TYPE_CHECKING`; `navml build` skrifar hana.
