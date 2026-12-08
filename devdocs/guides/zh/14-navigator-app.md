<!-- source: c908dedc028d -->
# Navigator 的内部

文件管理器是一个 navkit 应用程序，其根控件是一个 navml 组件。本页说明各部分位于何处，并逐步讲解最常做的改动：一个命令、一项设置、一个文件操作。

## 各部分的位置

| 路径 | 内容 |
|---|---|
| `navigator/__main__.py` | `main()`、命令行，以及应用程序 [`Navigator`](../../reference/navigator/__main__.md#navigator) |
| `navigator/widgets/shell/shell/` | 根控件 [`Shell`](../../reference/navigator/widgets/shell/shell/shell.md#shell)：控制台、桌面、菜单栏、命令行、按键栏 |
| `navigator/widgets/manager/manager/` | 双面板窗口 [`Manager`](../../reference/navigator/widgets/manager/manager/manager.md#manager)，按功能拆分为多个混入类（mixin） |
| `navigator/widgets/manager/panel/` | 一个文件列表 [`Panel`](../../reference/navigator/widgets/manager/panel/panel.md#panel) |
| `navigator/commands.py`、`navigator/widgets/*/commands.py` | 命令，与处理它们的控件放在一起 |
| `navigator/settings.py` | [`SETTINGS`](../../reference/navigator/settings.md)，`navigator.ini` 的每一节 |
| `navigator/lib/` | 模型：驱动器、文件操作、查看器、编辑器、配置 |
| `navigator/models/` | 数据库表，每个表一个模型文档 |

**绝不要从 `navigator.__main__` 导入控件。** 该模块已作为 `__main__` 加载，再按名称导入它会把每个类都构建出第二份副本。请从各控件自己的模块导入：

```python
from navigator.widgets.manager.manager import Manager
from navigator.widgets.manager.panel.panel import Panel
from navigator.widgets.shell.shell import Shell
```

## 启动

`main()` 按以下顺序完成所有涉及磁盘的工作，然后构建应用程序并运行它：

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

`Navigator.__init__` 不接触磁盘，因此测试可以直接构建一个。它创建 `Shell`，`Shell` 再创建菜单栏、桌面和第一个 `Manager`。随后 [`Navigator.on_start()`](../../reference/navigator/__main__.md#navigatoron_start) 恢复保存的桌面、启动定时器，最后启动插件，并且不等待它们。

从应用程序出发，主要对象只隔一个属性：

```python
app.shell                  # the Shell (also app.root)
app.shell.desktop          # the windows
app.shell.menu.file        # a menu of the bar, by its id
app.manager                # the first file manager
app.manager.active_panel   # and .passive_panel, .left, .right
```

## 面板

一个面板显示一个目录。它的位置是 [`Panel.location`](../../reference/navigator/widgets/manager/panel/panel.md#panellocation)，即一个 `Location`，适用于任何驱动器；`Panel.path` 是同一位置的本地 `Path`，在其他驱动器上会抛出异常。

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

目录列表在线程上读取。移动面板之后再读取 `items` 的代码必须等待读取完成（在测试中用 [`LISTED`](16-testing.md#等待线程上的工作)）。

## 命令

命令是一个小类，是 `Event` 的子类，在 DN 有对应 `cm*` 命令时以其命名。它不包含代码；处理函数是以它的蛇形命名（snake case）命名的 `on_*` 方法，位于响应它的控件上。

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

按键、菜单项、按键栏和命令面板都从获得焦点的控件发出命令；最近的拥有处理函数的控件执行它。没有任何控件处理的命令会显示为灰色。机制见 [事件、命令和按键](05-events-commands-keys.md)。

## 从头到尾添加一个命令

本例为文件管理器添加 *面板 > 所选大小*，快捷键为 Alt+Z。

**1. 命令**，放在 `navigator/widgets/manager/commands.py` 中（并加入其 `__all__`）：

```python
class ShowSelectionSize(Command):
    """Panel > Selection size: how many bytes the selection holds."""

    title = "Size"
```

**2. 处理函数。** 一个混入类方法启动工作并立即返回；处理函数从不等待对话框。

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

只有一行的处理也可以写在标记的 `commands:` 节中，`manager.nml` 中的大多数命令就是这样写的：`ShowSelectionSize: root.spawn(root.show_selection_size(root.active_panel))`。

**3. 何时可以运行。** `refusal()` 返回不能运行的原因，或者 `""`；菜单项把原因显示为其工具提示。

```python
def refusal(self, command: Any) -> str:
    panel = self.active_panel
    if isinstance(command, ShowSelectionSize) and not self.selection(panel):
        return tr("No file is tagged or at the cursor")
    ...
```

**4. 按键和菜单项**，在 `manager.nml` 中：`keys:` 中的一行，以及面板菜单中的一个条目。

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

菜单项显示按键表所绑定的按键；`key='Alt-Z'` 只用于没有任何按键表绑定的命令。作用于整个应用程序的命令则放在 `Navigator.keys` 和 `main_menu.nml` 中。

**5. 重新生成并检查：**

```sh
./venv/bin/python -m navml build navkit navml navigator   # the generated halves of manager.nml
./venv/bin/python tools/keymap_default.py                  # keybindings_default.ini gains show_selection_size
./venv/bin/python tools/i18n.py extract lv                 # new captions into a catalogue (each language)
./venv/bin/python -m pytest tests/test_keybindings.py tests/test_nml_build.py
```

命令在 `keybindings.ini` 中的那一行是其类名的蛇形命名，所以重命名类也会重命名用户的按键绑定。

## 设置

每项设置都是共享的 `SETTINGS` 上某个 [`Section`](../../reference/navigator/settings.md#section) 的字段。值是响应式的：在副作用或绑定中读取它的代码会跟随它的变化。

```python
from navigator.settings import SETTINGS

if SETTINGS.file_manager.beep_after_copy:
    app.bell()
```

在标记中，绑定到它即可：`visible: SETTINGS.editor.show_options`。

**添加一项设置**，就是在节上加一个 [`Setting`](../../reference/navigator/settings.md#setting)，再加上读取它的代码。默认值的类型决定如何解析文件中的文本；`doc` 是文件中的注释，也是设置页上的工具提示。

```python
class FMSetupData(Section):
    name = "file_manager"
    ...
    confirm_symlinks: bool = Setting(False, doc="F5 asks before copying a symbolic link")
    sort_folders: str = Setting("first", choices=("first", "mixed"), doc="Where directories are listed")
```

之后，复选框还需要把它的名称加到该页分组元组（`BEHAVIOR`、`DISPLAY`）的末尾，并在设置页 `.nml` 中那个 `CheckBoxes` 的 `items` 末尾加一个标题。新的节还要加入 `SECTIONS`，并在 `Settings` 上加类型注解。

修改并保存，与设置对话框的“确定”所做的一样：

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

`save(section=...)` 会重新读取文件，只替换那一节，因此在别处手动编辑的内容得以保留。在经常保存的窗口中，使用 `navigator.settings.save_or_say(section, app)`，它只报告一次失败。

## 驱动器与 `Location`

文件可能在磁盘上、服务器上、归档中或内存中。[`Location`](../../reference/navigator/lib/drives/location.md#location) 说明位置；`drive_of()` 为它找到的[驱动器](../../reference/navigator/lib/drives/base.md#drive)在那里读写。要在任何驱动器上工作的代码接受一个 `Location`，并且从不对它调用 `open()` 或 `os.*`。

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

驱动器声明自己能做什么；提供命令之前先询问：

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

## 执行文件操作

任何修改文件的操作都要遵守两条规则：

- **不在循环上。** 工作通过 [`run_with_progress()`](../../reference/navigator/lib/system/progress.md#run_with_progress) 在线程上运行，只有耗时较长时才显示进度框。线程和循环共享一个 [`Job`](../../reference/navigator/lib/system/job.md#job)：普通字段和一个停止标志，绝不共享控件或响应式状态。
- **经过 `file.*` 钩子。** 先询问 `before`（插件可能拒绝），再通知 `after`，否则守卫插件会被绕过。钩子声明在 `navigator/lib/plugins/hooks.py` 中。

一个由处理函数启动的 Manager 方法，把所选文件截断为零：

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

有自己钩子的操作（复制、删除、创建目录、重命名……）直接使用 `HOOKS.before(name, **payload)` 和 `HOOKS.fire(name, **payload)`，就像 F7 那样：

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

需要从自己的线程提问的工作线程使用 `navigator.lib.plugins.hooks.asker(job, origin)`，它通过 job 把问题交给循环。长时间运行的复制和删除任务是更完整的示例：`navigator/lib/file_ops/filecopy.py` 和 `fileerase.py`。

## 模型与数据库

Navigator 的表是 `navigator/models/` 下的模型文档，每个一个目录，像任何组件一样构建：

```nml
from navkit.database import Model

#: Something Navigator has done once in this database and must not do again.
Marker(Model):
    table: "markers"
    #: What was done, in words.
    field name: str
    unique by_name: name
```

通过类来使用它们；数据库在 `main()` 中打开，每个测试都会得到一个空的 `:memory:` 数据库。

```python
from navigator.models.marker import Marker

if not Marker.where(name="bookmarks seeded").exists():
    seed()
    Marker.create(name="bookmarks seeded")
```

查询很快，但仍然是磁盘访问：在处理函数中尽量少用，批量工作放到线程上做。[数据库](12-database.md) 介绍模型、查询和迁移。
