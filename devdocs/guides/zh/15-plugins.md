<!-- source: e62469c39342 -->
# 编写插件

插件是一个带有 `plugin.toml` 的 Python 包，在 Navigator 启动时加载。本页从零开始构建一个插件，直到得到一个经过测试的命令；[PLUGINS.md](../../../PLUGINS.md) 是插件可以注册的全部内容的完整参考，[`examples/plugins/protect`](../../../examples/plugins/protect/navigator_plugin_protect/__init__.py) 和 [`plugins/git`](../../../plugins/git/README.md) 是可以运行的插件。

## 从骨架开始

```sh
nav plugin new hello --name "Hello"     # writes ./navigator-plugin-hello, builds its markup
nav --plugin-dev navigator-plugin-hello # Navigator with it loaded from there
nav plugin check navigator-plugin-hello # what would keep it out of Navigator or the plugin index
```

在源码检出目录中，`nav` 就是 `./venv/bin/python -m navigator`。它生成的项目：

```
navigator-plugin-hello/
  pyproject.toml                 # builds the wheel; the navigator.plugins entry point
  navigator_plugin_hello/
    plugin.toml                  # what the plugin is
    __init__.py                  # the Plugin subclass plugin.toml names
    hello_dialog/                # a .nml component with its generated halves
    locales/                     # translations
    docs/en/README.md            # its F1 page
  tests/test_plugin.py
```

## `plugin.toml`

Navigator 读取它时不会导入插件，因此被禁用或不兼容的插件永远不会运行。

```toml
id = "hello"                     # lower-case letters and digits: owns every name plugin_hello*
name = "Hello"
version = "0.1.0"
api = 1                          # navigator.plugin.API_VERSION it was written for
entry = "navigator_plugin_hello:HelloPlugin"
description = "Says hello"
license = "MIT"

[data]                           # what `nav plugin remove --purge` deletes
settings = true
tables = false
keybindings = false
```

## 插件类

