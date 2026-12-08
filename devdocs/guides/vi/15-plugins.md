<!-- source: e62469c39342 -->
# Viết plugin

Một plugin là một gói (package) Python có `plugin.toml`, được nạp khi Navigator khởi động. Trang này dựng một plugin từ con số không đến một lệnh đã được kiểm thử; [PLUGINS.md](../../../PLUGINS.md) là tài liệu tham khảo đầy đủ về những gì một plugin có thể đăng ký, còn [`examples/plugins/protect`](../../../examples/plugins/protect/navigator_plugin_protect/__init__.py) và [`plugins/git`](../../../plugins/git/README.md) là các plugin chạy thật.

## Bắt đầu từ bộ khung

```sh
nav plugin new hello --name "Hello"     # writes ./navigator-plugin-hello, builds its markup
nav --plugin-dev navigator-plugin-hello # Navigator with it loaded from there
nav plugin check navigator-plugin-hello # what would keep it out of Navigator or the plugin index
```

Từ một bản checkout, `nav` là `./venv/bin/python -m navigator`. Dự án mà lệnh này tạo ra:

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

Navigator đọc tệp này mà không import plugin, nên một plugin bị tắt hoặc không tương thích không bao giờ chạy.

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

## Lớp plugin

`entry` chỉ đến một lớp con của [`Plugin`](../../reference/navigator/plugin.md#plugin). Cả ba phương thức đều không bắt buộc:

- `register()` chạy lúc khởi động, trước mọi màn hình: đăng ký theo dõi hook, đăng ký lệnh và loại cửa sổ.
- `start(app)` chạy khi màn hình nền đã được vẽ: thêm mục menu và phím.
- `stop(app)` chạy khi thoát.

Mọi thứ làm qua `self.host` (một [`Host`](../../reference/navigator/lib/plugins/README.md#host)) đều được hoàn tác khi plugin dừng hoặc gặp lỗi, nên `stop` hiếm khi có việc để làm.

Một plugin có một cài đặt, một lệnh trên một mục menu và một phím, và một hook từ chối một lần xóa:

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

Ghi chú:

- `register_command` dành cho lệnh không widget nào xử lý; trình xử lý là `async def handler(app, command)`. Truyền `refusal=lambda app, command: "..."` để làm mờ nó kèm một lý do.
- `register_keys` chỉ điền vào các phím còn trống, và phím tắt riêng của người dùng được ưu tiên. Gán trên `type(app)` cho một phím dùng được ở mọi nơi, hoặc trên một lớp widget (`Manager`, `FileEditor`) cho một phím chỉ dùng được ở đó.
- Mọi tên mà plugin sở hữu đều bắt đầu bằng `plugin_<id>`: mục cài đặt, bảng, bảng định kiểu (stylesheet), loại cửa sổ.
- Dùng `navkit.i18n.tr` cho mọi caption và kèm theo danh mục (catalogue) trong `locales/`.
- Các hook, payload của chúng và hook nào có thể bị phủ quyết (veto) được liệt kê trong [PLUGINS.md](../../../PLUGINS.md#hooks-watch-or-refuse-what-happens).

Các quy tắc mà mọi trình xử lý tuân theo là của chính Navigator: trình xử lý `async def`, không truy cập đĩa hay mạng trên vòng lặp (`asyncio.to_thread`), một hộp thoại được khởi động bằng `spawn` chứ không được await.

## Markup

Một plugin có thể chứa các thành phần `.nml` (`hello_dialog/` của bộ khung). Navigator không bao giờ biên dịch markup khi nạp plugin, nên các nửa được sinh ra đi kèm với nó:

```sh
cd navigator-plugin-hello
python -m navml build navigator_plugin_hello          # after editing any .nml
python -m navml build --check navigator_plugin_hello  # what nav plugin check runs
```

## Nạp plugin

```sh
nav --plugin-dev navigator-plugin-hello   # this session only; repeatable
nav --no-plugins                          # none at all
```

Những nơi khác Navigator tìm: `plugins/` cạnh `navigator.ini` (mỗi gói plugin một thư mục), các plugin mà `nav plugin install` đặt trong `~/.local/share/navigator/plugins/`, và các gói đã cài có entry point `navigator.plugins`. Một plugin không import được hoặc ném ngoại lệ sẽ bị bỏ qua, với lỗi ghi trong `errors.log` và một thông báo toast; nó không bao giờ làm dừng Navigator.

## `nav plugin check`

Hãy chạy nó trước mỗi lần phát hành; CI cũng nên chạy.

```sh
nav plugin check navigator-plugin-hello            # manifest, entry point, generated markup, catalogues, a real load
nav plugin check --no-load navigator-plugin-hello  # without importing it
```

Mỗi vấn đề là một dòng, *error* cho điều khiến plugin không được nạp hoặc không được liệt kê, *warning* cho phần còn lại; mã thoát là 1 khi có lỗi.

## Kiểm thử plugin

[`navigator.testing`](../../reference/navigator/testing.md) không cần pytest. [`Sandbox`](../../reference/navigator/testing.md#sandbox) đặt mọi thư mục XDG, cài đặt, cơ sở dữ liệu và các hook vào một trạng thái dùng xong bỏ, và [`plugin_app()`](../../reference/navigator/testing.md#plugin_app) dựng một Navigator trên terminal giả với plugin được nạp bởi trình nạp thật. `run_app` khởi động plugin và dừng nó ở cuối.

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

Cũng vậy, chạy với plugin ví dụ: F8 trên một tệp được bảo vệ bị từ chối, và tệp vẫn còn.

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

[Kiểm thử](16-testing.md) trình bày `run_app`, `Until` và các cách chờ khác.

## Phát hành

Dựng wheel (`python -m build`), phát hành nó trên PyPI hoặc trong một GitHub release, và mở một pull request thêm `plugin-index/entries/<id>.toml`; sau đó `nav plugin install <id>` sẽ tìm thấy nó. Các bước có trong [PLUGINS.md](../../../PLUGINS.md#publishing-a-plugin).
