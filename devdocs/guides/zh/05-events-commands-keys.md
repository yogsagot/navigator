<!-- source: 720aa5a61f92 -->
# 事件、命令和按键

输入向下传到拥有焦点的控件（widget）；控件自己的事件则从它向上传。命令是用户通过按键、菜单或按钮请求的事件，无论键盘焦点在哪里。

## 事件及其处理函数

[`Event`](../../reference/navkit/events.md#event) 是一个冻结（frozen）的 dataclass。它的处理函数名由类名推导而来：去掉 `Event`，把其余部分转成 snake_case，再加上前缀 `on_`。

| 事件 | 处理函数 |
|---|---|
| `KeyEvent` | `on_key` |
| `MouseClickEvent` | `on_mouse_click` |
| `DoubleClickEvent` | `on_double_click` |
| `PasteEvent` | `on_paste` |
| `ClickEvent`（你自己的） | `on_click` |
| `MakeDirectory`（一个命令） | `on_make_directory` |

每个处理函数都是 `async def`，处理了事件时返回 `True`。

## 发出自己的事件

声明事件，把它列入控件的 `emits`，然后用 [`emit()`](../../reference/navkit/widget.md#widgetemit) 发出。事件先到达控件本身，再依次到达每个祖先，最后到达应用程序，在第一个返回 `True` 的处理函数处停止。

```python
from dataclasses import dataclass

from navkit.events import Event


@dataclass(frozen=True, slots=True)
class PickedEvent(Event):  # handled by on_picked
    name: str
```

<!-- test -->
```python
from navkit.application import Application
from navkit.events import Event, KeyEvent
from navkit.widget import Widget
from navigator.testing import FakeTerminal, run_app


class PickedEvent(Event):  # no fields, so no @dataclass needed
    pass


class Chooser(Widget):
    emits = (PickedEvent,)

    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.can_focus = True

    async def on_key(self, event):
        if event.matches("enter"):
            await self.emit(PickedEvent())
            return True
        return False


class Window(Widget):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.picked = 0
        self.chooser = self.add(Chooser())

    async def on_picked(self, event):
        self.picked += 1
        return True


window = Window()
app = Application(window, terminal=FakeTerminal())
window.chooser.focus()
run_app(app, [KeyEvent("enter")])
assert window.picked == 1
```

标记按 id 把子控件的事件连接到方法：`on_<id>_<event>`（参见 [`.nml` 语言](07-nml-syntax.md)）。

## 命令

[`Command`](../../reference/navkit/commands.md#command) 是带有 `title` 的事件，供菜单和按键栏使用。它从拥有焦点的控件向外发出，所以**由最近的拥有处理函数的控件来执行**，不管按键是谁绑定的。

```python
from dataclasses import dataclass

from navkit.commands import Command


class MakeDirectory(Command):
    title = "Make directory"
    key_title = "MkDir"  # shorter, for the key bar


@dataclass(frozen=True, slots=True)
class GoTo(Command):  # a command with fields is a dataclass
    title = "Go to"
    line: int = 0
```

## 按键表

控件的 `keys` 把按键描述映射到命令。当按键到达焦点路径上的某个控件时，先查它的按键表，再交给它的 `on_key`。按键表沿类层次合并，子类的绑定优先。

<!-- test -->
```python
from navkit.application import Application
from navkit.commands import Command
from navkit.events import KeyEvent
from navkit.widget import Widget
from navigator.testing import FakeTerminal, run_app


class Save(Command):
    title = "Save"


class Editor(Widget):
    keys = {"ctrl+s": Save, "f2": Save}

    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.can_focus = True
        self.saved = 0
        self.modified = False

    def refusal(self, command):
        if isinstance(command, Save) and not self.modified:
            return "Nothing to save"
        return ""

    async def on_save(self, command):
        self.saved += 1
        self.modified = False
        return True

    async def on_key(self, event):
        if event.is_printable:
            self.modified = True
            return True
        return False


editor = Editor()
app = Application(editor, terminal=FakeTerminal())
editor.focus()
run_app(app, [KeyEvent("f2"), KeyEvent("a", "a"), KeyEvent("s", ctrl=True)])
assert editor.saved == 1  # the first F2 found Save disabled, so the key fell through
assert not app.command_enabled(Save)
```

- **按键描述**用小写，修饰键按 `ctrl+alt+shift+super` 的顺序；空格写作 `space`，`+` 写作 `plus`。组合序列（chord）是用空格分隔的几个按键：`"ctrl+k b"`。无法匹配任何按键的描述在创建类时就会被拒绝。
- **没有人处理的命令是禁用的**，禁用命令的按键会继续传下去，就像没有绑定一样。
- **由最近的处理函数决定。** 重写 [`refusal(command)`](../../reference/navkit/widget.md#widgetrefusal) 来说明为什么不行（变灰的菜单项或按键栏项会把它显示为提示）；[`enables()`](../../reference/navkit/widget.md#widgetenables) 就是 `not refusal(...)`。
- [`checks(command)`](../../reference/navkit/widget.md#widgetchecks) 对开关返回 `True`/`False`，菜单将其显示为勾号；对其他命令返回 `None`。
- 这些都应从响应式状态读取：菜单和按键栏每一帧都会询问它们。

在标记中，按键表是根上的 `keys:` 块：

```nml
from navkit.widget import Widget
from navml.widgets.dialog.commands import Cancel, Default

Picker(Widget):
    keys:
        escape: Cancel
        enter: Default
```

## 应用程序的按键表

`Application.keys` 先于任何控件被查询，用于必须在任何地方都有效的按键，并且**在有模态窗口时让开**。应用程序自己的 `on_key` 在这张表之后、控件之前看到按键。

```python
from navkit.application import Application
from navkit.commands import Command


class Quit(Command):
    title = "Quit"


class MyApp(Application):
    keys = {"alt+x": Quit, "f10": OpenMenu}

    async def on_quit(self, command):
        self.exit()
        return True
```

## 从代码中执行命令

[`run_command(binding, start=None)`](../../reference/navkit/app/input.md#inputrun_command) 请求一个命令，就像按下了它的按键一样；菜单项和按键栏按钮调用的就是它。[`command_enabled()`](../../reference/navkit/app/input.md#inputcommand_enabled) 和 [`command_checked()`](../../reference/navkit/app/input.md#inputcommand_checked) 回答菜单需要显示的内容。

```python
async def on_mouse_click(self, event):
    if event.action == "press":
        await self.application.run_command(GoTo(line=1))
        return True
    return False
```

## 按键栏

Navigator 的按键栏是从绑定中读出来的：[`app.bindings()`](../../reference/navkit/app/input.md#inputbindings) 给出从键盘当前所在位置能请求命令的每个按键，最近的在前。[`key_label()`](../../reference/navkit/commands.md#key_label) 把按键拼写成显示用的形式，[`key_for()`](../../reference/navkit/commands.md#key_for) 找出执行某个命令的按键。

<!-- test -->
```python
from navkit.application import Application
from navkit.commands import Command, key_for, key_label
from navkit.widget import Widget


class View(Command):
    title = "View"


class Edit(Command):
    title = "Edit"


class Files(Widget):
    keys = {"f3": View, "f4": Edit}

    async def on_view(self, command):
        return True


files = Files()
app = Application(files)
files.can_focus = True
files.focus()
assert {key: type(command) for key, command in app.bindings().items()} == {"f3": View, "f4": Edit}
assert app.command_enabled(View) and not app.command_enabled(Edit)  # nobody handles Edit
assert key_label(key_for(app, View)) == "F3"
```

因此按键栏完整地显示 *F3 查看*，而 *F4 编辑* 显示为灰色。控件不通过按键表处理的按键（列表的 Space、某种模式下的方向键）由 [`key_hints()`](../../reference/navkit/widget.md#widgetkey_hints) 以 `(label, caption)` 对的形式提供给按键栏。每个按键提示都属于按键栏，绝不放在窗口的边框上。
