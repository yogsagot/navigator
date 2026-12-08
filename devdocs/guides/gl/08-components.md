<!-- source: 2211cbe34092 -->
# Compoñentes

Un compoñente é unha clase de widget, escrita en marcado, en Python ou en ambos. Esta páxina explica como encaixan
as metades, onde van os ficheiros e como se compilan.

## Os ficheiros

`navml/widgets/dialog/label/` contén un compoñente coas dúas metades:

```text
label/
    __init__.py      re-exports Label
    label.nml        the markup half: declarations and children
    label.py         the hand-written half: painting, methods, handlers
    label_nml.py     generated from label.nml -- never edit
    label.pyi        generated type stub -- never edit
```

`from navml.widgets.dialog.label import Label` dá a clase combinada. Ao importala, a clase xerada pasa a ser a base
da escrita a man, así que `label.py` ve todas as propiedades e todos os fillos que declara o marcado.

As tres formas son intercambiables para quen importa o compoñente:

| Forma | Exemplo | Cando |
|---|---|---|
| só marcado | [`Field`](../../reference/navml/widgets/dialog/field/field.md#field) | só declara e coloca fillos |
| só Python | [`CheckBoxes`](../../reference/navml/widgets/dialog/check_boxes/check_boxes.md#checkboxes) | non declara nada que o marcado diría mellor |
| ambos | [`Label`](../../reference/navml/widgets/dialog/label/label.md#label), [`Dialog`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialog) | ten fillos *e* pinta, ou necesita métodos |

## As dúas metades

A metade de marcado:

```nml
from navml.widgets.dialog.control import Control

#: A caption that belongs to the control beside it.
Label(Control):
    #: The caption, with one ``~A~`` run marking the letter that reaches it.
    property text: ""

    #: ``left``, ``center`` or ``right``.
    property align: "left"
```

A metade escrita a man nomea a mesma clase e a mesma base ca o marcado, nunca a clase xerada:

```python
# label.py
from navkit.screen import Surface
from navml.widgets.dialog.control import Control


class Label(Control):
    """A caption that belongs to the control beside it."""

    def render(self, surface: Surface) -> None:
        surface.draw_text(0, 0, self.text, self.style, self.width)
```

- Un `__init__` escrito a man chama primeiro a `super().__init__(**kwargs)`; despois diso existen todos os fillos con
  `id`.
- As propiedades declaradas dun compoñente chegan como argumentos con nome: `Label(text="~N~ame", link=entry)`. Un
  argumento descoñecido lanza unha excepción.
- [`Component.built()`](../../reference/navml/component.md#componentbuilt) execútase unha vez que existe toda a
  árbore, incluídos os fillos dun documento derivado. Sobrescríbao para o traballo que necesita todos os fillos pero
  non unha aplicación.
- Unha propiedade que len as expresións do marcado ten que estar declarada no marcado (`property`), non só en Python.

## Directorios e `__init__.py`

Cada compoñente ten un directorio co nome do seu módulo, e os ficheiros repiten ese nome. O `__init__.py` do
directorio reexporta a clase:

```python
"""The ``Label`` component."""

from navml.widgets.dialog.label.label import Label

__all__ = ["Label"]
```

Un paquete de compoñentes rexístrase unha vez, no seu propio `__init__.py`, para que o seu marcado se atope ao
importalo:

```python
import navml

navml.register(__name__)
```

Os compoñentes agrúpanse (`navml/widgets/dialog/`, `navml/widgets/menu/`, `navigator/widgets/manager/`). O
`__init__.py` dun grupo contén unha docstring e nada máis: importar un compoñente non debe importar os seus veciños,
porque compilar un documento importa os compoñentes que usa.

## Compilación

Despois de editar calquera `.nml`, rexenere. Nomee todos os paquetes que conteñen marcado:

```sh
./venv/bin/python -m navml build navkit navml navigator
./venv/bin/python -m navml build --check navkit navml navigator
```

`--check` non escribe nada e sae con 1 cando un ficheiro xerado xa non corresponde ao seu marcado. O stub `.pyi`
copia tamén os métodos e as importacións da metade escrita a man, así que editar o `.py` dun compoñente (ou un dos
seus mixins) tamén pode deixalo desactualizado: compile de novo tamén despois diso.

- Un ficheiro xerado comeza por `# navml: generated` e só se sobrescribe se comeza así.
- Nunca edite `*_nml.py` nin `.pyi` a man; a seguinte compilación substitúeos.
- O `python -m navml build` sen argumentos só compila o paquete `navml` instalado.

A mesma compilación é unha función, [`navml.build.build()`](../../reference/navml/build.md#build). Isto compila un
compoñente nun paquete provisional e úsao:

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

## Derivar dun compoñente

Un documento deriva doutro compoñente coma de calquera clase. Os seus propios fillos constrúense despois dos da base,
e as súas liñas de propiedade dan valor ao que declara a base:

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

`modal_width: 52` asigna unha propiedade da que a base vincula a súa xeometría. Escribir `width: 52` no seu lugar
asignaría sobre a vinculación da base e lanzaría unha excepción.

## Compoñentes só en Python

Un compoñente sen marcado é unha clase normal nun directorio de compoñente, co mesmo `__init__.py`. Recibe
argumentos con nome como calquera `Widget`:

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

## Dividir unha clase grande en mixins

Unha metade escrita a man demasiado grande para un só ficheiro divídese por funcionalidades en módulos
[`Mixin`](../../reference/navkit/widget.md#mixin) (clases de mestura) no directorio do compoñente. Cada un contén só
métodos; o estado, `keys` e `checks` quedan na clase.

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

- Os mixins van primeiro nas bases; a base do marcado vai a última.
- Un mixin non pode declarar `keys`, `checks`, `enables` nin ningún `reactive`/`computed`; iso rexéitase ao importar.
- Todo método `on_*` é `async def`, nun mixin como en calquera outro sitio.
- As funcións auxiliares que comparten varios mixins van nun módulo irmán (`helpers.py`), non no `.py` da clase, o
  que sería unha importación circular.
- Unha clase só en Python dividida (sen `.nml`) recibe un `<stem>_surface.pyi` xerado que os seus mixins importan
  como `_Base` baixo `TYPE_CHECKING`; escríbeo `navml build`.
