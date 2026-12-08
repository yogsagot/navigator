<!-- source: 2211cbe34092 -->
# Komponenty

Komponent je jedna trieda widgetu, napísaná v značkovaní, v Pythone alebo v oboch. Táto stránka opisuje, ako do seba
polovice zapadajú, kam patria súbory a ako ich zostaviť.

## Súbory

`navml/widgets/dialog/label/` obsahuje komponent s oboma polovicami:

```text
label/
    __init__.py      re-exports Label
    label.nml        the markup half: declarations and children
    label.py         the hand-written half: painting, methods, handlers
    label_nml.py     generated from label.nml -- never edit
    label.pyi        generated type stub -- never edit
```

`from navml.widgets.dialog.label import Label` dá zlúčenú triedu. Pri importe sa generovaná trieda stane základom
ručne písanej, takže `label.py` vidí každú vlastnosť a každého potomka, ktorých značkovanie deklaruje.

Pre toho, kto komponent importuje, sú tri tvary zameniteľné:

| Tvar | Príklad | Kedy |
|---|---|---|
| len značkovanie | [`Field`](../../reference/navml/widgets/dialog/field/field.md#field) | len deklaruje a umiestňuje potomkov |
| len Python | [`CheckBoxes`](../../reference/navml/widgets/dialog/check_boxes/check_boxes.md#checkboxes) | nedeklaruje nič, čo by značkovanie vyjadrilo lepšie |
| oboje | [`Label`](../../reference/navml/widgets/dialog/label/label.md#label), [`Dialog`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialog) | má potomkov *a* kreslí, alebo potrebuje metódy |

## Dve polovice

Polovica v značkovaní:

```nml
from navml.widgets.dialog.control import Control

#: A caption that belongs to the control beside it.
Label(Control):
    #: The caption, with one ``~A~`` run marking the letter that reaches it.
    property text: ""

    #: ``left``, ``center`` or ``right``.
    property align: "left"
```

Ručne písaná polovica menuje tú istú triedu a ten istý základ ako značkovanie, nikdy nie generovanú triedu:

```python
# label.py
from navkit.screen import Surface
from navml.widgets.dialog.control import Control


class Label(Control):
    """A caption that belongs to the control beside it."""

    def render(self, surface: Surface) -> None:
        surface.draw_text(0, 0, self.text, self.style, self.width)
```

- Ručne písaný `__init__` najprv zavolá `super().__init__(**kwargs)`; po ňom existuje každý potomok s `id`.
- Deklarované vlastnosti komponentu prichádzajú ako kľúčové argumenty: `Label(text="~N~ame", link=entry)`. Neznámy
  kľúčový argument vyvolá výnimku.
- [`Component.built()`](../../reference/navml/component.md#componentbuilt) sa spustí, keď existuje celý strom
  vrátane potomkov odvodeného dokumentu. Prepíšte ju pre prácu, ktorá potrebuje všetkých potomkov, ale nie aplikáciu.
- Vlastnosť, ktorú čítajú výrazy značkovania, musí byť deklarovaná v značkovaní (`property`), nielen v Pythone.

## Adresáre a `__init__.py`

Každý komponent dostane adresár pomenovaný podľa svojho modulu a súbory toto meno opakujú. `__init__.py` adresára
triedu znova exportuje:

```python
"""The ``Label`` component."""

from navml.widgets.dialog.label.label import Label

__all__ = ["Label"]
```

Balík komponentov sa zaregistruje raz, vo vlastnom `__init__.py`, aby sa jeho značkovanie našlo pri importe:

```python
import navml

navml.register(__name__)
```

Komponenty sú zoskupené (`navml/widgets/dialog/`, `navml/widgets/menu/`, `navigator/widgets/manager/`). `__init__.py`
skupiny obsahuje docstring a nič iné: import jedného komponentu nesmie importovať jeho susedov, pretože zostavenie
dokumentu importuje komponenty, ktoré používa.

## Zostavenie

Po úprave akéhokoľvek `.nml` vygenerujte kód znova. Vymenujte každý balík, ktorý obsahuje značkovanie:

```sh
./venv/bin/python -m navml build navkit navml navigator
./venv/bin/python -m navml build --check navkit navml navigator
```

`--check` nič nezapíše a skončí s kódom 1, keď generovaný súbor už nezodpovedá svojmu značkovaniu. Stub `.pyi`
kopíruje aj metódy a importy ručne písanej polovice, takže aj úprava `.py` komponentu (alebo niektorého z jeho
mixinov) ho môže urobiť zastaraným: aj potom zostavte znova.

- Generovaný súbor začína `# navml: generated` a prepíše sa vždy len vtedy, keď tak začína.
- Nikdy neupravujte `*_nml.py` ani `.pyi` ručne; ďalšie zostavenie ich nahradí.
- Holé `python -m navml build` zostaví len nainštalovaný balík `navml`.

To isté zostavenie je aj funkcia, [`navml.build.build()`](../../reference/navml/build.md#build). Toto zostaví
komponent v dočasnom balíku a použije ho:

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

## Odvodenie od komponentu

Dokument dedí od iného komponentu ako od ktorejkoľvek triedy. Jeho vlastní potomkovia sa vytvoria po potomkoch
základu a jeho riadky vlastností nastavujú to, čo deklaruje základ:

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

`modal_width: 52` priraďuje vlastnosť, z ktorej si základ viaže svoju geometriu. Ak by ste namiesto toho napísali
`width: 52`, priradili by ste cez väzbu základu a vyvolali výnimku.

## Komponenty len v Pythone

Komponent bez značkovania je obyčajná trieda v adresári komponentu, s rovnakým `__init__.py`. Kľúčové argumenty
prijíma tak ako ktorýkoľvek `Widget`:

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

## Rozdelenie veľkej triedy na mixiny

Ručne písaná polovica, ktorá je na jeden súbor príliš veľká, sa podľa funkcií rozdelí na moduly
[`Mixin`](../../reference/navkit/widget.md#mixin) v adresári komponentu. Každý obsahuje len metódy; stav, `keys`
a `checks` zostávajú v triede.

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

- Mixiny sú v základoch prvé; základ zo značkovania je posledný.
- Mixin nesmie deklarovať `keys`, `checks`, `enables` ani žiadne `reactive`/`computed`; pri importe sa to odmietne.
- Každá metóda `on_*` je `async def`, v mixine rovnako ako kdekoľvek inde.
- Pomocné funkcie, ktoré zdieľa viac mixinov, patria do súrodeneckého modulu (`helpers.py`), nie do `.py` triedy,
  čo by bol cyklus importov.
- Rozdelená trieda len v Pythone (bez `.nml`) dostane generovaný `<stem>_surface.pyi`, ktorý jej mixiny importujú ako
  `_Base` pod `TYPE_CHECKING`; zapíše ho `navml build`.
