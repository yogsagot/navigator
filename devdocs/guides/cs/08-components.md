<!-- source: 2211cbe34092 -->
# Komponenty

Komponenta je jedna třída widgetu, napsaná ve značkování, v Pythonu nebo v obojím. Tato stránka popisuje, jak do sebe
poloviny zapadají, kam patří soubory a jak je sestavit.

## Soubory

`navml/widgets/dialog/label/` obsahuje komponentu s oběma polovinami:

```text
label/
    __init__.py      re-exports Label
    label.nml        the markup half: declarations and children
    label.py         the hand-written half: painting, methods, handlers
    label_nml.py     generated from label.nml -- never edit
    label.pyi        generated type stub -- never edit
```

`from navml.widgets.dialog.label import Label` dává sloučenou třídu. Při importu se generovaná třída stane základem
ručně psané, takže `label.py` vidí každou vlastnost a každého potomka, které značkování deklaruje.

Pro toho, kdo komponentu importuje, jsou všechny tři tvary zaměnitelné:

| Tvar | Příklad | Kdy |
|---|---|---|
| jen značkování | [`Field`](../../reference/navml/widgets/dialog/field/field.md#field) | jen deklaruje a umísťuje potomky |
| jen Python | [`CheckBoxes`](../../reference/navml/widgets/dialog/check_boxes/check_boxes.md#checkboxes) | nedeklaruje nic, co by značkování řeklo lépe |
| obojí | [`Label`](../../reference/navml/widgets/dialog/label/label.md#label), [`Dialog`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialog) | má potomky *a* vykresluje, nebo potřebuje metody |

## Dvě poloviny

Polovina ve značkování:

```nml
from navml.widgets.dialog.control import Control

#: A caption that belongs to the control beside it.
Label(Control):
    #: The caption, with one ``~A~`` run marking the letter that reaches it.
    property text: ""

    #: ``left``, ``center`` or ``right``.
    property align: "left"
```

Ručně psaná polovina jmenuje stejnou třídu a stejný základ jako značkování, nikdy generovanou třídu:

```python
# label.py
from navkit.screen import Surface
from navml.widgets.dialog.control import Control


class Label(Control):
    """A caption that belongs to the control beside it."""

    def render(self, surface: Surface) -> None:
        surface.draw_text(0, 0, self.text, self.style, self.width)
```

- Ručně psaný `__init__` nejprve volá `super().__init__(**kwargs)`; po tomto volání už existuje každý potomek s `id`.
- Deklarované vlastnosti komponenty přicházejí jako pojmenované argumenty: `Label(text="~N~ame", link=entry)`.
  Neznámý pojmenovaný argument vyvolá výjimku.
- [`Component.built()`](../../reference/navml/component.md#componentbuilt) se spustí, jakmile existuje celý strom,
  včetně potomků odvozeného dokumentu. Přepište ji pro práci, která potřebuje všechny potomky, ale ne aplikaci.
- Vlastnost, kterou čtou výrazy značkování, musí být deklarována ve značkování (`property`), ne jen v Pythonu.

## Adresáře a `__init__.py`

Každá komponenta má adresář pojmenovaný podle svého modulu a soubory toto jméno opakují. Soubor `__init__.py`
adresáře třídu reexportuje:

```python
"""The ``Label`` component."""

from navml.widgets.dialog.label.label import Label

__all__ = ["Label"]
```

Balíček komponent se jednou zaregistruje ve vlastním `__init__.py`, aby se jeho značkování našlo při importu:

```python
import navml

navml.register(__name__)
```

Komponenty se seskupují (`navml/widgets/dialog/`, `navml/widgets/menu/`, `navigator/widgets/manager/`). Soubor
`__init__.py` skupiny obsahuje docstring a nic jiného: import jedné komponenty nesmí importovat její sousedy, protože
sestavení dokumentu importuje komponenty, které používá.

## Sestavení

Po každé úpravě `.nml` znovu generujte. Uveďte každý balíček, který obsahuje značkování:

```sh
./venv/bin/python -m navml build navkit navml navigator
./venv/bin/python -m navml build --check navkit navml navigator
```

`--check` nic nezapisuje a skončí s kódem 1, když generovaný soubor už neodpovídá svému značkování. Stub `.pyi`
kopíruje také metody a importy ručně psané poloviny, takže i úprava `.py` komponenty (nebo jednoho z jejích mixinů)
ho může učinit zastaralým: i potom znovu sestavte.

- Generovaný soubor začíná `# navml: generated` a přepíše se jen tehdy, když tak začíná.
- Nikdy needitujte `*_nml.py` ani `.pyi` ručně; další sestavení je nahradí.
- Holé `python -m navml build` sestaví jen nainstalovaný balíček `navml`.

Totéž sestavení je i funkce, [`navml.build.build()`](../../reference/navml/build.md#build). Tento příklad sestaví
komponentu v jednorázovém balíčku a použije ji:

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

## Odvození od komponenty

Dokument dědí z jiné komponenty jako z jakékoli třídy. Jeho vlastní potomci se sestaví po potomcích základu a jeho
řádky vlastností nastavují to, co deklaruje základ:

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

`modal_width: 52` přiřazuje vlastnost, ze které základ odvozuje vazbu své geometrie. Zápis `width: 52` by místo toho
přiřadil přes vazbu základu a vyvolal výjimku.

## Komponenty jen v Pythonu

Komponenta bez značkování je obyčejná třída v adresáři komponenty se stejným `__init__.py`. Přijímá pojmenované
argumenty jako kterýkoli `Widget`:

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

## Rozdělení velké třídy do mixinů

Ručně psaná polovina, která je na jeden soubor příliš velká, se podle funkcí rozdělí do modulů
[`Mixin`](../../reference/navkit/widget.md#mixin) v adresáři komponenty. Každý obsahuje jen metody; stav, `keys`
a `checks` zůstávají ve třídě.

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

- Mixiny jsou v seznamu základů první; základ ze značkování je poslední.
- Mixin nesmí deklarovat `keys`, `checks`, `enables` ani žádné `reactive`/`computed`; při importu je to odmítnuto.
- Každá metoda `on_*` je `async def`, v mixinu stejně jako kdekoli jinde.
- Pomocné funkce sdílené několika mixiny patří do sourozeneckého modulu (`helpers.py`), ne do `.py` třídy, což by byl
  cyklický import.
- Rozdělená třída jen v Pythonu (bez `.nml`) dostane generovaný `<stem>_surface.pyi`, který její mixiny importují jako
  `_Base` pod `TYPE_CHECKING`; zapisuje ho `navml build`.
