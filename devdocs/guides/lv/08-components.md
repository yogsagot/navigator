<!-- source: 2211cbe34092 -->
# Komponenti

Komponents ir viena logrīka klase, uzrakstīta iezīmēšanā, Python kodā vai abos. Šī lapa apraksta, kā abas puses
sader kopā, kur atrodas faili un kā tos būvēt.

## Faili

`navml/widgets/dialog/label/` satur komponentu ar abām pusēm:

```text
label/
    __init__.py      re-exports Label
    label.nml        the markup half: declarations and children
    label.py         the hand-written half: painting, methods, handlers
    label_nml.py     generated from label.nml -- never edit
    label.pyi        generated type stub -- never edit
```

`from navml.widgets.dialog.label import Label` dod apvienoto klasi. Importējot ģenerētā klase kļūst par ar roku
rakstītās klases bāzi, tāpēc `label.py` redz katru īpašību un bērnu, ko deklarē iezīmēšana.

Tam, kas komponentu importē, visas trīs formas ir savstarpēji aizvietojamas:

| Forma | Piemērs | Kad |
|---|---|---|
| tikai iezīmēšana | [`Field`](../../reference/navml/widgets/dialog/field/field.md#field) | tas tikai deklarē un izvieto bērnus |
| tikai Python | [`CheckBoxes`](../../reference/navml/widgets/dialog/check_boxes/check_boxes.md#checkboxes) | tas nedeklarē neko, ko iezīmēšana pateiktu labāk |
| abas | [`Label`](../../reference/navml/widgets/dialog/label/label.md#label), [`Dialog`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialog) | tam ir bērni *un* tas zīmē, vai tam vajag metodes |

## Abas puses

Iezīmēšanas puse:

```nml
from navml.widgets.dialog.control import Control

#: A caption that belongs to the control beside it.
Label(Control):
    #: The caption, with one ``~A~`` run marking the letter that reaches it.
    property text: ""

    #: ``left``, ``center`` or ``right``.
    property align: "left"
```

Ar roku rakstītā puse nosauc to pašu klasi un to pašu bāzi, ko iezīmēšana, nekad ne ģenerēto klasi:

```python
# label.py
from navkit.screen import Surface
from navml.widgets.dialog.control import Control


class Label(Control):
    """A caption that belongs to the control beside it."""

    def render(self, surface: Surface) -> None:
        surface.draw_text(0, 0, self.text, self.style, self.width)
```

- Ar roku rakstīts `__init__` vispirms izsauc `super().__init__(**kwargs)`; pēc tā eksistē katrs bērns ar `id`.
- Komponenta deklarētās īpašības pienāk kā atslēgvārdu argumenti: `Label(text="~N~ame", link=entry)`. Nezināms
  atslēgvārds izraisa izņēmumu.
- [`Component.built()`](../../reference/navml/component.md#componentbuilt) izpildās, kad eksistē viss koks, ieskaitot
  atvasināta dokumenta bērnus. Pārdefinējiet to darbam, kam vajag katru bērnu, bet ne lietotni.
- Īpašībai, ko nolasa iezīmēšanas izteiksmes, jābūt deklarētai iezīmēšanā (`property`), ne tikai Python kodā.

## Direktorijas un `__init__.py`

Katrs komponents saņem direktoriju, kas nosaukta pēc tā moduļa, un faili atkārto šo nosaukumu. Direktorijas
`__init__.py` reeksportē klasi:

```python
"""The ``Label`` component."""

from navml.widgets.dialog.label.label import Label

__all__ = ["Label"]
```

Komponentu pakotne sevi reģistrē vienreiz, savā `__init__.py`, lai tās iezīmēšana tiktu atrasta importējot:

```python
import navml

navml.register(__name__)
```

Komponenti ir sagrupēti (`navml/widgets/dialog/`, `navml/widgets/menu/`, `navigator/widgets/manager/`). Grupas
`__init__.py` satur dokumentācijas virkni (docstring) un neko citu: viena komponenta importēšana nedrīkst importēt
tā kaimiņus, jo dokumenta būvēšana importē komponentus, ko tas izmanto.

## Būvēšana

Pēc jebkura `.nml` rediģēšanas ģenerējiet no jauna. Nosauciet katru pakotni, kurā ir iezīmēšana:

```sh
./venv/bin/python -m navml build navkit navml navigator
./venv/bin/python -m navml build --check navkit navml navigator
```

`--check` neko neraksta un iziet ar kodu 1, ja ģenerēts fails vairs neatbilst savai iezīmēšanai. `.pyi` aizmetnis
pārkopē arī ar roku rakstītās puses metodes un importus, tāpēc komponenta `.py` (vai kāda tā piejaukuma) rediģēšana
arī var to padarīt novecojušu: arī pēc tās būvējiet no jauna.

- Ģenerēts fails sākas ar `# navml: generated`, un tas tiek pārrakstīts tikai tad, ja tā sākas.
- Nekad nerediģējiet `*_nml.py` vai `.pyi` ar roku; nākamā būvēšana tos aizstāj.
- Vienkāršs `python -m navml build` būvē tikai instalēto pakotni `navml`.

Tā pati būvēšana ir funkcija [`navml.build.build()`](../../reference/navml/build.md#build). Šis piemērs uzbūvē
komponentu vienreizējā pakotnē un to izmanto:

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

## Atvasināšana no komponenta

Dokuments atvasina no cita komponenta tāpat kā jebkura klase. Tā paša bērni tiek būvēti pēc bāzes bērniem, un tā
īpašību rindas iestata to, ko deklarē bāze:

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

`modal_width: 52` piešķir īpašību, no kuras bāze piesaista savu ģeometriju. Ja tā vietā uzrakstītu `width: 52`, tas
piešķirtu pāri bāzes piesaistei un izraisītu izņēmumu.

## Komponenti tikai Python kodā

Komponents bez iezīmēšanas ir parasta klase komponenta direktorijā ar tādu pašu `__init__.py`. Tas saņem atslēgvārdu
argumentus tāpat kā jebkurš `Widget`:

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

## Lielas klases sadalīšana piejaukumos

Ar roku rakstītā puse, kas ir par lielu vienam failam, tiek sadalīta pa funkcijām piejaukumu (mixin)
[`Mixin`](../../reference/navkit/widget.md#mixin) moduļos komponenta direktorijā. Katrs satur tikai metodes; stāvoklis,
`keys` un `checks` paliek klasē.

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

- Bāzu sarakstā piejaukumi ir pirmie; iezīmēšanas bāze ir pēdējā.
- Piejaukums nedrīkst deklarēt `keys`, `checks`, `enables` vai jebkādu `reactive`/`computed`; tas tiek noraidīts
  importējot.
- Katra `on_*` metode ir `async def` gan piejaukumā, gan jebkur citur.
- Palīgfunkcijas, ko kopīgi izmanto vairāki piejaukumi, atrodas blakus modulī (`helpers.py`), nevis klases `.py`, jo
  tas radītu importu ciklu.
- Sadalīta klase tikai Python kodā (bez `.nml`) saņem ģenerētu `<stem>_surface.pyi`, ko tās piejaukumi importē kā
  `_Base` zem `TYPE_CHECKING`; to raksta `navml build`.
