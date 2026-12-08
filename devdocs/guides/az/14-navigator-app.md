<!-- source: c908dedc028d -->
# Navigator-un daxili quruluşu

Fayl meneceri kök vidceti navml komponenti olan bir navkit tətbiqidir. Bu səhifə nəyin harada olduğunu göstərir və ən çox edilən dəyişiklikləri addım-addım keçir: əmr, parametr, fayl əməliyyatı.

## Nə harada yerləşir

| Yol | Nə |
|---|---|
| `navigator/__main__.py` | `main()`, əmr sətri arqumentləri və [`Navigator`](../../reference/navigator/__main__.md#navigator), tətbiqin özü |
| `navigator/widgets/shell/shell/` | [`Shell`](../../reference/navigator/widgets/shell/shell/shell.md#shell), kök vidcet: konsol, masaüstü, menyu zolağı, əmr sətri, düymə zolağı |
| `navigator/widgets/manager/manager/` | [`Manager`](../../reference/navigator/widgets/manager/manager/manager.md#manager), iki panelli pəncərə, imkanlara görə mixin-lərə bölünmüş |
| `navigator/widgets/manager/panel/` | [`Panel`](../../reference/navigator/widgets/manager/panel/panel.md#panel), bir fayl siyahısı |
| `navigator/commands.py`, `navigator/widgets/*/commands.py` | əmrlər, onları emal edən vidcetlərlə birlikdə qruplaşdırılmış |
| `navigator/settings.py` | [`SETTINGS`](../../reference/navigator/settings.md), `navigator.ini` faylının hər bölməsi |
| `navigator/lib/` | modellər: sürücülər, fayl əməliyyatları, baxış, redaktor, konfiqurasiya |
| `navigator/models/` | verilənlər bazasının cədvəlləri, hər biri bir model sənədi |

**Vidceti heç vaxt `navigator.__main__` modulundan idxal etməyin.** O modul artıq `__main__` kimi yüklənib və onu adı ilə idxal etmək hər sinfin ikinci nüsxəsini yaradır. Hər vidceti öz modulundan idxal edin:

```python
from navigator.widgets.manager.manager import Manager
from navigator.widgets.manager.panel.panel import Panel
from navigator.widgets.shell.shell import Shell
```

## Başlanğıc

`main()` diskə toxunan hər şeyi bu sırada edir, sonra tətbiqi qurur və işə salır:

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

`Navigator.__init__` diskə toxunmur, buna görə test onu birbaşa qura bilər. O, `Shell` yaradır, `Shell` isə menyu zolağını, masaüstünü və ilk `Manager` obyektini yaradır. Sonra [`Navigator.on_start()`](../../reference/navigator/__main__.md#navigatoron_start) saxlanmış masaüstünü bərpa edir, taymerləri işə salır və ən sonda plaginləri onları gözləmədən işə salır.

Tətbiqdən əsas obyektlərə bir atribut vasitəsilə çatmaq olur:

```python
app.shell                  # the Shell (also app.root)
app.shell.desktop          # the windows
app.shell.menu.file        # a menu of the bar, by its id
app.manager                # the first file manager
app.manager.active_panel   # and .passive_panel, .left, .right
```

## Panellər

Panel bir qovluğu göstərir. Onun yerini [`Panel.location`](../../reference/navigator/widgets/manager/panel/panel.md#panellocation) saxlayır: istənilən sürücüdə işləyən `Location`; `Panel.path` eyni yerdir, lokal `Path` kimi, və başqa istənilən sürücüdə istisna atır.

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

Siyahı axında (thread) oxunur. Paneli başqa yerə keçirib sonra `items` xassəsini oxuyan kod oxunmanı gözləməlidir (testlərdə [`LISTED`](16-testing.md#axındakı-işin-gözlənilməsi)).

## Əmrlər

Əmr kiçik sinifdir, `Event` sinfinin alt sinfi; DN-də uyğun `cm*` əmri olubsa, onun adını daşıyır. Onda kod yoxdur; emaledici onu cavablandıran vidcetdəki, əmrin adını snake case ilə daşıyan `on_*` metodudur.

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

Düymə, menyu bəndi, düymə zolağı və əmr palitrası əmri fokusdakı vidcetdən göndərir; onu emaledicisi olan ən yaxın vidcet icra edir. Heç kimin emal etmədiyi əmr boz göstərilir. Mexanizm üçün [Hadisələr, əmrlər və düymələr](05-events-commands-keys.md) bələdçisinə baxın.

## Əmrin əlavə edilməsi, əvvəldən axıra

Nümunə fayl menecerinə Alt+Z ilə *Panel > Seçmənin ölçüsü* əmrini əlavə edir.

**1. Əmr**, `navigator/widgets/manager/commands.py` faylında (və onun `__all__` siyahısında):

```python
class ShowSelectionSize(Command):
    """Panel > Selection size: how many bytes the selection holds."""

    title = "Size"
```

**2. Emaledici.** Mixin metodu işi başladır və dərhal qayıdır; emaledici heç vaxt dialoqu gözləmir (await).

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

Bir sətirlik kod bunun əvəzinə nişanlamanın `commands:` bölməsinə yazıla bilər, `manager.nml` faylındakı əksər əmrlər kimi: `ShowSelectionSize: root.spawn(root.show_selection_size(root.active_panel))`.

**3. Nə vaxt işləyə bilər.** `refusal()` səbəbi və ya `""` qaytarır; menyu bəndi səbəbi ipucu kimi göstərir.

```python
def refusal(self, command: Any) -> str:
    panel = self.active_panel
    if isinstance(command, ShowSelectionSize) and not self.selection(panel):
        return tr("No file is tagged or at the cursor")
    ...
```

**4. Düymə və menyu bəndi**, `manager.nml` faylında: `keys:` bölməsində bir sətir və Panel menyusunda bir bənd.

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

Bənd cədvəlin təyin etdiyi düyməni göstərir; `key='Alt-Z'` yalnız heç bir cədvəlin təyin etmədiyi əmr üçündür. Bütün tətbiqə aid əmr bunun əvəzinə `Navigator.keys` və `main_menu.nml` içinə yazılır.

**5. Yenidən generasiya edin və yoxlayın:**

```sh
./venv/bin/python -m navml build navkit navml navigator   # the generated halves of manager.nml
./venv/bin/python tools/keymap_default.py                  # keybindings_default.ini gains show_selection_size
./venv/bin/python tools/i18n.py extract lv                 # new captions into a catalogue (each language)
./venv/bin/python -m pytest tests/test_keybindings.py tests/test_nml_build.py
```

Əmrin `keybindings.ini` faylındakı sətri onun sinif adının snake case formasıdır, ona görə sinfin adını dəyişmək istifadəçinin düymə təyinatının da adını dəyişir.

## Parametrlər

Hər parametr ortaq `SETTINGS` üzərindəki bir [`Section`](../../reference/navigator/settings.md#section) bölməsinin sahəsidir. Qiymət reaktivdir: onu effektdə və ya bağlamada oxuyan kod dəyişikliyi izləyir.

```python
from navigator.settings import SETTINGS

if SETTINGS.file_manager.beep_after_copy:
    app.bell()
```

Nişanlamada ona bağlayın: `visible: SETTINGS.editor.show_options`.

**Parametr əlavə etmək** bölməyə onu oxuyan kodla birlikdə bir [`Setting`](../../reference/navigator/settings.md#setting) əlavə etmək deməkdir. Faylın mətninin necə təhlil olunacağını defolt qiymətin tipi müəyyən edir; `doc` fayldakı şərh və parametrlər səhifəsindəki ipucudur.

```python
class FMSetupData(Section):
    name = "file_manager"
    ...
    confirm_symlinks: bool = Setting(False, doc="F5 asks before copying a symbolic link")
    sort_folders: str = Setting("first", choices=("first", "mixed"), doc="Where directories are listed")
```

Seçim qutusu üçün sonra onun adı səhifənin qrup kortejinin (`BEHAVIOR`, `DISPLAY`) sonuna, başlığı isə parametrlər səhifəsinin `.nml` faylında həmin `CheckBoxes` elementinin `items` siyahısının sonuna əlavə olunmalıdır. Yeni bölmə həmçinin `SECTIONS` siyahısına əlavə edilir və `Settings` sinfində annotasiya olunur.

Dəyişdirmək və saxlamaq, parametrlər dialoqunun OK düyməsinin etdiyi kimi:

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

`save(section=...)` faylı yenidən oxuyur və yalnız həmin bölməni əvəz edir, ona görə başqa yerlərdə əl ilə edilmiş düzəlişlər qalır. Tez-tez saxlayan pəncərədən `navigator.settings.save_or_say(section, app)` işlədin; o, uğursuzluğu bir dəfə bildirir.

## Sürücülər və `Location`

Fayllar diskdə, serverdə, arxivdə və ya yaddaşda ola bilər. [`Location`](../../reference/navigator/lib/drives/location.md#location) harada olduğunu deyir; `drive_of()` funksiyasının onun üçün tapdığı [sürücü](../../reference/navigator/lib/drives/base.md#drive) orada oxuyur və yazır. İstənilən sürücüdə işləməli olan kod `Location` qəbul edir və onun üzərində heç vaxt `open()` və ya `os.*` çağırmır.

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

Sürücü nə edə bildiyini bəyan edir; əmri təklif etməzdən əvvəl soruşun:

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

## Fayl əməliyyatının icrası

Faylları dəyişən hər şey üçün iki qayda keçərlidir:

- **Dövrdən kənarda.** İş [`run_with_progress()`](../../reference/navigator/lib/system/progress.md#run_with_progress) vasitəsilə axında gedir; o, irəliləyiş pəncərəsini yalnız iş uzun çəkdikdə göstərir. Axın və dövr bir [`Job`](../../reference/navigator/lib/system/job.md#job) obyektini paylaşır: adi sahələr və dayandırma bayrağı, heç vaxt vidcet və ya reaktiv vəziyyət yox.
- **`file.*` qarmaqları vasitəsilə.** `before` mərhələsində soruşun (plagin imtina edə bilər) və `after` mərhələsində xəbər verin, yoxsa qoruyucu plagin yan keçilir. Qarmaqlar `navigator/lib/plugins/hooks.py` faylında bəyan olunub.

Emaledicinin işə saldığı bir Manager metodu, seçilmiş faylları sıfır uzunluğa qədər kəsir:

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

Öz qarmağı olan əməliyyat (kopyalama, silmə, mkdir, adın dəyişdirilməsi...) F7 kimi `HOOKS.before(name, **payload)` və `HOOKS.fire(name, **payload)` çağırışlarını birbaşa işlədir:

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

Öz axınından sual verməli olan işçi `navigator.lib.plugins.hooks.asker(job, origin)` işlədir; o, sualı iş (job) vasitəsilə dövrə ötürür. Daha dolğun nümunələr uzun sürən kopyalama və silmə işləridir: `navigator/lib/file_ops/filecopy.py` və `fileerase.py`.

## Modellər və verilənlər bazası

Navigator-un cədvəlləri `navigator/models/` altında model sənədləridir, hər biri öz qovluğunda, istənilən komponent kimi qurulur:

```nml
from navkit.database import Model

#: Something Navigator has done once in this database and must not do again.
Marker(Model):
    table: "markers"
    #: What was done, in words.
    field name: str
    unique by_name: name
```

Onları sinif vasitəsilə işlədin; verilənlər bazası `main()` içində açılır və hər test boş `:memory:` bazası alır.

```python
from navigator.models.marker import Marker

if not Marker.where(name="bookmarks seeded").exists():
    seed()
    Marker.create(name="bookmarks seeded")
```

Sorğular sürətlidir, amma yenə də diskə müraciətdir: emaledicidə onların sayını az saxlayın, kütləvi işi isə axında görün. Modelləri, sorğuları və miqrasiyanı [Verilənlər bazası](12-database.md) bələdçisi əhatə edir.
