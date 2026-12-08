<!-- source: c908dedc028d -->
# Navigator の内部

ファイルマネージャーは、ルートウィジェットが navml のコンポーネントである navkit アプリケーションです。このページでは、どこに何があるかを示し、最もよく行われる変更 (コマンド、設定、ファイル操作) を順にたどります。

## どこに何があるか

| パス | 内容 |
|---|---|
| `navigator/__main__.py` | `main()`、コマンドラインの処理、アプリケーションである [`Navigator`](../../reference/navigator/__main__.md#navigator) |
| `navigator/widgets/shell/shell/` | ルートウィジェットの [`Shell`](../../reference/navigator/widgets/shell/shell/shell.md#shell): コンソール、デスクトップ、メニューバー、コマンドライン、キーバー |
| `navigator/widgets/manager/manager/` | 2 パネルのウィンドウ [`Manager`](../../reference/navigator/widgets/manager/manager/manager.md#manager)。機能ごとにミックスインに分割されています |
| `navigator/widgets/manager/panel/` | 一つのファイル一覧である [`Panel`](../../reference/navigator/widgets/manager/panel/panel.md#panel) |
| `navigator/commands.py`, `navigator/widgets/*/commands.py` | コマンド。それを処理するウィジェットとまとめて置かれています |
| `navigator/settings.py` | `navigator.ini` のすべてのセクションである [`SETTINGS`](../../reference/navigator/settings.md) |
| `navigator/lib/` | モデル: ドライブ、ファイル操作、ビューア、エディタ、構成 |
| `navigator/models/` | データベースのテーブル。それぞれが一つのモデルドキュメントです |

**ウィジェットを `navigator.__main__` からインポートしてはいけません。** このモジュールはすでに `__main__` として読み込まれており、名前でインポートするとすべてのクラスの二つ目のコピーが作られます。各ウィジェットはそれ自身のモジュールからインポートします。

```python
from navigator.widgets.manager.manager import Manager
from navigator.widgets.manager.panel.panel import Panel
from navigator.widgets.shell.shell import Shell
```

## 起動

`main()` はディスクに触れる処理をすべて次の順序で行い、そのあとアプリケーションを組み立てて実行します。

```python
load_settings(args.config)              # navigator.ini, written with defaults when missing
errorlog.open_log(...)                  # errors.log beside the database
seed_associations()                     # extensions.ini, viewers.ini, menu.ini...
load_keybindings()                      # keybindings.ini over the code's key tables
open_database(args.database)            # navigator.db
language.install(...)                   # the catalogues
plugins = load_plugins(...)             # found and registered, not started yet
app = Navigator(left, right, scheme, terminal=terminal)
app.plugins = plugins
app.run()
```

`Navigator.__init__` はディスクに触れないので、テストで直接組み立てられます。これは `Shell` を作り、`Shell` がメニューバー、デスクトップ、最初の `Manager` を作ります。続いて [`Navigator.on_start()`](../../reference/navigator/__main__.md#navigatoron_start) が保存されたデスクトップを復元し、タイマーを開始し、最後にプラグインを (完了を待たずに) 開始します。

アプリケーションから、主なオブジェクトには属性一つでたどり着けます。

```python
app.shell                  # the Shell (also app.root)
app.shell.desktop          # the windows
app.shell.menu.file        # a menu of the bar, by its id
app.manager                # the first file manager
app.manager.active_panel   # and .passive_panel, .left, .right
```

## パネル

パネルは一つのディレクトリを表示します。その場所は [`Panel.location`](../../reference/navigator/widgets/manager/panel/panel.md#panellocation) で、どのドライブでも使える `Location` です。`Panel.path` は同じ場所をローカルの `Path` として返し、それ以外のドライブでは例外を送出します。

```python
panel = app.manager.active_panel
panel.location             # Location: where the listing is
panel.items                # list of DirEntry, ".." first
panel.selected             # the DirEntry under the cursor
panel.marked               # frozenset of tagged names
panel.marked_entries       # the tagged DirEntry objects
app.manager.selection(panel)   # tagged entries, else the one at the cursor

panel.path = some_directory    # go there (a navigation, not a binding)
panel.reload()                 # read the directory again, keeping the cursor
```

一覧はスレッドで読み込まれます。パネルを移動させてから `items` を読むコードは、読み込みを待たなければなりません (テストでは [`LISTED`](16-testing.md#スレッド上の処理を待つ))。

## コマンド

コマンドは小さなクラス、つまり `Event` のサブクラスで、DN に `cm*` コマンドがあればその名前にちなんで名付けます。コードは持ちません。ハンドラはそれに答えるウィジェット上の `on_*` メソッドで、コマンド名をスネークケースにした名前です。

```python
from dataclasses import dataclass

from navkit.commands import Command


class MakeDirectory(Command):           # handled by on_make_directory
    title = "MkDir"                     # its caption on the key bar


@dataclass(frozen=True, slots=True)
class Delete(Command):                  # fields make variants: Delete(by_key=True)
    title = "Del"
    by_key: bool = False
```

キー、メニュー項目、キーバー、コマンドパレットはいずれも、フォーカスのあるウィジェットからコマンドを発行します。ハンドラを持つ最も近いウィジェットがそれを実行します。誰も処理しないコマンドはグレー表示になります。仕組みについては [イベント、コマンド、キー](05-events-commands-keys.md) を参照してください。

## コマンドの追加: 最初から最後まで

この例では、ファイルマネージャーに Alt+Z で *パネル > 選択範囲のサイズ* を追加します。

**1. コマンド**を `navigator/widgets/manager/commands.py` (とその `__all__`) に書きます。

```python
class ShowSelectionSize(Command):
    """Panel > Selection size: how many bytes the selection holds."""

    title = "Size"
```

**2. ハンドラ。** ミックスインのメソッドが処理を開始してすぐに戻ります。ハンドラがダイアログを await することはありません。

```python
from navkit.i18n import tr, tr_n
from navml.widgets.dialog.dialog import Dialog


class Totals(_Base):                    # a Manager mixin, beside manager.py
    async def on_show_selection_size(self, event: ShowSelectionSize) -> bool:
        self.spawn(self.show_selection_size(self.active_panel))
        return True

    async def show_selection_size(self, panel) -> None:
        entries = self.selection(panel)
        size = sum(entry.size for entry in entries if not entry.is_dir)
        text = tr_n("{n} file, {size} bytes", "{n} files, {size} bytes", len(entries), size=size)
        await Dialog(title=tr("Selection"), prompt=text, buttons="ok").execute(self.application)
```

一行で済むものは、`manager.nml` のほとんどのコマンドと同じように、マークアップの `commands:` セクションに書くこともできます: `ShowSelectionSize: root.spawn(root.show_selection_size(root.active_panel))`。

**3. 実行できる条件。** `refusal()` は実行できない理由か `""` を返します。メニュー項目はその理由をツールチップとして表示します。

```python
def refusal(self, command: Any) -> str:
    panel = self.active_panel
    if isinstance(command, ShowSelectionSize) and not self.selection(panel):
        return tr("No file is tagged or at the cursor")
    ...
```

**4. キーとメニュー項目**を `manager.nml` に書きます: `keys:` に一行、パネルメニューに項目を一つ。

```nml
from navigator.widgets.manager.commands import ShowSelectionSize
from navml.widgets.menu.menu_item import MenuItem
from navml.widgets.menu.sub_menu import SubMenu
from navml.widgets.window import Window

Manager(Window):
    keys:
        alt+z: ShowSelectionSize

    SubMenu: text='~P~anel', after='Utilities'
        id: panel_menu
        MenuItem: text='Selection si~z~e', command=ShowSelectionSize
            tooltip: "How many bytes the tagged files hold"
```

項目にはテーブルが割り当てたキーが表示されます。`key='Alt-Z'` は、どのテーブルも割り当てていないコマンドのためだけのものです。アプリケーション全体に対するコマンドは、代わりに `Navigator.keys` と `main_menu.nml` に書きます。

**5. 再生成と確認:**

```sh
./venv/bin/python -m navml build navkit navml navigator   # the generated halves of manager.nml
./venv/bin/python tools/keymap_default.py                  # keybindings_default.ini gains show_selection_size
./venv/bin/python tools/i18n.py extract lv                 # new captions into a catalogue (each language)
./venv/bin/python -m pytest tests/test_keybindings.py tests/test_nml_build.py
```

`keybindings.ini` でのコマンドの行はクラス名をスネークケースにしたものなので、クラス名を変えるとユーザーのキー割り当ての名前も変わります。

## 設定

すべての設定は、共有される `SETTINGS` 上の [`Section`](../../reference/navigator/settings.md#section) のフィールドです。値はリアクティブで、エフェクトやバインディングの中でそれを読むコードは変更に追従します。

```python
from navigator.settings import SETTINGS

if SETTINGS.file_manager.beep_after_copy:
    app.bell()
```

マークアップではそれにバインドします: `visible: SETTINGS.editor.show_options`。

**設定を追加する**には、セクションに [`Setting`](../../reference/navigator/settings.md#setting) を一つ加え、それを読むコードを書きます。デフォルト値の型が、ファイルのテキストの解析方法を決めます。`doc` はファイル中のコメントであり、設定ページのツールチップでもあります。

```python
class FMSetupData(Section):
    name = "file_manager"
    ...
    confirm_symlinks: bool = Setting(False, doc="F5 asks before copying a symbolic link")
    sort_folders: str = Setting("first", choices=("first", "mixed"), doc="Where directories are listed")
```

チェックボックスにするには、ページのグループのタプル (`BEHAVIOR`, `DISPLAY`) の末尾にその名前を、設定ページの `.nml` にあるその `CheckBoxes` の `items` の末尾にキャプションを加えます。新しいセクションは `SECTIONS` にも追加し、`Settings` に型注釈を付けます。

設定ダイアログの OK と同じように、変更して保存する例です。

<!-- test -->
```python
from pathlib import Path

from navkit.reactive import effect
from navigator.settings import SETTINGS
from navigator.testing import settle


class Watcher:
    """The effect's owner: it lives as long as this object does."""


fm = SETTINGS.file_manager
seen = []
owner = Watcher()
follow = effect(owner, lambda _: seen.append(fm.beep_after_copy))

fm.beep_after_copy = True
settle()                                   # effects run between batches
assert seen == [False, True]

saved = SETTINGS.save(Path("navigator.ini").resolve(), section="file_manager")
assert "beep_after_copy = yes" in saved.read_text()

follow.dispose()
SETTINGS.reset()
```

`save(section=...)` はファイルを読み直してそのセクションだけを置き換えるので、ほかの場所の手作業の編集は残ります。頻繁に保存するウィンドウからは `navigator.settings.save_or_say(section, app)` を使います。これは失敗を一度だけ報告します。

## ドライブと `Location`

ファイルはディスク上、サーバー上、アーカイブ内、メモリ内のいずれにもありえます。[`Location`](../../reference/navigator/lib/drives/location.md#location) が場所を示し、`drive_of()` がそれに対して見つける[ドライブ](../../reference/navigator/lib/drives/base.md#drive)がそこを読み書きします。どのドライブでも動くべきコードは `Location` を受け取り、それに対して `open()` や `os.*` を呼びません。

<!-- test -->
```python
from pathlib import Path

from navigator.lib.drives import Location, RemoteLocation, drive_of, mount, unmount
from navigator.lib.drives.memory import MemoryDrive

drive = mount(MemoryDrive("demo"))         # the in-memory drive the tests use
try:
    readme = drive.make("/docs/readme.txt", "hello")
    assert str(readme) == "mem://demo/docs/readme.txt"
    assert Location.parse(str(readme)) == readme
    assert not readme.is_local

    folder = readme.parent
    assert drive_of(folder).names(folder) == ["readme.txt"]
    with drive_of(readme).open_read(readme) as file:
        assert file.read() == b"hello"

    try:
        readme.local                      # a local Path only on the disk
    except RemoteLocation:
        pass

    here = Location.of(Path("/tmp"))
    assert here.is_local and here.local == Path("/tmp")
finally:
    unmount(drive.site)
```

ドライブは自分にできることを宣言します。コマンドを提供する前に問い合わせてください。

```python
from navigator.lib.drives import DriveGone


def why_not_writable(panel) -> str:
    try:
        if not panel.drive.can("write"):
            return tr("The drive is read-only")
    except DriveGone:
        return tr("The connection is closed")
    return ""
```

## ファイル操作を行う

ファイルを変更するものには、二つの規則が当てはまります。

- **ループの外で。** 処理は [`run_with_progress()`](../../reference/navigator/lib/system/progress.md#run_with_progress) を通してスレッドで実行され、時間がかかる場合にだけ進行状況ボックスが表示されます。スレッドとループは [`Job`](../../reference/navigator/lib/system/job.md#job) を共有します: 単純なフィールドと停止フラグだけで、ウィジェットやリアクティブな状態は決して共有しません。
- **`file.*` フックを通して。** `before` で問い合わせ (プラグインが拒否できます)、`after` で通知します。そうしないとガードプラグインが迂回されてしまいます。フックは `navigator/lib/plugins/hooks.py` で宣言されています。

ハンドラから spawn される Manager のメソッドで、選択したファイルを切り詰める例です。

```python
import os

from navkit.hooks import HOOKS
from navkit.i18n import tr
from navigator.lib.plugins.hooks import ask_writes, told_writes
from navigator.lib.system.job import Job
from navigator.lib.system.progress import run_with_progress
from navigator.widgets.editor.loading import progress_box


async def truncate_files(self, panel) -> None:
    paths = [panel.entry_location(entry).local for entry in self.selection(panel)]
    refused = await ask_writes([(path, True) for path in paths], "truncate")
    if refused:
        self.application.root.toast(refused, title=tr("Truncate"))
        return

    job = Job()
    job.position, job.total, job.cancellable = 0, len(paths), True

    def work() -> list:                    # on a thread: no widgets here
        done = []
        for path in paths:
            if job.stopped:
                break
            os.truncate(path, 0)
            done.append(path)
            job.position += 1
        return done

    done = await run_with_progress(self.application, work, job, lambda: progress_box(job, tr("Truncating")))
    told_writes(done, "truncate")
    panel.reload()
```

独自のフックを持つ操作 (コピー、削除、ディレクトリ作成、名前の変更...) は、F7 と同じように `HOOKS.before(name, **payload)` と `HOOKS.fire(name, **payload)` を直接使います。

<!-- test -->
```python
import asyncio
from pathlib import Path

from navkit.hooks import HOOKS
from navigator.lib.drives import Location
from navigator.widgets.file_ops.make_directory import make_directory_in

base = Path(".").resolve()
told = []


def no_tmp(call):
    if call["name"].startswith("tmp"):
        call.veto("No tmp directories here")


guard = HOOKS.on("file.mkdir", no_tmp, phase="before")
watch = HOOKS.on("file.mkdir", lambda call: told.append(call["made"]))
try:
    assert asyncio.run(make_directory_in(None, base, "tmp1")) is None    # refused
    made = asyncio.run(make_directory_in(None, base, "docs/2026"))
finally:
    guard.cancel()
    watch.cancel()

assert not (base / "tmp1").exists()
assert made.made == [Location.of(base / "docs"), Location.of(base / "docs" / "2026")]
assert told == [made.made]
```

スレッドから問い合わせる必要のあるワーカーは `navigator.lib.plugins.hooks.asker(job, origin)` を使います。これはジョブを通して質問をループに渡します。より完全な例は、長時間実行されるコピーと削除のジョブ `navigator/lib/file_ops/filecopy.py` と `fileerase.py` です。

## モデルとデータベース

Navigator のテーブルは `navigator/models/` 以下のモデルドキュメントで、一つずつディレクトリを持ち、ほかのコンポーネントと同じようにビルドされます。

```nml
from navkit.database import Model

#: Something Navigator has done once in this database and must not do again.
Marker(Model):
    table: "markers"
    #: What was done, in words.
    field name: str
    unique by_name: name
```

モデルはクラスを通して使います。データベースは `main()` で開かれ、各テストには空の `:memory:` データベースが与えられます。

```python
from navigator.models.marker import Marker

if not Marker.where(name="bookmarks seeded").exists():
    seed()
    Marker.create(name="bookmarks seeded")
```

クエリは速いとはいえディスクアクセスです。ハンドラからは数を少なく抑え、大量の処理はスレッドで行います。モデル、クエリ、マイグレーションについては [データベース](12-database.md) で説明しています。