`entry` 指定一个 [`Plugin`](../../reference/navigator/plugin.md#plugin) 子类。三个方法都是可选的：

- `register()` 在启动时、任何屏幕出现之前运行：订阅钩子，注册命令和窗口类型。
- `start(app)` 在桌面绘制完成后运行：添加菜单项和按键。
- `stop(app)` 在退出时运行。

通过 `self.host`（一个 [`Host`](../../reference/navigator/lib/plugins/README.md#host)）完成的一切，在插件停止或失败时都会被撤销，因此 `stop` 很少有事可做。

一个带有一项设置、一个挂在菜单项和按键上的命令，以及一个拒绝删除的钩子的插件：

```python
from __future__ import annotations

from typing import Any, cast

from navkit.commands import Command
from navkit.i18n import tr

from navigator.plugin import Plugin
from navigator.settings import SETTINGS, Section, Setting


class HelloData(Section):
    """[plugin_hello] in navigator.ini."""

    name = "plugin_hello"
    title = "Hello"

    greeting: str = Setting("Hello from a plugin", doc="What the Hello box says")
    keep_mask: str = Setting("*.keep", doc="Names F8 refuses to erase")


def settings() -> HelloData:
    return cast(HelloData, getattr(SETTINGS, HelloData.name))


class ShowHello(Command):
    """Utilities > Hello: its title is what the command palette lists."""

    title = "Hello"


async def show_hello(app: Any, command: ShowHello) -> None:
    """Runs on the loop: start the dialog, never wait for it here."""
    from navml.widgets.dialog.dialog import Dialog

    app.shell.spawn(Dialog(title=tr("Hello"), prompt=settings().greeting, buttons="ok").execute(app))


def refuse_kept(call: Any) -> None:
    """file.erase, before: a match refuses the whole erase, and Navigator shows the reason."""
    import fnmatch

    kept = [source.name for source in call["sources"] if fnmatch.fnmatch(source.name, settings().keep_mask)]
    if kept:
        call.veto(tr("Kept: {names}").format(names=", ".join(kept)))


class HelloPlugin(Plugin):
    sections = (HelloData,)             # registered for it before register()

    def register(self) -> None:
        self.host.register_command(ShowHello, show_hello)
        self.host.on("file.erase", refuse_kept, phase="before")

    async def start(self, app: Any) -> None:
        self.host.add_menu_item(app.shell.menu.utilities, tr("~H~ello..."), ShowHello)
        self.host.register_keys(type(app), {"ctrl+shift+h": ShowHello})
```

说明：

- `register_command` 用于没有任何控件处理的命令；处理函数是 `async def handler(app, command)`。传入 `refusal=lambda app, command: "..."` 可以将其变灰并给出原因。
- `register_keys` 只占用空闲的按键，并且用户自己的按键绑定优先。绑定在 `type(app)` 上的按键在任何地方都有效，绑定在某个控件类（`Manager`、`FileEditor`）上的按键只在那里有效。
- 插件拥有的每个名称都以 `plugin_<id>` 开头：设置节、表、样式表、窗口类型。
- 每个标题都使用 `navkit.i18n.tr`，并在 `locales/` 中附带翻译目录。
- 钩子、它们的载荷以及哪些可以被否决，列在 [PLUGINS.md](../../../PLUGINS.md#hooks-watch-or-refuse-what-happens) 中。

每个处理函数都要遵守的规则就是 Navigator 自己的规则：处理函数用 `async def`，不在循环上访问磁盘或网络（用 `asyncio.to_thread`），对话框用 `spawn` 启动而不是等待它。

## 标记

插件可以包含 `.nml` 组件（骨架中的 `hello_dialog/`）。Navigator 加载插件时从不编译标记，因此生成的两半要随插件一起发布：

```sh
cd navigator-plugin-hello
python -m navml build navigator_plugin_hello          # after editing any .nml
python -m navml build --check navigator_plugin_hello  # what nav plugin check runs
```

## 加载插件

```sh
nav --plugin-dev navigator-plugin-hello   # this session only; repeatable
nav --no-plugins                          # none at all
```

Navigator 还会在以下位置查找：`navigator.ini` 旁边的 `plugins/`（每个插件包一个目录）、`nav plugin install` 放到 `~/.local/share/navigator/plugins/` 中的插件，以及带有 `navigator.plugins` 入口点的已安装包。导入失败或抛出异常的插件会被跳过，错误写入 `errors.log` 并显示一条提示消息；它绝不会让 Navigator 停止运行。

## `nav plugin check`

每次发布之前都运行它；CI 也应该运行。

```sh
nav plugin check navigator-plugin-hello            # manifest, entry point, generated markup, catalogues, a real load
nav plugin check --no-load navigator-plugin-hello  # without importing it
```

每个问题占一行，阻止插件加载或被列出的问题标为 *error*，其余的标为 *warning*；有 error 时退出状态为 1。

## 测试插件

[`navigator.testing`](../../reference/navigator/testing.md) 不需要 pytest。[`Sandbox`](../../reference/navigator/testing.md#sandbox) 把每个 XDG 目录、设置、数据库和钩子都置于一次性的状态中，[`plugin_app()`](../../reference/navigator/testing.md#plugin_app) 在一个假终端上构建 Navigator，并用真正的加载器加载插件。`run_app` 启动插件，并在结束时停止它。

```python
from pathlib import Path

from navkit.events import KeyEvent
from navigator.testing import Sandbox, Until, plugin_app, run_app

PACKAGE = Path(__file__).resolve().parent.parent / "navigator_plugin_hello"


def started(app) -> bool:
    return app.plugins.get("hello").state == "started"


def test_the_key_opens_the_box(tmp_path):
    with Sandbox(tmp_path):
        app = plugin_app(PACKAGE)
        seen = {}
        run_app(app, [
            Until(started),
            KeyEvent("h", ctrl=True, shift=True),
            Until(lambda a: a.modal is not None),
            lambda a: seen.update(prompt=str(a.modal.prompt)),
            KeyEvent("escape"),
        ])
        assert seen["prompt"] == "Hello from a plugin"
        assert app.plugins.get("hello").state == "stopped"
```

同样的测试，针对示例插件：在受保护的文件上按 F8 会被拒绝，文件保留下来。

<!-- test -->
```python
from pathlib import Path

import navigator
from navkit.events import KeyEvent
from navigator.testing import Sandbox, Until, plugin_app, run_app

PACKAGE = Path(navigator.__file__).parent.parent / "examples/plugins/protect/navigator_plugin_protect"
files = Path("files").resolve()
files.mkdir()
(files / "notes.keep").write_text("keep me")


def started(app) -> bool:
    return app.plugins.get("protect").state == "started"


with Sandbox(Path("home").resolve()):
    app = plugin_app(PACKAGE, directory=files)
    toasts = []
    run_app(app, [
        Until(started),
        lambda a: setattr(a.shell, "toast", lambda text, **kw: toasts.append(text)),
        Until(lambda a: a.manager.left.items),
        KeyEvent("end"),                        # the cursor on notes.keep
        KeyEvent("f8"),
        Until(lambda a: a.modal is not None),   # the Delete box
        KeyEvent("enter"),
        Until(lambda a: toasts),
    ])

assert (files / "notes.keep").exists()
assert toasts == ["Protected: notes.keep"]
assert app.plugins.get("protect").state == "stopped"
```

[测试](16-testing.md) 介绍 `run_app`、`Until` 以及其他等待方式。

## 发布

构建 wheel（`python -m build`），把它发布到 PyPI 或 GitHub release 上，然后提交一个添加 `plugin-index/entries/<id>.toml` 的拉取请求；之后 `nav plugin install <id>` 就能找到它。具体步骤见 [PLUGINS.md](../../../PLUGINS.md#publishing-a-plugin)。
