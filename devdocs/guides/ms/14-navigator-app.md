<!-- source: c908dedc028d -->
# Di dalam Navigator

Pengurus fail ialah aplikasi navkit yang widget akarnya ialah komponen navml. Halaman ini memetakan tempat letaknya
setiap perkara dan menerangkan langkah demi langkah perubahan yang paling kerap dibuat: arahan, tetapan, operasi fail.

## Tempat letak setiap perkara

| Laluan | Apa |
|---|---|
| `navigator/__main__.py` | `main()`, baris arahan, dan [`Navigator`](../../reference/navigator/__main__.md#navigator), aplikasi itu |
| `navigator/widgets/shell/shell/` | [`Shell`](../../reference/navigator/widgets/shell/shell/shell.md#shell), widget akar: konsol, desktop, bar menu, baris arahan, bar kekunci |
| `navigator/widgets/manager/manager/` | [`Manager`](../../reference/navigator/widgets/manager/manager/manager.md#manager), tetingkap dua panel, dipecahkan kepada mixin mengikut ciri |
| `navigator/widgets/manager/panel/` | [`Panel`](../../reference/navigator/widgets/manager/panel/panel.md#panel), satu senarai fail |
| `navigator/commands.py`, `navigator/widgets/*/commands.py` | arahan, dikumpulkan bersama widget yang mengendalikannya |
| `navigator/settings.py` | [`SETTINGS`](../../reference/navigator/settings.md), setiap bahagian `navigator.ini` |
| `navigator/lib/` | model: pemacu, operasi fail, pemapar, editor, konfigurasi |
| `navigator/models/` | jadual pangkalan data, satu dokumen model bagi setiap satu |

**Jangan sekali-kali mengimport widget daripada `navigator.__main__`.** Modul itu sudah dimuatkan sebagai `__main__`,
dan mengimportnya dengan nama membina salinan kedua bagi setiap kelas. Import setiap widget daripada modulnya sendiri:

```python
from navigator.widgets.manager.manager import Manager
from navigator.widgets.manager.panel.panel import Panel
from navigator.widgets.shell.shell import Shell
```

## Permulaan

`main()` melakukan segala yang menyentuh cakera, dalam urutan ini, kemudian membina aplikasi dan menjalankannya:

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

`Navigator.__init__` tidak menyentuh cakera, sebab itulah ujian boleh membinanya secara terus. Ia membuat `Shell`,
yang membuat bar menu, desktop dan `Manager` yang pertama.
[`Navigator.on_start()`](../../reference/navigator/__main__.md#navigatoron_start) kemudian memulihkan desktop yang
disimpan, memulakan pemasa, dan memulakan pemalam paling akhir, tanpa menunggunya.

Daripada aplikasi, objek utama hanya satu atribut jauhnya:

```python
app.shell                  # the Shell (also app.root)
app.shell.desktop          # the windows
app.shell.menu.file        # a menu of the bar, by its id
app.manager                # the first file manager
app.manager.active_panel   # and .passive_panel, .left, .right
```

## Panel

Panel menunjukkan satu direktori. Tempatnya ialah
[`Panel.location`](../../reference/navigator/widgets/manager/panel/panel.md#panellocation), sebuah `Location`, yang
berfungsi untuk mana-mana pemacu; `Panel.path` ialah perkara yang sama sebagai `Path` setempat dan membangkitkan ralat
pada pemacu lain.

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

Senarai dibaca pada thread. Kod yang mengalihkan panel dan kemudian membaca `items` mesti menunggu bacaan itu (dalam
ujian, [`LISTED`](16-testing.md#menunggu-kerja-pada-thread)).

## Arahan

Arahan ialah kelas kecil, subkelas `Event`, dinamakan sempena arahan `cm*` DN jika ada. Ia tidak membawa kod;
pengendalinya ialah kaedah `on_*` yang dinamakan sempenanya dalam snake case, pada widget yang menjawabnya.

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

Kekunci, item menu, bar kekunci dan palet arahan semuanya memancarkan arahan daripada widget yang difokus; widget
terdekat yang mempunyai pengendali menjalankannya. Arahan yang tidak dikendalikan oleh sesiapa dikelabukan. Lihat
[Peristiwa, arahan dan kekunci](05-events-commands-keys.md) untuk mekanismenya.

## Menambah arahan, dari awal hingga akhir

Contoh ini menambah *Panel > Saiz pemilihan* pada Alt+Z dalam pengurus fail.

**1. Arahan**, dalam `navigator/widgets/manager/commands.py` (dan `__all__`nya):

```python
class ShowSelectionSize(Command):
    """Panel > Selection size: how many bytes the selection holds."""

    title = "Size"
```

**2. Pengendali.** Kaedah mixin memulakan kerja dan kembali serta-merta; pengendali tidak pernah menunggu (await)
kotak dialog.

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

Arahan satu baris boleh diletakkan dalam bahagian `commands:` penanda, seperti kebanyakan arahan dalam `manager.nml`:
`ShowSelectionSize: root.spawn(root.show_selection_size(root.active_panel))`.

**3. Bila ia boleh dijalankan.** `refusal()` memulangkan sebab ia tidak boleh, atau `""`; item menu menunjukkan sebab
itu sebagai petua alatnya.

```python
def refusal(self, command: Any) -> str:
    panel = self.active_panel
    if isinstance(command, ShowSelectionSize) and not self.selection(panel):
        return tr("No file is tagged or at the cursor")
    ...
```

**4. Kekunci dan item menu**, dalam `manager.nml`: satu baris dalam `keys:` dan satu entri dalam menu Panel.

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

Item itu menunjukkan kekunci yang diikat oleh jadual; `key='Alt-Z'` hanya untuk arahan yang tidak diikat oleh mana-mana
jadual. Arahan untuk seluruh aplikasi diletakkan dalam `Navigator.keys` dan `main_menu.nml` sebaliknya.

**5. Jana semula dan semak:**

```sh
./venv/bin/python -m navml build navkit navml navigator   # the generated halves of manager.nml
./venv/bin/python tools/keymap_default.py                  # keybindings_default.ini gains show_selection_size
./venv/bin/python tools/i18n.py extract lv                 # new captions into a catalogue (each language)
./venv/bin/python -m pytest tests/test_keybindings.py tests/test_nml_build.py
```

Baris arahan itu dalam `keybindings.ini` ialah nama kelasnya dalam snake case, jadi menamakan semula kelas itu turut
menamakan semula kekunci pintas pengguna.

## Tetapan

Setiap tetapan ialah medan sebuah [`Section`](../../reference/navigator/settings.md#section) pada `SETTINGS` yang
dikongsi. Nilainya reaktif: kod yang membacanya dalam kesan (effect) atau ikatan mengikut perubahannya.

```python
from navigator.settings import SETTINGS

if SETTINGS.file_manager.beep_after_copy:
    app.bell()
```

Dalam penanda, ikatkan kepadanya: `visible: SETTINGS.editor.show_options`.

**Menambah tetapan** bermaksud sebuah [`Setting`](../../reference/navigator/settings.md#setting) pada bahagian itu,
bersama kod yang membacanya. Jenis nilai lalainya menentukan cara teks fail dihuraikan; `doc` ialah ulasan dalam fail
dan petua alat pada halaman tetapan.

```python
class FMSetupData(Section):
    name = "file_manager"
    ...
    confirm_symlinks: bool = Setting(False, doc="F5 asks before copying a symbolic link")
    sort_folders: str = Setting("first", choices=("first", "mixed"), doc="Where directories are listed")
```

Kotak semak kemudian memerlukan namanya di hujung tuple kumpulan halaman itu (`BEHAVIOR`, `DISPLAY`) dan kapsyen di
hujung `items` bagi `CheckBoxes` itu dalam `.nml` halaman tetapan. Bahagian baharu juga ditambah kepada `SECTIONS` dan
dianotasi pada `Settings`.

Mengubah dan menyimpan, seperti yang dilakukan oleh OK dalam kotak dialog tetapan:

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

`save(section=...)` membaca semula fail dan hanya menggantikan bahagian itu, jadi suntingan tangan di tempat lain
kekal. Daripada tetingkap yang kerap menyimpan, gunakan `navigator.settings.save_or_say(section, app)`, yang
melaporkan kegagalan sekali sahaja.

## Pemacu dan `Location`

Fail mungkin berada pada cakera, pada pelayan, dalam arkib atau dalam memori. Sebuah
[`Location`](../../reference/navigator/lib/drives/location.md#location) menyatakan di mana;
[pemacu](../../reference/navigator/lib/drives/base.md#drive) yang ditemui oleh `drive_of()` untuknya membaca dan
menulis di sana. Kod yang bertujuan berfungsi pada mana-mana pemacu menerima `Location` dan tidak pernah memanggil
`open()` atau `os.*` padanya.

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

Pemacu mengisytiharkan apa yang boleh dilakukannya; tanya dahulu sebelum menawarkan sesuatu arahan:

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

## Melakukan operasi fail

Dua peraturan terpakai bagi apa sahaja yang mengubah fail:

- **Di luar gelung.** Kerja dijalankan pada thread melalui
  [`run_with_progress()`](../../reference/navigator/lib/system/progress.md#run_with_progress), yang menunjukkan kotak
  kemajuan hanya jika ia mengambil masa lama. Thread dan gelung berkongsi sebuah
  [`Job`](../../reference/navigator/lib/system/job.md#job): medan biasa dan bendera henti, tidak pernah widget atau
  keadaan reaktif.
- **Melalui cangkuk `file.*`.** Tanya `before` (pemalam boleh menolak) dan beritahu `after`, atau pemalam pengawal
  akan terlepas. Cangkuk diisytiharkan dalam `navigator/lib/plugins/hooks.py`.

Kaedah Manager yang dimulakan (spawn) oleh pengendali, memangkas fail yang dipilih:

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

Operasi yang mempunyai cangkuknya sendiri (salin, padam, mkdir, namakan semula...) menggunakan
`HOOKS.before(name, **payload)` dan `HOOKS.fire(name, **payload)` secara terus, seperti F7:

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

Pekerja yang perlu bertanya daripada threadnya menggunakan `navigator.lib.plugins.hooks.asker(job, origin)`, yang
menyampaikan soalan itu kepada gelung melalui job. Tugas salin dan padam yang berjalan lama ialah contoh yang lebih
lengkap: `navigator/lib/file_ops/filecopy.py` dan `fileerase.py`.

## Model dan pangkalan data

Jadual Navigator ialah dokumen model di bawah `navigator/models/`, satu direktori bagi setiap satu, dibina seperti
mana-mana komponen:

```nml
from navkit.database import Model

#: Something Navigator has done once in this database and must not do again.
Marker(Model):
    table: "markers"
    #: What was done, in words.
    field name: str
    unique by_name: name
```

Gunakannya melalui kelas; pangkalan data dibuka dalam `main()`, dan setiap ujian mendapat satu `:memory:` yang
kosong.

```python
from navigator.models.marker import Marker

if not Marker.where(name="bookmarks seeded").exists():
    seed()
    Marker.create(name="bookmarks seeded")
```

Pertanyaan adalah pantas tetapi masih merupakan akses cakera: daripada pengendali, pastikan ia sedikit, dan lakukan
kerja pukal pada thread. [Pangkalan data](12-database.md) merangkumi model, pertanyaan dan migrasi.
