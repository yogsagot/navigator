<!-- source: 2211cbe34092 -->
# Componentes

Um componente é uma classe de widget, escrita em marcação, em Python ou nos dois. Esta página explica como as metades
se encaixam, onde ficam os arquivos e como fazer o build deles.

## Os arquivos

`navml/widgets/dialog/label/` contém um componente com as duas metades:

```text
label/
    __init__.py      re-exports Label
    label.nml        the markup half: declarations and children
    label.py         the hand-written half: painting, methods, handlers
    label_nml.py     generated from label.nml -- never edit
    label.pyi        generated type stub -- never edit
```

`from navml.widgets.dialog.label import Label` dá a classe combinada. Na importação, a classe gerada se torna a base
da escrita à mão, então `label.py` enxerga toda propriedade e todo filho que a marcação declara.

As três formas são intercambiáveis para quem importa o componente:

| Forma | Exemplo | Quando |
|---|---|---|
| só marcação | [`Field`](../../reference/navml/widgets/dialog/field/field.md#field) | ele só declara e posiciona filhos |
| só Python | [`CheckBoxes`](../../reference/navml/widgets/dialog/check_boxes/check_boxes.md#checkboxes) | ele não declara nada que a marcação diria melhor |
| as duas | [`Label`](../../reference/navml/widgets/dialog/label/label.md#label), [`Dialog`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialog) | ele tem filhos *e* desenha, ou precisa de métodos |

## As duas metades

A metade em marcação:

```nml
from navml.widgets.dialog.control import Control

#: A caption that belongs to the control beside it.
Label(Control):
    #: The caption, with one ``~A~`` run marking the letter that reaches it.
    property text: ""

    #: ``left``, ``center`` or ``right``.
    property align: "left"
```

A metade escrita à mão nomeia a mesma classe e a mesma base que a marcação, nunca a classe gerada:

```python
# label.py
from navkit.screen import Surface
from navml.widgets.dialog.control import Control


class Label(Control):
    """A caption that belongs to the control beside it."""

    def render(self, surface: Surface) -> None:
        surface.draw_text(0, 0, self.text, self.style, self.width)
```

- Um `__init__` escrito à mão chama `super().__init__(**kwargs)` primeiro; todo filho com um `id` existe depois disso.
- As propriedades declaradas de um componente chegam como argumentos nomeados: `Label(text="~N~ame", link=entry)`. Um
  argumento nomeado desconhecido lança uma exceção.
- [`Component.built()`](../../reference/navml/component.md#componentbuilt) é executado quando a árvore inteira existe,
  incluindo os filhos de um documento derivado. Sobrescreva-o para um trabalho que precisa de todos os filhos, mas
  não de uma aplicação.
- Uma propriedade que as expressões da marcação leem precisa ser declarada na marcação (`property`), não só em Python.

## Diretórios e `__init__.py`

Todo componente ganha um diretório com o nome do seu módulo, e os arquivos repetem esse nome. O `__init__.py` do
diretório reexporta a classe:

```python
"""The ``Label`` component."""

from navml.widgets.dialog.label.label import Label

__all__ = ["Label"]
```

Um pacote de componentes se registra uma vez, no seu próprio `__init__.py`, para que a sua marcação seja encontrada
na importação:

```python
import navml

navml.register(__name__)
```

Os componentes são agrupados (`navml/widgets/dialog/`, `navml/widgets/menu/`, `navigator/widgets/manager/`). O
`__init__.py` de um grupo contém uma docstring e nada mais: importar um componente não pode importar os seus
vizinhos, porque o build de um documento importa os componentes que ele usa.

## Build

Depois de editar qualquer `.nml`, gere de novo. Nomeie todo pacote que contém marcação:

```sh
./venv/bin/python -m navml build navkit navml navigator
./venv/bin/python -m navml build --check navkit navml navigator
```

`--check` não escreve nada e sai com 1 quando um arquivo gerado não corresponde mais à sua marcação. O stub `.pyi`
também copia os métodos e as importações da metade escrita à mão, então editar o `.py` de um componente (ou um dos
seus mixins) pode deixá-lo desatualizado também: faça o build de novo depois disso também.

- Um arquivo gerado começa com `# navml: generated` e só é sobrescrito se começar assim.
- Nunca edite `*_nml.py` ou `.pyi` à mão; o próximo build os substitui.
- O `python -m navml build` sem argumentos faz o build apenas do pacote `navml` instalado.

O mesmo build é uma função, [`navml.build.build()`](../../reference/navml/build.md#build). Este exemplo faz o build de
um componente num pacote descartável e o usa:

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

## Derivando de um componente

Um documento deriva de outro componente como de qualquer classe. Os seus próprios filhos são construídos depois dos
da base, e as suas linhas de propriedade definem o que a base declara:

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

`modal_width: 52` atribui uma propriedade a partir da qual a base vincula a sua geometria. Escrever `width: 52` em
vez disso atribuiria sobre o vínculo da base e lançaria uma exceção.

## Componentes só em Python

Um componente sem marcação é uma classe comum num diretório de componente, com o mesmo `__init__.py`. Ele recebe
argumentos nomeados como qualquer `Widget`:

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

## Dividindo uma classe grande em mixins

Uma metade escrita à mão grande demais para um arquivo é dividida por funcionalidade em módulos
[`Mixin`](../../reference/navkit/widget.md#mixin) no diretório do componente. Cada um contém só métodos; o estado,
`keys` e `checks` ficam na classe.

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

- Os mixins vêm primeiro nas bases; a base da marcação vem por último.
- Um mixin não pode declarar `keys`, `checks`, `enables` nem nenhum `reactive`/`computed`; isso é recusado na
  importação.
- Todo método `on_*` é `async def`, num mixin como em qualquer lugar.
- Os auxiliares que vários mixins compartilham ficam num módulo irmão (`helpers.py`), não no `.py` da classe, o que
  seria uma importação circular.
- Uma classe só em Python dividida (sem `.nml`) ganha um `<stem>_surface.pyi` gerado, que os seus mixins importam como
  `_Base` sob `TYPE_CHECKING`; `navml build` o escreve.
