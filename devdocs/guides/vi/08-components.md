<!-- source: 2211cbe34092 -->
# Thành phần

Một thành phần (component) là một lớp widget, được viết bằng markup, bằng Python, hoặc bằng cả hai. Trang này nói về cách hai nửa khớp với nhau, nơi đặt các tệp và cách build chúng.

## Các tệp

`navml/widgets/dialog/label/` chứa một thành phần có cả hai nửa:

```text
label/
    __init__.py      re-exports Label
    label.nml        the markup half: declarations and children
    label.py         the hand-written half: painting, methods, handlers
    label_nml.py     generated from label.nml -- never edit
    label.pyi        generated type stub -- never edit
```

`from navml.widgets.dialog.label import Label` cho ra lớp đã gộp. Khi import, lớp được sinh ra trở thành lớp cơ sở của lớp viết tay, nên `label.py` thấy mọi thuộc tính và widget con mà markup khai báo.

Với người import thành phần, ba dạng này có thể thay thế cho nhau:

| Dạng | Ví dụ | Khi nào |
|---|---|---|
| chỉ markup | [`Field`](../../reference/navml/widgets/dialog/field/field.md#field) | nó chỉ khai báo và đặt các widget con |
| chỉ Python | [`CheckBoxes`](../../reference/navml/widgets/dialog/check_boxes/check_boxes.md#checkboxes) | nó không khai báo gì mà markup diễn đạt tốt hơn |
| cả hai | [`Label`](../../reference/navml/widgets/dialog/label/label.md#label), [`Dialog`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialog) | nó có widget con *và* tự vẽ, hoặc cần phương thức |

## Hai nửa

Nửa markup:

```nml
from navml.widgets.dialog.control import Control

#: A caption that belongs to the control beside it.
Label(Control):
    #: The caption, with one ``~A~`` run marking the letter that reaches it.
    property text: ""

    #: ``left``, ``center`` or ``right``.
    property align: "left"
```

Nửa viết tay nêu tên cùng lớp và cùng lớp cơ sở như markup, không bao giờ nêu lớp được sinh ra:

```python
# label.py
from navkit.screen import Surface
from navml.widgets.dialog.control import Control


class Label(Control):
    """A caption that belongs to the control beside it."""

    def render(self, surface: Surface) -> None:
        surface.draw_text(0, 0, self.text, self.style, self.width)
```

- Một `__init__` viết tay gọi `super().__init__(**kwargs)` trước tiên; mọi widget con có `id` đều tồn tại sau lời gọi đó.
- Các thuộc tính đã khai báo của một thành phần đến dưới dạng đối số từ khóa: `Label(text="~N~ame", link=entry)`. Một từ khóa không xác định sẽ ném ngoại lệ.
- [`Component.built()`](../../reference/navml/component.md#componentbuilt) chạy khi toàn bộ cây đã tồn tại, kể cả các widget con của một tài liệu dẫn xuất. Hãy ghi đè nó cho công việc cần mọi widget con nhưng không cần ứng dụng.
- Một thuộc tính mà các biểu thức của markup đọc phải được khai báo trong markup (`property`), không chỉ trong Python.

## Thư mục và `__init__.py`

Mỗi thành phần có một thư mục mang tên module của nó, và các tệp lặp lại tên đó. `__init__.py` của thư mục tái xuất (re-export) lớp:

```python
"""The ``Label`` component."""

from navml.widgets.dialog.label.label import Label

__all__ = ["Label"]
```

Một gói (package) chứa các thành phần tự đăng ký một lần, trong `__init__.py` của chính nó, để markup của nó được tìm thấy khi import:

```python
import navml

navml.register(__name__)
```

Các thành phần được gom thành nhóm (`navml/widgets/dialog/`, `navml/widgets/menu/`, `navigator/widgets/manager/`). `__init__.py` của một nhóm chỉ chứa một docstring và không gì khác: import một thành phần không được import các thành phần lân cận của nó, vì việc build một tài liệu sẽ import các thành phần mà nó dùng.

## Build

Sau khi sửa bất kỳ tệp `.nml` nào, hãy sinh lại mã. Nêu tên mọi gói có chứa markup:

```sh
./venv/bin/python -m navml build navkit navml navigator
./venv/bin/python -m navml build --check navkit navml navigator
```

`--check` không ghi gì và thoát với mã 1 khi một tệp được sinh ra không còn khớp với markup của nó. Stub `.pyi` cũng chép các phương thức và import của nửa viết tay, nên việc sửa `.py` của một thành phần (hoặc một trong các mixin của nó) cũng có thể làm stub lỗi thời: hãy build lại cả sau những thay đổi đó.

- Một tệp được sinh ra bắt đầu bằng `# navml: generated` và chỉ bị ghi đè nếu nó có dòng đó.
- Không bao giờ sửa `*_nml.py` hoặc `.pyi` bằng tay; lần build tiếp theo sẽ thay thế chúng.
- Lệnh `python -m navml build` trơn chỉ build gói `navml` đã cài đặt.

Cùng bước build đó cũng là một hàm, [`navml.build.build()`](../../reference/navml/build.md#build). Ví dụ sau build một thành phần trong một gói dùng tạm rồi sử dụng nó:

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

## Dẫn xuất từ một thành phần

Một tài liệu dẫn xuất từ một thành phần khác như từ bất kỳ lớp nào. Các widget con của chính nó được dựng sau các widget con của lớp cơ sở, và các dòng thuộc tính của nó đặt những gì lớp cơ sở khai báo:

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

`modal_width: 52` gán một thuộc tính mà lớp cơ sở dùng để ràng buộc kích thước và vị trí của nó. Viết `width: 52` thay vào đó sẽ gán đè lên ràng buộc của lớp cơ sở và ném ngoại lệ.

## Thành phần chỉ có Python

Một thành phần không có markup là một lớp thông thường trong một thư mục thành phần, với cùng kiểu `__init__.py`. Nó nhận đối số từ khóa như mọi `Widget`:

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

## Tách một lớp lớn thành các mixin

Một nửa viết tay quá lớn cho một tệp được tách theo tính năng thành các module [`Mixin`](../../reference/navkit/widget.md#mixin) trong thư mục thành phần. Mỗi module chỉ chứa phương thức; trạng thái, `keys` và `checks` ở lại trong lớp.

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

- Các mixin đứng trước trong danh sách lớp cơ sở; lớp cơ sở của markup đứng cuối cùng.
- Một mixin không được khai báo `keys`, `checks`, `enables` hay bất kỳ `reactive`/`computed` nào; điều đó bị từ chối khi import.
- Mọi phương thức `on_*` đều là `async def`, trong mixin cũng như ở mọi nơi khác.
- Các hàm trợ giúp mà nhiều mixin dùng chung được đặt trong một module bên cạnh (`helpers.py`), không đặt trong `.py` của lớp, vì như vậy sẽ là import vòng.
- Một lớp chỉ có Python được tách ra (không có `.nml`) nhận một `<stem>_surface.pyi` được sinh ra, mà các mixin của nó import làm `_Base` dưới `TYPE_CHECKING`; `navml build` viết ra tệp đó.
