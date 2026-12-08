<!-- source: 2211cbe34092 -->
# Componenti

Un componente è una classe di widget, scritta in markup, in Python o in entrambi. Questa pagina spiega come si
combinano le due metà, dove vanno i file e come si costruiscono.

## I file

`navml/widgets/dialog/label/` contiene un componente con entrambe le metà:

```text
label/
    __init__.py      re-exports Label
    label.nml        the markup half: declarations and children
    label.py         the hand-written half: painting, methods, handlers
    label_nml.py     generated from label.nml -- never edit
    label.pyi        generated type stub -- never edit
```

`from navml.widgets.dialog.label import Label` dà la classe fusa. All'import, la classe generata diventa la base di
quella scritta a mano, quindi `label.py` vede ogni proprietà e ogni figlio che il markup dichiara.

Per chi importa il componente, le tre forme sono intercambiabili:

| Forma | Esempio | Quando |
|---|---|---|
| solo markup | [`Field`](../../reference/navml/widgets/dialog/field/field.md#field) | dichiara e dispone soltanto dei figli |
| solo Python | [`CheckBoxes`](../../reference/navml/widgets/dialog/check_boxes/check_boxes.md#checkboxes) | non dichiara nulla che il markup direbbe meglio |
| entrambe | [`Label`](../../reference/navml/widgets/dialog/label/label.md#label), [`Dialog`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialog) | ha dei figli *e* disegna, oppure ha bisogno di metodi |

## Le due metà

La metà in markup:

```nml
from navml.widgets.dialog.control import Control

#: A caption that belongs to the control beside it.
Label(Control):
    #: The caption, with one ``~A~`` run marking the letter that reaches it.
    property text: ""

    #: ``left``, ``center`` or ``right``.
    property align: "left"
```

La metà scritta a mano nomina la stessa classe e la stessa base del markup, mai la classe generata:

```python
# label.py
from navkit.screen import Surface
from navml.widgets.dialog.control import Control


class Label(Control):
    """A caption that belongs to the control beside it."""

    def render(self, surface: Surface) -> None:
        surface.draw_text(0, 0, self.text, self.style, self.width)
```

- Un `__init__` scritto a mano chiama per prima cosa `super().__init__(**kwargs)`; dopo quella chiamata esiste ogni figlio
  con un `id`.
- Le proprietà dichiarate di un componente arrivano come argomenti con nome: `Label(text="~N~ame", link=entry)`. Un
  argomento sconosciuto solleva un'eccezione.
- [`Component.built()`](../../reference/navml/component.md#componentbuilt) viene eseguito una volta che esiste l'intero
  albero, compresi i figli di un documento derivato. Ridefiniscilo per il lavoro che ha bisogno di tutti i figli ma
  non di un'applicazione.
- Una proprietà letta dalle espressioni del markup deve essere dichiarata nel markup (`property`), non solo in Python.

## Le directory e `__init__.py`

Ogni componente ha una directory con il nome del suo modulo, e i file ripetono quel nome. L'`__init__.py` della
directory riesporta la classe:

```python
"""The ``Label`` component."""

from navml.widgets.dialog.label.label import Label

__all__ = ["Label"]
```

Un pacchetto di componenti si registra una volta, nel proprio `__init__.py`, così il suo markup viene trovato
all'import:

```python
import navml

navml.register(__name__)
```

I componenti sono raggruppati (`navml/widgets/dialog/`, `navml/widgets/menu/`, `navigator/widgets/manager/`).
L'`__init__.py` di un gruppo contiene una docstring e nient'altro: importare un componente non deve importare i suoi
vicini, perché costruire un documento importa i componenti che usa.

## La build

Dopo aver modificato un qualsiasi `.nml`, rigenera. Nomina ogni pacchetto che contiene markup:

```sh
./venv/bin/python -m navml build navkit navml navigator
./venv/bin/python -m navml build --check navkit navml navigator
```

`--check` non scrive nulla ed esce con 1 quando un file generato non corrisponde più al suo markup. Lo stub `.pyi`
copia anche i metodi e gli import della metà scritta a mano, quindi modificare il `.py` di un componente (o uno dei
suoi mixin) può renderlo obsoleto: ricostruisci anche dopo una modifica del genere.

- Un file generato inizia con `# navml: generated` e viene sovrascritto solo se è così.
- Non modificare mai a mano `*_nml.py` o `.pyi`; la build successiva li sostituisce.
- Il semplice `python -m navml build` costruisce solo il pacchetto `navml` installato.

La stessa build è una funzione, [`navml.build.build()`](../../reference/navml/build.md#build). Questo esempio costruisce
un componente in un pacchetto usa e getta e lo usa:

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

## Derivare da un componente

Un documento deriva da un altro componente come da qualsiasi classe. I suoi figli vengono costruiti dopo quelli della
base, e le sue righe di proprietà impostano ciò che la base dichiara:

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

`modal_width: 52` assegna una proprietà da cui la base collega con un binding la propria geometria. Scrivere invece
`width: 52` assegnerebbe un valore sopra il binding della base e solleverebbe un'eccezione.

## Componenti solo Python

Un componente senza markup è una normale classe in una directory di componente, con lo stesso `__init__.py`. Accetta
argomenti con nome come qualsiasi `Widget`:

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

## Suddividere una classe grande in mixin

Una metà scritta a mano troppo grande per un solo file si suddivide per funzionalità in moduli
[`Mixin`](../../reference/navkit/widget.md#mixin) nella directory del componente. Ciascuno contiene solo metodi; lo
stato, `keys` e `checks` restano nella classe.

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

- I mixin vengono per primi tra le basi; la base del markup viene per ultima.
- Un mixin non può dichiarare `keys`, `checks`, `enables` né alcun `reactive`/`computed`; viene rifiutato all'import.
- Ogni metodo `on_*` è `async def`, in un mixin come ovunque.
- Gli helper condivisi da più mixin vanno in un modulo fratello (`helpers.py`), non nel `.py` della classe, il che
  sarebbe un import circolare.
- Una classe solo Python suddivisa (senza `.nml`) riceve un `<stem>_surface.pyi` generato che i suoi mixin importano
  come `_Base` sotto `TYPE_CHECKING`; lo scrive `navml build`.
