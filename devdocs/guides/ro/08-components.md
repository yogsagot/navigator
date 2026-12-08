<!-- source: 2211cbe34092 -->
# Componente

O componentă este o clasă de widget, scrisă în marcaj, în Python sau în ambele. Această pagină arată cum se îmbină
cele două jumătăți, unde stau fișierele și cum se construiesc.

## Fișierele

`navml/widgets/dialog/label/` conține o componentă cu ambele jumătăți:

```text
label/
    __init__.py      re-exports Label
    label.nml        the markup half: declarations and children
    label.py         the hand-written half: painting, methods, handlers
    label_nml.py     generated from label.nml -- never edit
    label.pyi        generated type stub -- never edit
```

`from navml.widgets.dialog.label import Label` dă clasa îmbinată. La import, clasa generată devine baza celei scrise
manual, așa că `label.py` vede fiecare proprietate și fiecare copil declarat de marcaj.

Cele trei forme sunt interschimbabile pentru cel care importă componenta:

| Formă | Exemplu | Când |
|---|---|---|
| doar marcaj | [`Field`](../../reference/navml/widgets/dialog/field/field.md#field) | doar declară și așază copii |
| doar Python | [`CheckBoxes`](../../reference/navml/widgets/dialog/check_boxes/check_boxes.md#checkboxes) | nu declară nimic ce marcajul ar spune mai bine |
| ambele | [`Label`](../../reference/navml/widgets/dialog/label/label.md#label), [`Dialog`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialog) | are copii *și* desenează, sau are nevoie de metode |

## Cele două jumătăți

Jumătatea de marcaj:

```nml
from navml.widgets.dialog.control import Control

#: A caption that belongs to the control beside it.
Label(Control):
    #: The caption, with one ``~A~`` run marking the letter that reaches it.
    property text: ""

    #: ``left``, ``center`` or ``right``.
    property align: "left"
```

Jumătatea scrisă manual numește aceeași clasă și aceeași bază ca marcajul, niciodată clasa generată:

```python
# label.py
from navkit.screen import Surface
from navml.widgets.dialog.control import Control


class Label(Control):
    """A caption that belongs to the control beside it."""

    def render(self, surface: Surface) -> None:
        surface.draw_text(0, 0, self.text, self.style, self.width)
```

- Un `__init__` scris manual apelează întâi `super().__init__(**kwargs)`; după el există fiecare copil cu `id`.
- Proprietățile declarate ale unei componente sosesc ca argumente cu nume: `Label(text="~N~ame", link=entry)`. Un
  argument cu nume necunoscut ridică o excepție.
- [`Component.built()`](../../reference/navml/component.md#componentbuilt) rulează după ce există întregul arbore,
  inclusiv copiii unui document derivat. Suprascrieți-o pentru lucrul care are nevoie de toți copiii, dar nu de o
  aplicație.
- O proprietate pe care o citesc expresiile marcajului trebuie declarată în marcaj (`property`), nu doar în Python.

## Directoare și `__init__.py`

Fiecare componentă primește un director numit după modulul ei, iar fișierele repetă acest nume. `__init__.py` al
directorului reexportă clasa:

```python
"""The ``Label`` component."""

from navml.widgets.dialog.label.label import Label

__all__ = ["Label"]
```

Un pachet de componente se înregistrează o singură dată, în propriul `__init__.py`, astfel încât marcajul lui să fie
găsit la import:

```python
import navml

navml.register(__name__)
```

Componentele sunt grupate (`navml/widgets/dialog/`, `navml/widgets/menu/`, `navigator/widgets/manager/`).
`__init__.py` al unui grup conține un docstring și nimic altceva: importarea unei componente nu trebuie să-i importe
vecinii, deoarece construirea unui document importă componentele pe care le folosește.

## Construirea

După editarea oricărui `.nml`, regenerați. Numiți fiecare pachet care conține marcaj:

```sh
./venv/bin/python -m navml build navkit navml navigator
./venv/bin/python -m navml build --check navkit navml navigator
```

`--check` nu scrie nimic și iese cu 1 când un fișier generat nu mai corespunde marcajului său. Stubul `.pyi` copiază
și metodele și importurile jumătății scrise manual, așa că editarea `.py` al unei componente (sau a unuia dintre
mixinurile ei) îl poate face și pe el învechit: reconstruiți și după aceea.

- Un fișier generat începe cu `# navml: generated` și este suprascris doar dacă începe așa.
- Nu editați niciodată manual `*_nml.py` sau `.pyi`; următorul build le înlocuiește.
- Comanda simplă `python -m navml build` construiește doar pachetul `navml` instalat.

Același build este o funcție, [`navml.build.build()`](../../reference/navml/build.md#build). Codul de mai jos
construiește o componentă într-un pachet de unică folosință și o folosește:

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

## Derivarea dintr-o componentă

Un document derivă din altă componentă ca din orice clasă. Copiii lui proprii sunt construiți după cei ai bazei, iar
liniile lui de proprietate setează ceea ce declară baza:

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

`modal_width: 52` atribuie o proprietate din care baza își leagă geometria. Dacă ați scrie `width: 52` în schimb,
s-ar atribui peste legarea bazei și s-ar ridica o excepție.

## Componente doar în Python

O componentă fără marcaj este o clasă obișnuită într-un director de componentă, cu același `__init__.py`. Primește
argumente cu nume așa cum o face orice `Widget`:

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

## Împărțirea unei clase mari în mixinuri

O jumătate scrisă manual prea mare pentru un singur fișier se împarte pe funcționalități în module
[`Mixin`](../../reference/navkit/widget.md#mixin) din directorul componentei. Fiecare conține doar metode; starea,
`keys` și `checks` rămân în clasă.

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

- Mixinurile vin primele între baze; baza marcajului vine ultima.
- Un mixin nu poate declara `keys`, `checks`, `enables` și niciun `reactive`/`computed`; acest lucru este refuzat la
  import.
- Fiecare metodă `on_*` este `async def`, într-un mixin ca oriunde.
- Funcțiile ajutătoare pe care le folosesc mai multe mixinuri stau într-un modul alăturat (`helpers.py`), nu în `.py`
  al clasei, ceea ce ar fi un import circular.
- O clasă divizată doar în Python (fără `.nml`) primește un `<stem>_surface.pyi` generat, pe care mixinurile ei îl
  importă ca `_Base` sub `TYPE_CHECKING`; îl scrie `navml build`.
