<!-- source: e62469c39342 -->
# 撰寫外掛程式

外掛程式是一個帶有 `plugin.toml` 的 Python 套件，在 Navigator 啟動時載入。本頁從零開始建立一個外掛程式，直到有一個經過測試的命令；[PLUGINS.md](../../../PLUGINS.md) 是外掛程式可以註冊之內容的完整參考，[`examples/plugins/protect`](../../../examples/plugins/protect/navigator_plugin_protect/__init__.py) 和 [`plugins/git`](../../../plugins/git/README.md) 則是可實際運作的範例。

## 從骨架開始

```sh
nav plugin new hello --name "Hello"     # writes ./navigator-plugin-hello, builds its markup
nav --plugin-dev navigator-plugin-hello # Navigator with it loaded from there
nav plugin check navigator-plugin-hello # what would keep it out of Navigator or the plugin index
```

在原始碼的工作副本中，`nav` 就是 `./venv/bin/python -m navigator`。它所寫出的專案：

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

Navigator 讀取它時不會匯入外掛程式，因此已停用或不相容的外掛程式永遠不會執行。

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

## 外掛程式類別

`entry` 指定一個 [`Plugin`](../../reference/navigator/plugin.md#plugin) 子類別。三個方法都是選用的：

- `register()` 在啟動時、任何畫面出現之前執行：訂閱掛鉤，註冊命令和視窗種類。
- `start(app)` 在桌面繪製完成後執行：加入選單項目和按鍵。
- `stop(app)` 在結束時執行。

透過 `self.host`（一個 [`Host`](../../reference/navigator/lib/plugins/README.md#host)）所做的一切，都會在外掛程式停止或失敗時復原，因此 `stop` 很少有事要做。

一個外掛程式，帶有一個設定、一個掛在選單項目和按鍵上的命令，以及一個拒絕刪除的掛鉤：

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

注意事項：

- `register_command` 用於沒有任何控制項處理的命令；處理常式是 `async def handler(app, command)`。傳入 `refusal=lambda app, command: "..."` 可以附上原因並使它變成灰色。
- `register_keys` 只填入空閒的按鍵，使用者自己的繫結優先。繫結在 `type(app)` 上的按鍵在任何地方都有效，繫結在控制項類別（`Manager`、`FileEditor`）上的則只在那裡有效。
- 外掛程式擁有的每個名稱都以 `plugin_<id>` 開頭：設定區段、資料表、樣式表、視窗種類。
- 每個標題都使用 `navkit.i18n.tr`，並在 `locales/` 中隨附翻譯目錄。
- 掛鉤、它們的酬載，以及哪些可以被否決，列在 [PLUGINS.md](../../../PLUGINS.md#hooks-watch-or-refuse-what-happens) 中。

每個處理常式都要遵守的規則就是 Navigator 自己的規則：處理常式用 `async def`，不在迴圈上存取磁碟或網路（用 `asyncio.to_thread`），對話方塊以 `spawn` 啟動而不是 await。

## 標記

外掛程式可以包含 `.nml` 元件（骨架中的 `hello_dialog/`）。Navigator 載入外掛程式時從不編譯標記，因此產生的那一半要隨外掛程式一起發佈：

```sh
cd navigator-plugin-hello
python -m navml build navigator_plugin_hello          # after editing any .nml
python -m navml build --check navigator_plugin_hello  # what nav plugin check runs
```

## 載入外掛程式

```sh
nav --plugin-dev navigator-plugin-hello   # this session only; repeatable
nav --no-plugins                          # none at all
```

Navigator 還會在這些地方尋找：`navigator.ini` 旁邊的 `plugins/`（每個外掛程式套件一個目錄）、`nav plugin install` 放在 `~/.local/share/navigator/plugins/` 中的外掛程式，以及具有 `navigator.plugins` 進入點的已安裝套件。無法匯入或引發例外的外掛程式會被略過，錯誤會寫入 `errors.log` 並顯示一則快顯通知；它永遠不會讓 Navigator 停止。

## `nav plugin check`

每次發行前都要執行它；CI 也應該執行。

```sh
nav plugin check navigator-plugin-hello            # manifest, entry point, generated markup, catalogues, a real load
nav plugin check --no-load navigator-plugin-hello  # without importing it
```

每個問題一行：阻止外掛程式載入或被列出的是 *error*，其餘的是 *warning*；有 error 時結束狀態為 1。

## 測試外掛程式

[`navigator.testing`](../../reference/navigator/testing.md) 不需要 pytest。[`Sandbox`](../../reference/navigator/testing.md#sandbox) 把每個 XDG 目錄、設定、資料庫和掛鉤都放進用完即丟的狀態，[`plugin_app()`](../../reference/navigator/testing.md#plugin_app) 則在假終端機上建立一個 Navigator，並以真正的載入器載入外掛程式。`run_app` 會啟動外掛程式，並在最後停止它。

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

同樣的測試，針對範例外掛程式執行：對受保護的檔案按 F8 會被拒絕，檔案仍然存在。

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

[測試](16-testing.md)一章介紹 `run_app`、`Until` 和其他等待方式。

## 發佈

建置 wheel（`python -m build`），把它發佈到 PyPI 或 GitHub release，然後開一個新增 `plugin-index/entries/<id>.toml` 的 pull request；之後 `nav plugin install <id>` 就能找到它。步驟請見 [PLUGINS.md](../../../PLUGINS.md#publishing-a-plugin)。
