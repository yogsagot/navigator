<!-- source: e62469c39342 -->
# 플러그인 작성하기

플러그인은 `plugin.toml`이 있는 Python 패키지이며, Navigator가 시작할 때 로드됩니다. 이 페이지는 플러그인 하나를 아무것도 없는 상태에서 테스트된 명령까지 만들어 봅니다. 플러그인이 등록할 수 있는 모든 것의 전체 레퍼런스는 [PLUGINS.md](../../../PLUGINS.md)이고, [`examples/plugins/protect`](../../../examples/plugins/protect/navigator_plugin_protect/__init__.py)와 [`plugins/git`](../../../plugins/git/README.md)은 실제로 동작하는 플러그인입니다.

## 뼈대에서 시작하기

```sh
nav plugin new hello --name "Hello"     # writes ./navigator-plugin-hello, builds its markup
nav --plugin-dev navigator-plugin-hello # Navigator with it loaded from there
nav plugin check navigator-plugin-hello # what would keep it out of Navigator or the plugin index
```

체크아웃한 저장소에서는 `nav`가 `./venv/bin/python -m navigator`입니다. 만들어지는 프로젝트는 다음과 같습니다.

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

Navigator는 플러그인을 임포트하지 않고 이 파일을 읽으므로, 비활성화되었거나 호환되지 않는 플러그인은 절대 실행되지 않습니다.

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

## 플러그인 클래스

`entry`는 [`Plugin`](../../reference/navigator/plugin.md#plugin)의 하위 클래스를 가리킵니다. 세 메서드는 모두 선택 사항입니다.

- `register()`는 시작할 때, 어떤 화면보다도 먼저 실행됩니다. 훅을 구독하고, 명령과 창 종류를 등록합니다.
- `start(app)`는 데스크톱이 그려진 뒤 실행됩니다. 메뉴 항목과 키를 추가합니다.
- `stop(app)`는 종료할 때 실행됩니다.

`self.host`([`Host`](../../reference/navigator/lib/plugins/README.md#host))를 통해 한 일은 플러그인이 멈추거나 실패하면 모두 되돌려지므로, `stop`에서 할 일은 거의 없습니다.

설정 하나, 메뉴 항목과 키에 연결된 명령 하나, 삭제를 거부하는 훅 하나를 가진 플러그인입니다.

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

참고:

- `register_command`는 어떤 위젯도 처리하지 않는 명령을 위한 것이며, 핸들러는 `async def handler(app, command)`입니다. 이유와 함께 회색으로 표시하려면 `refusal=lambda app, command: "..."`를 넘기십시오.
- `register_keys`는 비어 있는 키만 채우며, 사용자 자신의 바인딩이 우선합니다. 어디서나 동작하는 키는 `type(app)`에, 특정 위치에서 동작하는 키는 위젯 클래스(`Manager`, `FileEditor`)에 바인딩하십시오.
- 플러그인이 소유하는 모든 이름은 `plugin_<id>`로 시작합니다. 설정 섹션, 테이블, 스타일시트, 창 종류가 그렇습니다.
- 모든 캡션에 `navkit.i18n.tr`을 쓰고, 카탈로그를 `locales/`에 넣어 배포하십시오.
- 훅과 그 페이로드, 그리고 어느 훅을 거부할 수 있는지는 [PLUGINS.md](../../../PLUGINS.md#hooks-watch-or-refuse-what-happens)에 나와 있습니다.

모든 핸들러가 지키는 규칙은 Navigator 자신의 규칙과 같습니다. 핸들러는 `async def`이고, 루프에서 디스크나 네트워크에 접근하지 않으며(`asyncio.to_thread`), 대화 상자는 await하지 않고 `spawn`으로 시작합니다.

## 마크업

플러그인은 `.nml` 컴포넌트(뼈대의 `hello_dialog/`)를 가질 수 있습니다. Navigator는 플러그인을 로드할 때 마크업을 컴파일하지 않으므로, 생성된 절반을 함께 배포합니다.

```sh
cd navigator-plugin-hello
python -m navml build navigator_plugin_hello          # after editing any .nml
python -m navml build --check navigator_plugin_hello  # what nav plugin check runs
```

## 로드하기

```sh
nav --plugin-dev navigator-plugin-hello   # this session only; repeatable
nav --no-plugins                          # none at all
```

Navigator가 살펴보는 다른 곳: `navigator.ini` 옆의 `plugins/`(플러그인 패키지마다 디렉터리 하나), `nav plugin install`이 `~/.local/share/navigator/plugins/`에 넣은 플러그인, 그리고 `navigator.plugins` 엔트리 포인트가 있는 설치된 패키지입니다. 임포트에 실패하거나 예외를 발생시키는 플러그인은 제외되며, 오류는 `errors.log`와 토스트로 알려집니다. 그것 때문에 Navigator가 멈추는 일은 절대 없습니다.

## `nav plugin check`

릴리스할 때마다 실행하십시오. CI에서도 실행하는 것이 좋습니다.

```sh
nav plugin check navigator-plugin-hello            # manifest, entry point, generated markup, catalogues, a real load
nav plugin check --no-load navigator-plugin-hello  # without importing it
```

문제는 하나에 한 줄씩 나옵니다. 플러그인이 로드되거나 목록에 오르지 못하게 하는 것은 *error*, 나머지는 *warning*이며, error가 있으면 종료 상태는 1입니다.

## 테스트하기

[`navigator.testing`](../../reference/navigator/testing.md)에는 pytest가 필요 없습니다. [`Sandbox`](../../reference/navigator/testing.md#sandbox)는 모든 XDG 디렉터리, 설정, 데이터베이스, 훅을 버려도 되는 상태로 두고, [`plugin_app()`](../../reference/navigator/testing.md#plugin_app)은 실제 로더로 플러그인을 로드한 Navigator를 가짜 터미널 위에 만듭니다. `run_app`은 플러그인을 시작하고 끝에서 멈춥니다.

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

같은 것을 예제 플러그인에 대해 실행합니다. 보호된 파일에서 F8을 누르면 거부되고 파일은 남습니다.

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

`run_app`, `Until`과 그 밖의 대기 방법은 [테스트](16-testing.md)에서 다룹니다.

## 배포하기

휠을 빌드하고(`python -m build`) PyPI나 GitHub 릴리스에 올린 다음, `plugin-index/entries/<id>.toml`을 추가하는 풀 리퀘스트를 여십시오. 그러면 `nav plugin install <id>`가 그것을 찾습니다. 자세한 단계는 [PLUGINS.md](../../../PLUGINS.md#publishing-a-plugin)에 있습니다.
