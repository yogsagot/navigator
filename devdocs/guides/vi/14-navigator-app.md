<!-- source: c908dedc028d -->
# Bên trong Navigator

Trình quản lý tệp là một ứng dụng navkit có widget gốc là một thành phần (component) navml. Trang này chỉ ra mọi thứ nằm ở đâu và đi qua những thay đổi hay gặp nhất: một lệnh, một cài đặt, một thao tác tệp.

## Mọi thứ nằm ở đâu

| Đường dẫn | Nội dung |
|---|---|
| `navigator/__main__.py` | `main()`, dòng lệnh, và [`Navigator`](../../reference/navigator/__main__.md#navigator), tức ứng dụng |
| `navigator/widgets/shell/shell/` | [`Shell`](../../reference/navigator/widgets/shell/shell/shell.md#shell), widget gốc: console, màn hình nền, thanh menu, dòng lệnh, thanh phím |
| `navigator/widgets/manager/manager/` | [`Manager`](../../reference/navigator/widgets/manager/manager/manager.md#manager), cửa sổ hai bảng, được chia thành các mixin theo tính năng |
| `navigator/widgets/manager/panel/` | [`Panel`](../../reference/navigator/widgets/manager/panel/panel.md#panel), một danh sách tệp |
| `navigator/commands.py`, `navigator/widgets/*/commands.py` | các lệnh, được nhóm cùng các widget xử lý chúng |
| `navigator/settings.py` | [`SETTINGS`](../../reference/navigator/settings.md), mọi mục của `navigator.ini` |
| `navigator/lib/` | các mô hình (model): ổ đĩa, thao tác tệp, trình xem, trình soạn thảo, cấu hình |
| `navigator/models/` | các bảng cơ sở dữ liệu, mỗi bảng một tài liệu mô hình |

**Đừng bao giờ import một widget từ `navigator.__main__`.** Module đó đã được nạp dưới tên `__main__`, và import nó theo tên sẽ tạo bản sao thứ hai của mọi lớp. Hãy import mỗi widget từ module riêng của nó:

```python
from navigator.widgets.manager.manager import Manager
from navigator.widgets.manager.panel.panel import Panel
from navigator.widgets.shell.shell import Shell
```

## Khởi động

`main()` làm mọi việc chạm đến đĩa, theo thứ tự này, rồi dựng ứng dụng và chạy nó:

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

`Navigator.__init__` không chạm đến đĩa, vì vậy một kiểm thử có thể dựng nó trực tiếp. Nó tạo `Shell`, và `Shell` tạo thanh menu, màn hình nền và `Manager` đầu tiên. Sau đó [`Navigator.on_start()`](../../reference/navigator/__main__.md#navigatoron_start) khôi phục màn hình nền đã lưu, khởi động các bộ hẹn giờ, và cuối cùng khởi động các plugin mà không chờ chúng.

Từ ứng dụng, các đối tượng chính chỉ cách một thuộc tính:

```python
app.shell                  # the Shell (also app.root)
app.shell.desktop          # the windows
app.shell.menu.file        # a menu of the bar, by its id
app.manager                # the first file manager
app.manager.active_panel   # and .passive_panel, .left, .right
```

## Bảng tệp

Một bảng hiển thị một thư mục. Vị trí của nó là [`Panel.location`](../../reference/navigator/widgets/manager/panel/panel.md#panellocation), một `Location`, dùng được với mọi ổ đĩa; `Panel.path` là cùng vị trí đó dưới dạng `Path` cục bộ và ném ngoại lệ trên mọi ổ đĩa khác.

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

Danh sách được đọc trên một luồng (thread). Mã di chuyển một bảng rồi đọc `items` phải chờ lần đọc đó (trong kiểm thử, [`LISTED`](16-testing.md#chờ-công-việc-trên-một-luồng)).

## Lệnh

Một lệnh là một lớp nhỏ, một lớp con của `Event`, được đặt tên theo lệnh `cm*` của DN khi có lệnh tương ứng. Nó không mang mã; trình xử lý là một phương thức `on_*` được đặt theo tên lệnh ở dạng snake case, trên widget trả lời lệnh đó.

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

Một phím, một mục menu, thanh phím và *Bảng lệnh* (command palette) đều phát lệnh từ widget đang có tiêu điểm; widget gần nhất có trình xử lý sẽ chạy nó. Một lệnh không ai xử lý sẽ bị làm mờ. Xem [Sự kiện, lệnh và phím](05-events-commands-keys.md) để biết cơ chế.

## Thêm một lệnh, từ đầu đến cuối

Ví dụ thêm *Panel > Kích thước vùng chọn* trên Alt+Z vào trình quản lý tệp.

**1. Lệnh**, trong `navigator/widgets/manager/commands.py` (và trong `__all__` của nó):

```python
class ShowSelectionSize(Command):
    """Panel > Selection size: how many bytes the selection holds."""

    title = "Size"
```

**2. Trình xử lý.** Một phương thức mixin khởi động công việc và trả về ngay; một trình xử lý không bao giờ await một hộp thoại.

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

Một lệnh chỉ một dòng có thể đặt trong mục `commands:` của markup thay vào đó, như phần lớn lệnh của `manager.nml`: `ShowSelectionSize: root.spawn(root.show_selection_size(root.active_panel))`.

**3. Khi nào nó được chạy.** `refusal()` trả về lý do không được, hoặc `""`; một mục menu hiển thị lý do đó làm tooltip.

```python
def refusal(self, command: Any) -> str:
    panel = self.active_panel
    if isinstance(command, ShowSelectionSize) and not self.selection(panel):
        return tr("No file is tagged or at the cursor")
    ...
```

**4. Phím và mục menu**, trong `manager.nml`: một dòng trong `keys:` và một mục trong menu *Panel*.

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

Mục menu hiển thị phím mà bảng phím gán; `key='Alt-Z'` chỉ dành cho lệnh không bảng phím nào gán. Một lệnh cho toàn ứng dụng thì đặt trong `Navigator.keys` và `main_menu.nml`.

**5. Sinh lại và kiểm tra:**

```sh
./venv/bin/python -m navml build navkit navml navigator   # the generated halves of manager.nml
./venv/bin/python tools/keymap_default.py                  # keybindings_default.ini gains show_selection_size
./venv/bin/python tools/i18n.py extract lv                 # new captions into a catalogue (each language)
./venv/bin/python -m pytest tests/test_keybindings.py tests/test_nml_build.py
```

Dòng của lệnh trong `keybindings.ini` là tên lớp của nó ở dạng snake case, nên đổi tên lớp sẽ đổi tên phím tắt của người dùng.

## Cài đặt

Mỗi cài đặt là một trường của một [`Section`](../../reference/navigator/settings.md#section) trên `SETTINGS` dùng chung. Giá trị là phản ứng (reactive): mã đọc nó trong một hiệu ứng (effect) hoặc một ràng buộc sẽ đi theo thay đổi.

```python
from navigator.settings import SETTINGS

if SETTINGS.file_manager.beep_after_copy:
    app.bell()
```

Trong markup, hãy ràng buộc với nó: `visible: SETTINGS.editor.show_options`.

**Thêm một cài đặt** nghĩa là thêm một [`Setting`](../../reference/navigator/settings.md#setting) vào mục, cùng với mã đọc nó. Kiểu của giá trị mặc định quyết định cách phân tích văn bản trong tệp; `doc` là chú thích trong tệp và tooltip trên trang thiết lập.

```python
class FMSetupData(Section):
    name = "file_manager"
    ...
    confirm_symlinks: bool = Setting(False, doc="F5 asks before copying a symbolic link")
    sort_folders: str = Setting("first", choices=("first", "mixed"), doc="Where directories are listed")
```

Khi đó một hộp kiểm cần tên của nó ở cuối tuple nhóm của trang (`BEHAVIOR`, `DISPLAY`) và một caption ở cuối `items` của `CheckBoxes` đó trong `.nml` của trang thiết lập. Một mục mới cũng được thêm vào `SECTIONS` và được khai báo kiểu (annotate) trên `Settings`.

Thay đổi và lưu, như nút OK của một hộp thoại thiết lập làm:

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

`save(section=...)` đọc lại tệp và chỉ thay mục đó, nên những chỉnh sửa tay ở chỗ khác được giữ nguyên. Từ một cửa sổ lưu thường xuyên, hãy dùng `navigator.settings.save_or_say(section, app)`, hàm này báo lỗi một lần.

## Ổ đĩa và `Location`

Tệp có thể nằm trên đĩa, trên máy chủ, trong tệp nén hoặc trong bộ nhớ. Một [`Location`](../../reference/navigator/lib/drives/location.md#location) cho biết ở đâu; [ổ đĩa](../../reference/navigator/lib/drives/base.md#drive) mà `drive_of()` tìm cho nó sẽ đọc và ghi ở đó. Mã muốn chạy trên mọi ổ đĩa nhận một `Location` và không bao giờ gọi `open()` hay `os.*` trên nó.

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

Một ổ đĩa khai báo những gì nó làm được; hãy hỏi trước khi đề xuất một lệnh:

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

## Thực hiện một thao tác tệp

Hai quy tắc áp dụng cho mọi thứ thay đổi tệp:

- **Ngoài vòng lặp.** Công việc chạy trên một luồng qua [`run_with_progress()`](../../reference/navigator/lib/system/progress.md#run_with_progress), hàm này chỉ hiển thị hộp tiến trình nếu việc kéo dài. Luồng và vòng lặp dùng chung một [`Job`](../../reference/navigator/lib/system/job.md#job): các trường thường và một cờ dừng, không bao giờ là widget hay trạng thái phản ứng.
- **Qua các hook `file.*`.** Hỏi `before` (một plugin có thể từ chối) và báo `after`, nếu không một plugin bảo vệ sẽ bị bỏ qua. Các hook được khai báo trong `navigator/lib/plugins/hooks.py`.

Một phương thức của Manager do một trình xử lý spawn, cắt cụt các tệp đã chọn:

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

Một thao tác có hook riêng (sao chép, xóa, mkdir, đổi tên...) dùng trực tiếp `HOOKS.before(name, **payload)` và `HOOKS.fire(name, **payload)`, như F7 làm:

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

Một worker cần hỏi từ luồng của nó dùng `navigator.lib.plugins.hooks.asker(job, origin)`, hàm này chuyển câu hỏi đến vòng lặp qua job. Các job sao chép và xóa chạy lâu là những ví dụ đầy đủ hơn: `navigator/lib/file_ops/filecopy.py` và `fileerase.py`.

## Mô hình và cơ sở dữ liệu

Các bảng của Navigator là tài liệu mô hình dưới `navigator/models/`, mỗi bảng một thư mục, được dựng như mọi thành phần:

```nml
from navkit.database import Model

#: Something Navigator has done once in this database and must not do again.
Marker(Model):
    table: "markers"
    #: What was done, in words.
    field name: str
    unique by_name: name
```

Hãy dùng chúng qua lớp; cơ sở dữ liệu được mở trong `main()`, và mỗi kiểm thử nhận một cơ sở dữ liệu `:memory:` rỗng.

```python
from navigator.models.marker import Marker

if not Marker.where(name="bookmarks seeded").exists():
    seed()
    Marker.create(name="bookmarks seeded")
```

Truy vấn nhanh nhưng vẫn là truy cập đĩa: từ một trình xử lý, hãy giữ chúng ít, và làm việc khối lượng lớn trên một luồng. [Cơ sở dữ liệu](12-database.md) trình bày mô hình, truy vấn và di chuyển (migration).
