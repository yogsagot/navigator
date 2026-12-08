<!-- source: c908dedc028d -->
# Navigator의 내부

파일 관리자는 루트 위젯이 navml 컴포넌트인 navkit 애플리케이션입니다. 이 페이지는 무엇이 어디에 있는지 보여 주고, 가장 자주 하는 변경인 명령, 설정, 파일 작업을 차례로 살펴봅니다.

## 무엇이 어디에 있는가

| 경로 | 내용 |
|---|---|
| `navigator/__main__.py` | `main()`, 명령줄 처리, 애플리케이션인 [`Navigator`](../../reference/navigator/__main__.md#navigator) |
| `navigator/widgets/shell/shell/` | 루트 위젯 [`Shell`](../../reference/navigator/widgets/shell/shell/shell.md#shell): 콘솔, 데스크톱, 메뉴 막대, 명령줄, 키 막대 |
| `navigator/widgets/manager/manager/` | 2패널 창 [`Manager`](../../reference/navigator/widgets/manager/manager/manager.md#manager). 기능별로 믹스인으로 나뉘어 있습니다 |
| `navigator/widgets/manager/panel/` | 파일 목록 하나인 [`Panel`](../../reference/navigator/widgets/manager/panel/panel.md#panel) |
| `navigator/commands.py`, `navigator/widgets/*/commands.py` | 명령. 그것을 처리하는 위젯과 함께 묶여 있습니다 |
| `navigator/settings.py` | `navigator.ini`의 모든 섹션인 [`SETTINGS`](../../reference/navigator/settings.md) |
| `navigator/lib/` | 모델: 드라이브, 파일 작업, 뷰어, 편집기, 구성 |
| `navigator/models/` | 데이터베이스 테이블. 테이블마다 모델 문서가 하나씩 있습니다 |

**위젯을 `navigator.__main__`에서 임포트하지 마십시오.** 그 모듈은 이미 `__main__`으로 로드되어 있어서, 이름으로 임포트하면 모든 클래스의 두 번째 사본이 만들어집니다. 각 위젯은 자신의 모듈에서 임포트하십시오.

```python
from navigator.widgets.manager.manager import Manager
from navigator.widgets.manager.panel.panel import Panel
from navigator.widgets.shell.shell import Shell
```

## 시작

`main()`은 디스크에 닿는 모든 일을 이 순서로 한 뒤, 애플리케이션을 만들어 실행합니다.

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

`Navigator.__init__`은 디스크에 닿지 않으며, 그래서 테스트가 직접 만들 수 있습니다. 이것이 `Shell`을 만들고, `Shell`이 메뉴 막대, 데스크톱, 첫 번째 `Manager`를 만듭니다. 그다음 [`Navigator.on_start()`](../../reference/navigator/__main__.md#navigatoron_start)가 저장된 데스크톱을 복원하고, 타이머를 시작하고, 마지막으로 플러그인을 기다리지 않고 시작합니다.

애플리케이션에서 주요 객체는 속성 하나만 거치면 닿습니다.

```python
app.shell                  # the Shell (also app.root)
app.shell.desktop          # the windows
app.shell.menu.file        # a menu of the bar, by its id
app.manager                # the first file manager
app.manager.active_panel   # and .passive_panel, .left, .right
```

## 패널

패널은 디렉터리 하나를 보여 줍니다. 패널의 위치는 `Location`인 [`Panel.location`](../../reference/navigator/widgets/manager/panel/panel.md#panellocation)이며, 어떤 드라이브에서든 쓸 수 있습니다. `Panel.path`는 같은 위치를 로컬 `Path`로 준 것이며, 다른 드라이브에서는 예외를 발생시킵니다.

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

목록은 스레드에서 읽힙니다. 패널을 옮긴 뒤 `items`를 읽는 코드는 읽기가 끝나기를 기다려야 합니다(테스트에서는 [`LISTED`](16-testing.md#스레드에서-하는-작업-기다리기)).

## 명령

명령은 작은 클래스, 즉 `Event`의 하위 클래스이며, DN에 `cm*` 명령이 있었다면 그 이름을 따릅니다. 명령에는 코드가 없고, 핸들러는 명령에 응답하는 위젯에 있는, 명령 이름을 스네이크 케이스로 쓴 `on_*` 메서드입니다.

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

키, 메뉴 항목, 키 막대, 명령 팔레트는 모두 포커스를 가진 위젯에서 명령을 내보내고, 핸들러가 있는 가장 가까운 위젯이 그것을 실행합니다. 아무도 처리하지 않는 명령은 회색으로 표시됩니다. 그 구조는 [이벤트, 명령, 키](05-events-commands-keys.md)를 참고하십시오.

## 명령 추가하기: 처음부터 끝까지

이 예제는 파일 관리자에 Alt+Z로 여는 *패널 > 선택 크기*를 추가합니다.

**1. 명령.** `navigator/widgets/manager/commands.py`(와 그 `__all__`)에 둡니다.

```python
class ShowSelectionSize(Command):
    """Panel > Selection size: how many bytes the selection holds."""

    title = "Size"
```

**2. 핸들러.** 믹스인 메서드가 작업을 시작하고 곧바로 돌아옵니다. 핸들러는 절대 대화 상자를 await하지 않습니다.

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

한 줄짜리라면 `manager.nml`의 명령 대부분이 그렇듯 마크업의 `commands:` 섹션에 넣을 수도 있습니다. `ShowSelectionSize: root.spawn(root.show_selection_size(root.active_panel))`.

**3. 실행할 수 있는 때.** `refusal()`은 실행할 수 없는 이유를, 또는 `""`를 돌려주며, 메뉴 항목은 그 이유를 툴팁으로 보여 줍니다.

```python
def refusal(self, command: Any) -> str:
    panel = self.active_panel
    if isinstance(command, ShowSelectionSize) and not self.selection(panel):
        return tr("No file is tagged or at the cursor")
    ...
```

**4. 키와 메뉴 항목.** `manager.nml`에서 `keys:`에 한 줄을, 패널 메뉴에 항목 하나를 추가합니다.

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

항목은 키 테이블이 바인딩한 키를 보여 줍니다. `key='Alt-Z'`는 어떤 테이블도 바인딩하지 않는 명령에만 씁니다. 애플리케이션 전체를 위한 명령은 대신 `Navigator.keys`와 `main_menu.nml`에 넣습니다.

**5. 다시 생성하고 확인하기:**

```sh
./venv/bin/python -m navml build navkit navml navigator   # the generated halves of manager.nml
./venv/bin/python tools/keymap_default.py                  # keybindings_default.ini gains show_selection_size
./venv/bin/python tools/i18n.py extract lv                 # new captions into a catalogue (each language)
./venv/bin/python -m pytest tests/test_keybindings.py tests/test_nml_build.py
```

`keybindings.ini`에서 명령의 줄은 클래스 이름을 스네이크 케이스로 쓴 것이므로, 클래스 이름을 바꾸면 사용자의 바인딩 이름도 바뀝니다.

## 설정

모든 설정은 공유 객체 `SETTINGS`에 있는 [`Section`](../../reference/navigator/settings.md#section)의 필드입니다. 값은 반응형이므로, 이펙트나 바인딩 안에서 값을 읽는 코드는 변경을 따라갑니다.

```python
from navigator.settings import SETTINGS

if SETTINGS.file_manager.beep_after_copy:
    app.bell()
```

마크업에서는 여기에 바인딩합니다. `visible: SETTINGS.editor.show_options`.

**설정을 추가하려면** 섹션에 [`Setting`](../../reference/navigator/settings.md#setting)을 하나 두고 그것을 읽는 코드를 씁니다. 기본값의 타입이 파일 텍스트를 해석하는 방법을 정하며, `doc`은 파일 안의 주석이자 설정 페이지의 툴팁입니다.

```python
class FMSetupData(Section):
    name = "file_manager"
    ...
    confirm_symlinks: bool = Setting(False, doc="F5 asks before copying a symbolic link")
    sort_folders: str = Setting("first", choices=("first", "mixed"), doc="Where directories are listed")
```

그러면 확인란에는 페이지의 그룹 튜플(`BEHAVIOR`, `DISPLAY`) 끝에 그 이름이, 설정 페이지 `.nml`에 있는 그 `CheckBoxes`의 `items` 끝에 캡션이 필요합니다. 새 섹션은 `SECTIONS`에도 추가하고 `Settings`에 타입 주석을 답니다.

설정 대화 상자의 확인이 하는 것처럼 값을 바꾸고 저장하기:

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

`save(section=...)`은 파일을 다시 읽어 그 섹션만 바꾸므로, 다른 곳을 손으로 고친 내용은 그대로 남습니다. 자주 저장하는 창에서는 실패를 한 번만 알려 주는 `navigator.settings.save_or_say(section, app)`를 쓰십시오.

## 드라이브와 `Location`

파일은 디스크에, 서버에, 압축 파일 안에, 또는 메모리에 있을 수 있습니다. [`Location`](../../reference/navigator/lib/drives/location.md#location)이 위치를 말하고, `drive_of()`가 그 위치에 대해 찾아 주는 [드라이브](../../reference/navigator/lib/drives/base.md#drive)가 그곳을 읽고 씁니다. 어떤 드라이브에서든 동작해야 하는 코드는 `Location`을 받으며, 그것에 대해 `open()`이나 `os.*`를 절대 호출하지 않습니다.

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

드라이브는 자신이 할 수 있는 일을 선언합니다. 명령을 제공하기 전에 물어보십시오.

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

## 파일 작업 수행하기

파일을 바꾸는 모든 작업에는 두 가지 규칙이 적용됩니다.

- **루프 밖에서.** 작업은 [`run_with_progress()`](../../reference/navigator/lib/system/progress.md#run_with_progress)를 통해 스레드에서 실행되며, 이것은 오래 걸릴 때만 진행 상자를 보여 줍니다. 스레드와 루프는 [`Job`](../../reference/navigator/lib/system/job.md#job)을 공유합니다. 일반 필드와 중지 플래그일 뿐, 위젯이나 반응형 상태는 절대 공유하지 않습니다.
- **`file.*` 훅을 거쳐서.** `before`에 묻고(플러그인이 거부할 수 있습니다) `after`에 알리십시오. 그렇지 않으면 보호 플러그인을 우회하게 됩니다. 훅은 `navigator/lib/plugins/hooks.py`에 선언되어 있습니다.

핸들러가 spawn하는 Manager 메서드로, 선택한 파일들의 길이를 0으로 자르는 예입니다.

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

자체 훅이 있는 작업(복사, 삭제, mkdir, 이름 바꾸기...)은 F7이 하듯 `HOOKS.before(name, **payload)`와 `HOOKS.fire(name, **payload)`를 직접 씁니다.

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

스레드에서 무언가를 물어야 하는 워커는 `navigator.lib.plugins.hooks.asker(job, origin)`를 쓰며, 이것은 job을 통해 질문을 루프에 전달합니다. 오래 실행되는 복사와 삭제 작업이 더 완전한 예입니다. `navigator/lib/file_ops/filecopy.py`와 `fileerase.py`.

## 모델과 데이터베이스

Navigator의 테이블은 `navigator/models/` 아래의 모델 문서이며, 하나마다 디렉터리 하나이고 다른 컴포넌트처럼 빌드됩니다.

```nml
from navkit.database import Model

#: Something Navigator has done once in this database and must not do again.
Marker(Model):
    table: "markers"
    #: What was done, in words.
    field name: str
    unique by_name: name
```

클래스를 통해 사용하십시오. 데이터베이스는 `main()`에서 열리며, 각 테스트는 빈 `:memory:` 데이터베이스를 받습니다.

```python
from navigator.models.marker import Marker

if not Marker.where(name="bookmarks seeded").exists():
    seed()
    Marker.create(name="bookmarks seeded")
```

쿼리는 빠르지만 그래도 디스크 접근입니다. 핸들러에서는 쿼리를 적게 하고, 대량 작업은 스레드에서 하십시오. 모델, 쿼리, 마이그레이션은 [데이터베이스](12-database.md)에서 다룹니다.
