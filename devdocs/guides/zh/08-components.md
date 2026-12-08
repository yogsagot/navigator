<!-- source: 2211cbe34092 -->
# 组件

组件就是一个控件（widget）类，用标记、用 Python 或两者兼用来编写。本页介绍两半如何配合、文件放在哪里以及如何构建它们。

## 文件

`navml/widgets/dialog/label/` 中是一个两半都有的组件：

```text
label/
    __init__.py      re-exports Label
    label.nml        the markup half: declarations and children
    label.py         the hand-written half: painting, methods, handlers
    label_nml.py     generated from label.nml -- never edit
    label.pyi        generated type stub -- never edit
```

`from navml.widgets.dialog.label import Label` 得到的是合并后的类。导入时，生成的类成为手写类的基类，因此 `label.py` 能看到标记声明的每个属性和子控件。

对于导入组件的一方，这三种形态可以互换：

| 形态 | 示例 | 何时使用 |
|---|---|---|
| 仅标记 | [`Field`](../../reference/navml/widgets/dialog/field/field.md#field) | 它只声明并放置子控件 |
| 仅 Python | [`CheckBoxes`](../../reference/navml/widgets/dialog/check_boxes/check_boxes.md#checkboxes) | 它没有什么用标记表达会更好的声明 |
| 两者兼有 | [`Label`](../../reference/navml/widgets/dialog/label/label.md#label)、[`Dialog`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialog) | 它既有子控件*又*要绘制，或者需要方法 |

## 两半

标记的一半：

```nml
from navml.widgets.dialog.control import Control

#: A caption that belongs to the control beside it.
Label(Control):
    #: The caption, with one ``~A~`` run marking the letter that reaches it.
    property text: ""

    #: ``left``, ``center`` or ``right``.
    property align: "left"
```

手写的一半使用与标记相同的类名和相同的基类，绝不使用生成的类：

```python
# label.py
from navkit.screen import Surface
from navml.widgets.dialog.control import Control


class Label(Control):
    """A caption that belongs to the control beside it."""

    def render(self, surface: Surface) -> None:
        surface.draw_text(0, 0, self.text, self.style, self.width)
```

- 手写的 `__init__` 首先调用 `super().__init__(**kwargs)`；调用之后，每个带 `id` 的子控件都已存在。
- 组件声明的属性以关键字参数的形式传入：`Label(text="~N~ame", link=entry)`。未知的关键字会抛出异常。
- [`Component.built()`](../../reference/navml/component.md#componentbuilt) 在整棵树（包括派生文档的子控件）都存在后运行一次。对于需要所有子控件但不需要应用程序的工作，重写它。
- 标记的表达式所读取的属性必须在标记中声明（`property`），不能只在 Python 中声明。

## 目录和 `__init__.py`

每个组件都有一个以其模块命名的目录，其中的文件重复这个名称。目录的 `__init__.py` 重新导出这个类：

```python
"""The ``Label`` component."""

from navml.widgets.dialog.label.label import Label

__all__ = ["Label"]
```

组件包在它自己的 `__init__.py` 中注册一次，这样导入时就能找到它的标记：

```python
import navml

navml.register(__name__)
```

组件按组存放（`navml/widgets/dialog/`、`navml/widgets/menu/`、`navigator/widgets/manager/`）。组的 `__init__.py` 只包含一个文档字符串：导入一个组件不能连带导入它的邻居，因为构建文档时会导入它所用的组件。

## 构建

编辑任何 `.nml` 之后，重新生成。列出每个包含标记的包：

```sh
./venv/bin/python -m navml build navkit navml navigator
./venv/bin/python -m navml build --check navkit navml navigator
```

`--check` 不写任何文件，当某个生成的文件与其标记不再一致时以 1 退出。`.pyi` 存根还会复制手写一半的方法和导入，所以编辑组件的 `.py`（或它的某个混入类，即 mixin）也可能让它过时：之后同样要重新构建。

- 生成的文件以 `# navml: generated` 开头，并且只有在以此开头时才会被覆盖。
- 绝不要手工编辑 `*_nml.py` 或 `.pyi`；下一次构建会替换它们。
- 不带参数的 `python -m navml build` 只构建已安装的 `navml` 包。

同样的构建也是一个函数：[`navml.build.build()`](../../reference/navml/build.md#build)。下面的代码在一个临时包中构建组件并使用它：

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

## 从组件派生

文档可以像任何类一样从另一个组件派生。它自己的子控件在基类的子控件之后构建，它的属性行设置基类声明的属性：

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

`modal_width: 52` 赋值的是基类据以绑定其几何尺寸的属性。如果改写成 `width: 52`，就会在基类的绑定上赋值并抛出异常。

## 仅 Python 的组件

没有标记的组件是组件目录中的一个普通类，带有同样的 `__init__.py`。它像任何 `Widget` 一样接受关键字参数：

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

## 把大类拆分成混入类

对一个文件来说太大的手写一半，按功能拆分到组件目录中的 [`Mixin`](../../reference/navkit/widget.md#mixin) 模块里。每个模块只包含方法；状态、`keys` 和 `checks` 留在类中。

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

- 混入类在基类列表中排在前面；标记的基类排在最后。
- 混入类不能声明 `keys`、`checks`、`enables` 或任何 `reactive`/`computed`；导入时会被拒绝。
- 每个 `on_*` 方法都是 `async def`，在混入类中也一样。
- 多个混入类共用的辅助函数放在同级模块（`helpers.py`）中，而不是放在类的 `.py` 中，否则会形成循环导入。
- 拆分后的仅 Python 类（没有 `.nml`）会得到一个生成的 `<stem>_surface.pyi`，它的混入类在 `TYPE_CHECKING` 下将其作为 `_Base` 导入；由 `navml build` 写出。
