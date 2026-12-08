<!-- source: e62469c39342 -->
# プラグインを書く

プラグインは `plugin.toml` を持つ Python パッケージで、Navigator の起動時に読み込まれます。このページでは、何もないところからテスト済みのコマンドまで、一つのプラグインを作っていきます。プラグインが登録できるものの完全なリファレンスは [PLUGINS.md](../../../PLUGINS.md) で、[`examples/plugins/protect`](../../../examples/plugins/protect/navigator_plugin_protect/__init__.py) と [`plugins/git`](../../../plugins/git/README.md) が実際に動くプラグインです。

## スケルトンから始める

```sh
nav plugin new hello --name "Hello"     # writes ./navigator-plugin-hello, builds its markup
nav --plugin-dev navigator-plugin-hello # Navigator with it loaded from there
nav plugin check navigator-plugin-hello # what would keep it out of Navigator or the plugin index
```

チェックアウトからは、`nav` は `./venv/bin/python -m navigator` です。書き出されるプロジェクトは次のとおりです。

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

Navigator はプラグインをインポートせずにこれを読むので、無効にされたプラグインや互換性のないプラグインが実行されることはありません。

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

## プラグインクラス

`entry` は [`Plugin`](../../reference/navigator/plugin.md#plugin) のサブクラスを指します。三つのメソッドはいずれも省略できます。

- `register()` は起動時、どの画面よりも前に実行されます: フックの購読、コマンドやウィンドウの種類の登録を行います。
- `start(app)` はデスクトップが描画された後に一度実行されます: メニュー項目とキーを追加します。
- `stop(app)` は終了時に実行されます。

`self.host` ([`Host`](../../reference/navigator/lib/plugins/README.md#host)) を通して行ったことはすべて、プラグインが停止または失敗したときに元に戻されるので、`stop` で行う処理はほとんどありません。

設定を一つ、メニュー項目とキーに結び付いたコマンドを一つ、削除を拒否するフックを一つ持つプラグインです。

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

注意点:

- `register_command` は、どのウィジェットも処理しないコマンドのためのものです。ハンドラは `async def handler(app, command)` です。`refusal=lambda app, command: "..."` を渡すと、理由を付けてグレー表示にできます。
- `register_keys` は空いているキーだけを埋め、ユーザー自身のキー割り当てが優先されます。どこでも効くキーは `type(app)` に、特定の場所で効くキーはウィジェットクラス (`Manager`, `FileEditor`) にバインドします。
- プラグインが所有する名前はすべて `plugin_<id>` で始まります: 設定のセクション、テーブル、スタイルシート、ウィンドウの種類。
- すべてのキャプションに `navkit.i18n.tr` を使い、カタログを `locales/` に入れて配布します。
- フック、そのペイロード、拒否できるフックは [PLUGINS.md](../../../PLUGINS.md#hooks-watch-or-refuse-what-happens) に一覧があります。

すべてのハンドラが守る規則は Navigator 自身のものと同じです: ハンドラは `async def`、ループ上でディスクやネットワークにアクセスしない (`asyncio.to_thread`)、ダイアログは await せず `spawn` で開始する。

## マークアップ

プラグインは `.nml` コンポーネント (スケルトンの `hello_dialog/`) を持てます。Navigator はプラグインを読み込むときにマークアップをコンパイルしないので、生成された半分も一緒に配布します。

```sh
cd navigator-plugin-hello
python -m navml build navigator_plugin_hello          # after editing any .nml
python -m navml build --check navigator_plugin_hello  # what nav plugin check runs
```

## 読み込み

```sh
nav --plugin-dev navigator-plugin-hello   # this session only; repeatable
nav --no-plugins                          # none at all
```

Navigator が探すほかの場所: `navigator.ini` と同じ場所にある `plugins/` (プラグインパッケージごとに一つのディレクトリ)、`nav plugin install` が `~/.local/share/navigator/plugins/` に置いたプラグイン、`navigator.plugins` エントリポイントを持つインストール済みパッケージ。インポートに失敗したり例外を送出したりしたプラグインは除外され、エラーは `errors.log` に記録されてトーストが表示されます。それによって Navigator が止まることはありません。

## `nav plugin check`

リリースのたびに実行してください。CI でも実行するべきです。

```sh
nav plugin check navigator-plugin-hello            # manifest, entry point, generated markup, catalogues, a real load
nav plugin check --no-load navigator-plugin-hello  # without importing it
```

問題は一つにつき一行で、プラグインの読み込みや一覧への掲載を妨げるものは *error*、それ以外は *warning* です。error があると終了ステータスは 1 になります。

## テスト

[`navigator.testing`](../../reference/navigator/testing.md) は pytest を必要としません。[`Sandbox`](../../reference/navigator/testing.md#sandbox) はすべての XDG ディレクトリ、設定、データベース、フックを使い捨ての状態に置き、[`plugin_app()`](../../reference/navigator/testing.md#plugin_app) は、本物のローダーでプラグインを読み込んだ Navigator を偽のターミナル上に組み立てます。`run_app` はプラグインを開始し、最後に停止します。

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

同じことをサンプルプラグインに対して実行します。保護されたファイル上の F8 は拒否され、ファイルは残ります。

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

`run_app`、`Until` そのほかの待機については [テスト](16-testing.md) で説明しています。

## 公開

wheel をビルドし (`python -m build`)、PyPI か GitHub のリリースで公開して、`plugin-index/entries/<id>.toml` を追加するプルリクエストを出します。そうすれば `nav plugin install <id>` で見つかるようになります。手順は [PLUGINS.md](../../../PLUGINS.md#publishing-a-plugin) にあります。
