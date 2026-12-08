<!-- source: 2211cbe34092 -->
# 컴포넌트

컴포넌트는 마크업이나 Python, 또는 둘 다로 작성한 위젯 클래스 하나입니다. 이 페이지에서는 두 절반이 어떻게 맞물리는지, 파일을 어디에 두는지, 어떻게 빌드하는지를 다룹니다.

## 파일

`navml/widgets/dialog/label/`에는 두 절반을 모두 가진 컴포넌트가 있습니다.

```text
label/
    __init__.py      re-exports Label
    label.nml        the markup half: declarations and children
    label.py         the hand-written half: painting, methods, handlers
    label_nml.py     generated from label.nml -- never edit
    label.pyi        generated type stub -- never edit
```

`from navml.widgets.dialog.label import Label`은 병합된 클래스를 줍니다. 임포트할 때 생성된 클래스가 직접 작성한 클래스의 기반 클래스가 되므로, `label.py`는 마크업이 선언하는 모든 프로퍼티와 자식을 볼 수 있습니다.

컴포넌트를 임포트하는 쪽에서 보면 세 가지 형태는 서로 바꿔 쓸 수 있습니다.

| 형태 | 예 | 언제 |
|---|---|---|
| 마크업만 | [`Field`](../../reference/navml/widgets/dialog/field/field.md#field) | 선언하고 자식을 배치하기만 할 때 |
| Python만 | [`CheckBoxes`](../../reference/navml/widgets/dialog/check_boxes/check_boxes.md#checkboxes) | 마크업이 더 잘 표현할 선언이 없을 때 |
| 둘 다 | [`Label`](../../reference/navml/widgets/dialog/label/label.md#label), [`Dialog`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialog) | 자식이 있으면서 *동시에* 그리기도 하거나 메서드가 필요할 때 |

## 두 절반

마크업 절반:

```nml
from navml.widgets.dialog.control import Control

#: A caption that belongs to the control beside it.
Label(Control):
    #: The caption, with one ``~A~`` run marking the letter that reaches it.
    property text: ""

    #: ``left``, ``center`` or ``right``.
    property align: "left"
```

직접 작성한 절반은 마크업과 같은 클래스 이름과 같은 기반 클래스를 지정하며, 생성된 클래스는 절대 지정하지 않습니다.

```python
# label.py
from navkit.screen import Surface
from navml.widgets.dialog.control import Control


class Label(Control):
    """A caption that belongs to the control beside it."""

    def render(self, surface: Surface) -> None:
        surface.draw_text(0, 0, self.text, self.style, self.width)
```

- 직접 작성한 `__init__`은 먼저 `super().__init__(**kwargs)`를 호출합니다. 그 뒤에는 `id`가 있는 모든 자식이 존재합니다.
- 컴포넌트가 선언한 프로퍼티는 키워드 인자로 들어옵니다: `Label(text="~N~ame", link=entry)`. 알 수 없는 키워드는 예외를 발생시킵니다.
- [`Component.built()`](../../reference/navml/component.md#componentbuilt)는 파생 문서의 자식까지 포함해 트리 전체가 존재하게 된 뒤 한 번 실행됩니다. 모든 자식이 필요하지만 애플리케이션은 필요 없는 작업이라면 이것을 오버라이드하십시오.
- 마크업의 식이 읽는 프로퍼티는 Python에서만이 아니라 마크업에서(`property`로) 선언해야 합니다.

## 디렉터리와 `__init__.py`

모든 컴포넌트는 모듈 이름을 딴 디렉터리를 가지며, 파일들도 그 이름을 되풀이합니다. 디렉터리의 `__init__.py`는 클래스를 다시 내보냅니다(re-export).

```python
"""The ``Label`` component."""

from navml.widgets.dialog.label.label import Label

__all__ = ["Label"]
```

컴포넌트 패키지는 자신의 `__init__.py`에서 한 번 자신을 등록하며, 그래야 임포트할 때 그 마크업을 찾을 수 있습니다.

```python
import navml

navml.register(__name__)
```

컴포넌트는 그룹으로 묶입니다(`navml/widgets/dialog/`, `navml/widgets/menu/`, `navigator/widgets/manager/`). 그룹의 `__init__.py`에는 docstring만 두고 다른 것은 두지 않습니다. 문서를 빌드하면 그 문서가 쓰는 컴포넌트를 임포트하므로, 컴포넌트 하나를 임포트할 때 이웃 컴포넌트까지 임포트되어서는 안 되기 때문입니다.

## 빌드

`.nml`을 수정한 뒤에는 다시 생성하십시오. 마크업이 있는 패키지를 모두 지정합니다.

```sh
./venv/bin/python -m navml build navkit navml navigator
./venv/bin/python -m navml build --check navkit navml navigator
```

`--check`는 아무것도 쓰지 않으며, 생성된 파일이 더 이상 마크업과 일치하지 않으면 1로 종료합니다. `.pyi` 스텁은 직접 작성한 절반의 메서드와 임포트도 복사하므로, 컴포넌트의 `.py`(또는 그 믹스인 하나)를 수정해도 스텁이 낡을 수 있습니다. 그 뒤에도 다시 빌드하십시오.

- 생성된 파일은 `# navml: generated`로 시작하며, 그렇게 시작하는 파일만 덮어씁니다.
- `*_nml.py`나 `.pyi`를 절대 직접 수정하지 마십시오. 다음 빌드가 이것들을 바꿔 놓습니다.
- 인자 없는 `python -m navml build`는 설치된 `navml` 패키지만 빌드합니다.

같은 빌드는 함수 [`navml.build.build()`](../../reference/navml/build.md#build)이기도 합니다. 다음은 일회용 패키지에 컴포넌트를 빌드하고 사용하는 예입니다.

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

## 컴포넌트에서 파생하기

문서는 다른 컴포넌트에서 여느 클래스처럼 파생합니다. 문서 자신의 자식은 기반 클래스의 자식 다음에 만들어지며, 그 프로퍼티 줄은 기반 클래스가 선언한 것을 설정합니다.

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

`modal_width: 52`는 기반 클래스가 자신의 지오메트리를 바인딩하는 근거가 되는 프로퍼티에 대입합니다. 대신 `width: 52`라고 쓰면 기반 클래스의 바인딩 위에 대입하게 되어 예외가 발생합니다.

## Python만으로 된 컴포넌트

마크업이 없는 컴포넌트는 컴포넌트 디렉터리에 있는 평범한 클래스이며, `__init__.py`도 같습니다. 여느 `Widget`처럼 키워드 인자를 받습니다.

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

## 큰 클래스를 믹스인으로 나누기

한 파일에 담기에 너무 큰 직접 작성한 절반은 기능별로 컴포넌트 디렉터리 안의 [`Mixin`](../../reference/navkit/widget.md#mixin) 모듈들로 나눕니다. 각 모듈은 메서드만 담고, 상태와 `keys`, `checks`는 클래스에 남습니다.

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

- 기반 클래스 목록에서 믹스인이 먼저 오고, 마크업의 기반 클래스가 마지막에 옵니다.
- 믹스인은 `keys`, `checks`, `enables`나 어떤 `reactive`/`computed`도 선언할 수 없습니다. 그러면 임포트할 때 거부됩니다.
- 모든 `on_*` 메서드는 다른 곳에서와 마찬가지로 믹스인에서도 `async def`입니다.
- 여러 믹스인이 함께 쓰는 헬퍼는 형제 모듈(`helpers.py`)에 둡니다. 클래스의 `.py`에 두면 임포트 순환이 생깁니다.
- 믹스인으로 나눈 Python만으로 된 클래스(`.nml` 없음)는 생성된 `<stem>_surface.pyi`를 가지며, 그 믹스인들은 `TYPE_CHECKING` 아래에서 이것을 `_Base`로 임포트합니다. `navml build`가 이 파일을 씁니다.
