<!-- source: c908dedc028d -->
# Navigator 的內部

檔案管理器是一個 navkit 應用程式，其根控制項是一個 navml 元件。本頁說明各部分的位置，並逐步講解最常做的變更：命令、設定、檔案操作。

## 各部分的位置

| 路徑 | 內容 |
|---|---|
| `navigator/__main__.py` | `main()`、命令列，以及應用程式 [`Navigator`](../../reference/navigator/__main__.md#navigator) |
| `navigator/widgets/shell/shell/` | 根控制項 [`Shell`](../../reference/navigator/widgets/shell/shell/shell.md#shell)：主控台、桌面、選單列、命令列、按鍵列 |
| `navigator/widgets/manager/manager/` | 雙面板視窗 [`Manager`](../../reference/navigator/widgets/manager/manager/manager.md#manager)，依功能拆分成多個混入類別 |
| `navigator/widgets/manager/panel/` | 單一檔案清單 [`Panel`](../../reference/navigator/widgets/manager/panel/panel.md#panel) |
| `navigator/commands.py`、`navigator/widgets/*/commands.py` | 各個命令，與處理它們的控制項放在一起 |
| `navigator/settings.py` | [`SETTINGS`](../../reference/navigator/settings.md)，`navigator.ini` 的每個區段 |
| `navigator/lib/` | 模型：磁碟機、檔案操作、檢視器、編輯器、組態 |
| `navigator/models/` | 資料庫的資料表，每個一份模型文件 |

**絕不要從 `navigator.__main__` 匯入控制項。** 該模組已經以 `__main__` 的名稱載入，以原名匯入它會讓每個類別都產生第二份副本。請從各控制項自己的模組匯入：

```python
from navigator.widgets.manager.manager import Manager
from navigator.widgets.manager.panel.panel import Panel
from navigator.widgets.shell.shell import Shell
```

## 啟動

`main()` 依下列順序完成所有會碰到磁碟的工作，然後建立應用程式並執行它：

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

`Navigator.__init__` 不碰磁碟，因此測試可以直接建立一個。它會建立 `Shell`，而 `Shell` 再建立選單列、桌面和第一個 `Manager`。接著 [`Navigator.on_start()`](../../reference/navigator/__main__.md#navigatoron_start) 還原已儲存的桌面、啟動計時器，最後啟動外掛程式，且不等待它們完成。

從應用程式出發，主要物件都只隔一個屬性：

```python
app.shell                  # the Shell (also app.root)
app.shell.desktop          # the windows
app.shell.menu.file        # a menu of the bar, by its id
app.manager                # the first file manager
app.manager.active_panel   # and .passive_panel, .left, .right
```

## 面板

一個面板顯示一個目錄。它所在的位置是 [`Panel.location`](../../reference/navigator/widgets/manager/panel/panel.md#panellocation)，一個 `Location`，適用於任何磁碟機；`Panel.path` 則是同一個位置的本機 `Path`，在其他任何磁碟機上都會引發例外。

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

清單是在執行緒上讀取的。移動面板之後再讀取 `items` 的程式碼必須等待讀取完成（在測試中用 [`LISTED`](16-testing.md#等待執行緒上的工作)）。

## 命令

命令是一個小類別，是 `Event` 的子類別；如果 DN 有對應的 `cm*` 命令，就以它命名。命令本身不帶程式碼；處理常式是回應它的控制項上、以蛇形命名法（snake case）依命令命名的 `on_*` 方法。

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

按鍵、選單項目、按鍵列和命令面板都從具有焦點的控制項發出命令；最近的具有處理常式的控制項會執行它。沒有人處理的命令會顯示為灰色。機制請參閱[事件、命令與按鍵](05-events-commands-keys.md)。

## 從頭到尾新增一個命令

這個範例為檔案管理器新增 *面板 > 選取範圍大小*，按鍵為 Alt+Z。

**1. 命令**，放在 `navigator/widgets/manager/commands.py`（以及它的 `__all__`）中：

```python
class ShowSelectionSize(Command):
    """Panel > Selection size: how many bytes the selection holds."""

    title = "Size"
```

**2. 處理常式。** 混入類別的方法啟動工作後立即返回；處理常式絕不 await 對話方塊。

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

一行就能寫完的，也可以改放在標記的 `commands:` 區段，`manager.nml` 的大多數命令都是如此：`ShowSelectionSize: root.spawn(root.show_selection_size(root.active_panel))`。

**3. 何時可以執行。** `refusal()` 傳回不能執行的原因，或傳回 `""`；選單項目會把原因顯示為它的工具提示。

```python
def refusal(self, command: Any) -> str:
    panel = self.active_panel
    if isinstance(command, ShowSelectionSize) and not self.selection(panel):
        return tr("No file is tagged or at the cursor")
    ...
```

**4. 按鍵與選單項目**，在 `manager.nml` 中：`keys:` 裡的一行，以及面板選單中的一個項目。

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

選單項目會顯示按鍵表所繫結的按鍵；`key='Alt-Z'` 只用於沒有任何按鍵表繫結的命令。整個應用程式的命令則改放在 `Navigator.keys` 和 `main_menu.nml` 中。

**5. 重新產生並檢查：**

```sh
./venv/bin/python -m navml build navkit navml navigator   # the generated halves of manager.nml
./venv/bin/python tools/keymap_default.py                  # keybindings_default.ini gains show_selection_size
./venv/bin/python tools/i18n.py extract lv                 # new captions into a catalogue (each language)
./venv/bin/python -m pytest tests/test_keybindings.py tests/test_nml_build.py
```

命令在 `keybindings.ini` 中的那一行，是它的類別名稱的蛇形命名形式，所以重新命名類別也會重新命名使用者的繫結。

## 設定

每個設定都是共用的 `SETTINGS` 上某個 [`Section`](../../reference/navigator/settings.md#section) 的欄位。值是反應式的：在副作用或繫結中讀取它的程式碼，會跟著變更。

```python
from navigator.settings import SETTINGS

if SETTINGS.file_manager.beep_after_copy:
    app.bell()
```

在標記中，繫結到它：`visible: SETTINGS.editor.show_options`。

**新增一個設定**，就是在區段上加一個 [`Setting`](../../reference/navigator/settings.md#setting)，再加上讀取它的程式碼。預設值的型別決定檔案中的文字如何解析；`doc` 是檔案中的註解，也是設定頁上的工具提示。

```python
class FMSetupData(Section):
    name = "file_manager"
    ...
    confirm_symlinks: bool = Setting(False, doc="F5 asks before copying a symbolic link")
    sort_folders: str = Setting("first", choices=("first", "mixed"), doc="Where directories are listed")
```

接著，核取方塊需要把它的名稱加在該頁群組 tuple（`BEHAVIOR`、`DISPLAY`）的最後，並在設定頁 `.nml` 中那個 `CheckBoxes` 的 `items` 最後加上標題。新的區段還要加進 `SECTIONS`，並在 `Settings` 上加上型別註記。

變更並儲存，就像設定對話方塊的「確定」所做的一樣：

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

`save(section=...)` 會重新讀取檔案，只取代該區段，因此其他地方的手動編輯得以保留。在經常儲存的視窗中，請使用 `navigator.settings.save_or_say(section, app)`，它只會回報一次失敗。

## 磁碟機與 `Location`

檔案可能在磁碟上、伺服器上、封存檔中或記憶體中。[`Location`](../../reference/navigator/lib/drives/location.md#location) 說明在哪裡；`drive_of()` 為它找到的[磁碟機](../../reference/navigator/lib/drives/base.md#drive)負責在那裡讀寫。要在任何磁碟機上運作的程式碼，接受 `Location`，絕不對它呼叫 `open()` 或 `os.*`。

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

磁碟機會宣告自己能做什麼；提供命令之前先詢問：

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

## 執行檔案操作

任何會變更檔案的操作都必須遵守兩條規則：

- **離開迴圈執行。** 工作透過 [`run_with_progress()`](../../reference/navigator/lib/system/progress.md#run_with_progress) 在執行緒上執行，只有耗時較久時才會顯示進度對話方塊。執行緒與迴圈共用一個 [`Job`](../../reference/navigator/lib/system/job.md#job)：只有一般欄位和一個停止旗標，絕不共用控制項或反應式狀態。
- **經過 `file.*` 掛鉤。** 事前以 `before` 詢問（外掛程式可能拒絕），事後以 `after` 告知，否則守衛型外掛程式會被繞過。掛鉤宣告在 `navigator/lib/plugins/hooks.py` 中。

一個由處理常式產生（spawn）的 Manager 方法，將選取的檔案截斷：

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

有自己掛鉤的操作（複製、刪除、mkdir、重新命名……）則直接使用 `HOOKS.before(name, **payload)` 和 `HOOKS.fire(name, **payload)`，就像 F7 一樣：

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

必須從自己的執行緒提問的工作者，使用 `navigator.lib.plugins.hooks.asker(job, origin)`，它透過 job 把問題交給迴圈。長時間執行的複製和刪除工作是更完整的範例：`navigator/lib/file_ops/filecopy.py` 和 `fileerase.py`。

## 模型與資料庫

Navigator 的資料表是 `navigator/models/` 底下的模型文件，每個一個目錄，建置方式和任何元件相同：

```nml
from navkit.database import Model

#: Something Navigator has done once in this database and must not do again.
Marker(Model):
    table: "markers"
    #: What was done, in words.
    field name: str
    unique by_name: name
```

透過類別使用它們；資料庫在 `main()` 中開啟，每個測試則會得到一個空的 `:memory:` 資料庫。

```python
from navigator.models.marker import Marker

if not Marker.where(name="bookmarks seeded").exists():
    seed()
    Marker.create(name="bookmarks seeded")
```

查詢很快，但仍是磁碟存取：在處理常式中盡量少用，大量的工作請放到執行緒上。[資料庫](12-database.md)一章介紹模型、查詢和遷移。
