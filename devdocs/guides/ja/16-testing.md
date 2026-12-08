<!-- source: f02053352a6d -->
# テスト

Navigator のテストは本物のアプリケーションをヘッドレスで実行します: 偽のターミナルが描画されるはずの内容を記録し、イベントは入力される代わりにループへ投入されます。ここで扱うものはすべて [`navigator.testing`](../../reference/navigator/testing.md) にあり、`tests/conftest.py` がそれを再エクスポートし、プラグインは直接インポートします。

## テストの実行

```sh
./venv/bin/python -m pytest                                   # everything (minutes)
./venv/bin/python -m pytest tests/test_nav.py                 # one file
./venv/bin/python -m pytest tests/test_nav.py::test_cursor_movement_is_clamped
./venv/bin/python -m pytest -k "rescan and cursor"            # by name
```

`pytest | tail` は結果にかかわらず 0 で終了します。最後の集計行を読んでください。

## ヘッドレスの Navigator

`Navigator` を [`FakeTerminal`](../../reference/navigator/testing.md#faketerminal) 付きで組み立て、アクションのリストとともに [`run_app()`](../../reference/navigator/testing.md#run_app) に渡します。`run_app` はループを開始し、アクションを順に適用し、それからアプリケーションを終了して戻ります。

<!-- test -->
```python
from pathlib import Path

from navkit.events import KeyEvent
from navigator.__main__ import Navigator
from navigator.testing import FakeTerminal, Sandbox, Until, run_app

files = Path("listing").resolve()
files.mkdir()
for name in ("a.txt", "b.txt", "c.txt"):
    (files / name).write_text(name)

with Sandbox(Path("home").resolve()):        # settings, database, XDG dirs: all throwaway
    app = Navigator(files, files, terminal=FakeTerminal(80, 25))
    seen = {}
    run_app(app, [
        Until(lambda a: a.manager.left.items),  # the directory is read
        KeyEvent("end"),
        KeyEvent("insert"),                     # tag it
        lambda a: seen.update(cursor=a.manager.left.selected.name, marked=a.manager.left.marked),
    ])

assert seen == {"cursor": "c.txt", "marked": frozenset({"c.txt"})}
assert not app.is_running and app.terminal.frames
```

Navigator 自身のテストスイートの中では、`tests/conftest.py` の autouse フィクスチャが `Sandbox` と同じこと (空の `:memory:` データベース、デフォルトの設定、`tmp_path` 以下の XDG ディレクトリ、フックの購読者なし) をすでに行っているので、そこでのテストはアプリを組み立てるだけです。

```python
from conftest import LISTED, FakeTerminal, run_app
from navkit.events import KeyEvent
from navigator.__main__ import Navigator


def test_ctrl_h_hides_dot_files(tmp_path):
    (tmp_path / ".hidden").write_text("x")
    app = Navigator(tmp_path, tmp_path, terminal=FakeTerminal(80, 24))
    seen = []
    run_app(app, [KeyEvent("h", ctrl=True), LISTED,
                  lambda a: seen.extend(entry.name for entry in a.manager.left.items)])
    assert ".hidden" not in seen
```

## アクション

各アクションは次のいずれかです。

| アクション | `run_app` が行うこと |
|---|---|
| `Event` (`KeyEvent("f5")`, `KeyEvent("a", "a")`, `PasteEvent("text")`, `MouseClickEvent(3, 4, "left")`) | それを投入し、処理されて描画されるまで待つ |
| アプリを受け取る呼び出し可能オブジェクト | それをループ上で呼び出し、同じように待つ |
| [`Until`](../../reference/navigator/testing.md#until)`(predicate, timeout=2.0)` | `predicate(app)` が成り立つまで待つ。タイムアウトするとテストを失敗させる |

キーはキーテーブルと同じ名前で指定します: `KeyEvent("f8")`、`KeyEvent("h", ctrl=True)`、`KeyEvent("x", alt=True)`。入力される文字にはそのテキストが必要です: `KeyEvent("n", "n")`。

一つの呼び出し可能オブジェクトから投入したイベントは一つのバッチに入ります。「1 バッチにつき 1 フレーム」はこうしてテストします。アクション内の例外は、その例外でテストを失敗させます。`run_app` は `app.exit(result)` に渡された値を返します。

## スレッド上の処理を待つ

`run_app` が待つのは投入されたイベントであり、イベントが開始しただけの処理 (ファイルの読み込み、コピー、ハンドラが spawn したダイアログ) は待ちません。結果を `Until` で待ってください。空のステップの数を推測して待ってはいけません。

```python
from navigator.testing import IDLE, LISTED, Until

run_app(app, [
    KeyEvent("f7"),
    Until(lambda a: a.modal is not None),          # a box a handler spawned is up
    PasteEvent("reports"),
    KeyEvent("enter"),
    Until(lambda a: (place / "reports").is_dir()), # the result itself
    IDLE,                                          # every spawned task finished (a save, a copy)
    lambda a: a.manager.left.reload(),
    LISTED,                                        # no panel has a directory read in flight
    lambda a: seen.extend(e.name for e in a.manager.left.items),
])
```

- [`IDLE`](../../reference/navigator/testing.md#idle): `spawn` が開始したタスクがすべて終わった状態。開いたままのダイアログには使えません。ダイアログはひとりでには終わらないからです。
- [`LISTED`](../../reference/navigator/testing.md#listed): すべてのパネルの一覧が届いた状態。パネルを移動したり、並べ替えたり、検索結果で埋めたりした後に使います。
- `app.modal` は最前面のダイアログ、または None です。

## ループを自分で動かす

アプリとより長いやりとりをするには、自分のコルーチンで `run_async()` を実行し、[`started()`](../../reference/navigator/testing.md#started)、[`wait_until()`](../../reference/navigator/testing.md#wait_until)、[`handled()`](../../reference/navigator/testing.md#handled) で待ちます。

<!-- test -->
```python
import asyncio
from pathlib import Path

from navkit.events import KeyEvent, PasteEvent
from navigator.__main__ import Navigator
from navigator.testing import FakeTerminal, Sandbox, started, wait_until

files = Path("made").resolve()
files.mkdir()


async def main() -> None:
    app = Navigator(files, files, terminal=FakeTerminal(80, 25))
    task = asyncio.create_task(app.run_async())
    await started(app, app.manager.left)           # running, painted, the panel listed
    try:
        app.post_event(KeyEvent("f7"))             # Make directory
        await wait_until(lambda: app.modal is not None)
        app.post_event(PasteEvent("reports"))
        app.post_event(KeyEvent("enter"))
        await wait_until(lambda: "reports" in [entry.name for entry in app.manager.left.items])
    finally:
        app.exit()
        await task


with Sandbox(Path("home").resolve()):
    asyncio.run(main())

assert (files / "reports").is_dir()
```

`handled(app)` は投入されたすべてのイベントが処理されて描画されるまで待ちます。キーが目に見える変化を何も起こさないはずのときに待つのはこれです。

## ウィジェットやモデルを直接テストする

ループが動いていないと、リアクティブなエフェクトのキューを処理するものがありません。ウィジェットのモデルを直接変更するテストは、ループがバッチの間に行うのと同じように、操作とアサートの間で [`settle()`](../../reference/navigator/testing.md#settle) を呼びます。

<!-- test -->
```python
from navkit.reactive import effect, reactive
from navigator.testing import settle


class Counter:
    value = reactive(0)


counter = Counter()
seen = []
effect(counter, lambda c: seen.append(c.value))   # runs once now

counter.value = 1
assert seen == [0]                                 # queued, not run yet
settle()
assert seen == [0, 1]
```

ウィジェットのエフェクトは `mounted()` で開始されるので、ウィジェットはまず生きたツリーの中にある必要があります。偽のターミナル上の `Application` のルートにしてください。

<!-- test -->
```python
from pathlib import Path

from navkit.application import Application
from navigator.lib.appearance.scheme import default_scheme
from navigator.testing import FakeTerminal, Sandbox, settle
from navigator.widgets.manager.panel.panel import Panel

files = Path("panel").resolve()
(files / "sub").mkdir(parents=True)
(files / "a.txt").write_text("a")

with Sandbox(Path("home").resolve()):
    panel = Panel(files, width=40, height=12)
    panel.stylesheet = default_scheme()
    Application(panel, terminal=FakeTerminal(40, 12))   # mounted: its effects run
    settle()
    assert [entry.name for entry in panel.items] == ["..", "sub", "a.txt"]

    panel.cursor = 99
    settle()                                            # the panel clamps it in an effect
    assert panel.selected.name == "a.txt"
```

`run_app` を通すテストでは `settle()` は必要ありません。非同期ハンドラを一つ直接呼ぶには、`awaited(coro)` がそれを完了まで実行します。

## フレームか描画パスか

`FakeTerminal.frames` には、何かを書き出したフラッシュごとに一つの項目が入ります。`FakeTerminal.painted` はそれらをすべてつなげたものです。ウィジェット自身の描画回数は描画パスの数です。セルを一つも変えないパスは何も書き出さないので、両者は異なります。意図している方でアサートしてください。

<!-- test -->
```python
from navkit.application import Application
from navkit.events import KeyEvent
from navkit.widget import Widget
from navigator.testing import FakeTerminal, run_app


class Pad(Widget):
    renders = 0

    async def on_key(self, event) -> bool:
        self.invalidate()                 # asks for a repaint that paints the same cells
        return True

    def render(self, surface) -> None:
        self.renders += 1
        surface.fill(0, 0, self.width, self.height, "#", self.style)


def burst(app) -> None:
    for key in "abc":                     # three events, one batch
        app.post_event(KeyEvent(key, key))


terminal = FakeTerminal(20, 5)
pad = Pad()
run_app(Application(pad, terminal=terminal), [KeyEvent("x", "x"), burst])

assert pad.renders == 3                   # the first paint, after "x", after the batch
assert len(terminal.frames) == 1          # only the first changed anything
assert "#" in terminal.painted
```

`FakeTerminal` は、アプリケーションがターミナルに求めたことも記録します: `bells`、`clipboard`、`notifications`、`title`。

## テストでのデータベース

各テストには空の `:memory:` データベースが与えられます (`_fresh_database` フィクスチャ。`Sandbox` も同じことをします)。モデルはアプリケーションの中と同じく、クラスを通して使います。

```python
from navigator.lib.config.bookmarks import seed_bookmarks
from navigator.models.marker import Marker


def test_seeding_happens_once():
    seed_bookmarks()
    seed_bookmarks()
    assert Marker.where(name="bookmarks seeded").count() == 1
```

テストが書き込むものが `~/.local/state/navigator/navigator.db` に届くことはありません。ファイルを開くのは `main()` だけです。

## 競合状態をあぶり出す

二つの環境変数がスレッドのタイミングを意地悪くするので、運に頼っているテストは百回に一度ではなく毎回失敗するようになります。

```sh
NAVIGATOR_SLOW_THREADS=0.05 ./venv/bin/python -m pytest tests/test_editor.py
NAVIGATOR_SLOW_THREADS=0.05 NAVIGATOR_SLOW_SCANS=1 ./venv/bin/python -m pytest tests/test_nav.py
```

- `NAVIGATOR_SLOW_THREADS=SECONDS` は、スレッドプールに送られるすべてのもの (`asyncio.to_thread`, `Background`) と、navkit、navml、Navigator のすべてのスレッドを遅らせます。何かを開く、読む、保存する、一覧するテストを書いた後に実行してください。
- `NAVIGATOR_SLOW_SCANS=1` はパネルのディレクトリスキャンも遅らせます。これを付けたときだけ失敗するテストには `LISTED` が必要です。

## 本物のターミナルで

偽のターミナルでは確かめられないこと (raw モード、実際に送られるエスケープシーケンス、`SIGWINCH`) は、`python -m navigator` を pty 上で実行してテストします。`tests/test_pty_end_to_end.py` がこれを行い、明示的に求められない限りスキップされます。

```sh
NAVIGATOR_PTY_TESTS=1 ./venv/bin/python -m pytest tests/test_pty_end_to_end.py
```

パターン: pty 上で fork し、サイズを設定し、キーのバイト列を書き込み、返ってきたものを読んで `pyte` に渡します。

```python
import fcntl
import os
import pty
import struct
import sys
import termios

pid, fd = pty.fork()
if pid == 0:                                       # the child: the pty is its tty
    os.execvp(sys.executable, [sys.executable, "-m", "navigator", "--database", "/tmp/t.db",
                               "--config", "/tmp/t.ini", "--on-error", "crash"])
fcntl.ioctl(fd, termios.TIOCSWINSZ, struct.pack("HHHH", 30, 100, 0, 0))  # rows, columns
os.write(fd, b"\x1bx")                             # Alt+X
output = os.read(fd, 65536)                        # what it painted
```

子プロセスには専用の `--database` と `--config`、そして `HOME` と `XDG_*` が一時ディレクトリを指す環境を与え、あなたのものには何も触れないようにします。
