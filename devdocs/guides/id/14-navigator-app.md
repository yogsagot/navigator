<!-- source: c908dedc028d -->
# Di dalam Navigator

Pengelola berkas adalah aplikasi navkit yang widget akarnya berupa komponen navml. Halaman ini memetakan letak
segala sesuatu dan menelusuri perubahan yang paling sering dibuat: sebuah perintah, sebuah pengaturan, sebuah operasi
berkas.

## Letak segala sesuatu

| Path | Isi |
|---|---|
| `navigator/__main__.py` | `main()`, baris perintah, dan [`Navigator`](../../reference/navigator/__main__.md#navigator), aplikasinya |
| `navigator/widgets/shell/shell/` | [`Shell`](../../reference/navigator/widgets/shell/shell/shell.md#shell), widget akar: konsol, desktop, bilah menu, baris perintah, bilah tombol |
| `navigator/widgets/manager/manager/` | [`Manager`](../../reference/navigator/widgets/manager/manager/manager.md#manager), jendela dua panel, dipecah menjadi mixin per fitur |
| `navigator/widgets/manager/panel/` | [`Panel`](../../reference/navigator/widgets/manager/panel/panel.md#panel), satu daftar berkas |
| `navigator/commands.py`, `navigator/widgets/*/commands.py` | perintah-perintah, dikelompokkan bersama widget yang menanganinya |
| `navigator/settings.py` | [`SETTINGS`](../../reference/navigator/settings.md), setiap bagian `navigator.ini` |
| `navigator/lib/` | model-model: drive, operasi berkas, penampil, penyunting, konfigurasi |
| `navigator/models/` | tabel basis data, masing-masing satu dokumen model |

**Jangan pernah mengimpor widget dari `navigator.__main__`.** Modul itu sudah dimuat sebagai `__main__`, dan
mengimpornya berdasarkan nama membangun salinan kedua dari setiap kelas. Impor setiap widget dari modulnya sendiri:

```python
from navigator.widgets.manager.manager import Manager
from navigator.widgets.manager.panel.panel import Panel
from navigator.widgets.shell.shell import Shell
```

## Saat memulai

`main()` melakukan semua yang menyentuh disk, dengan urutan ini, lalu membangun aplikasi dan menjalankannya:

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

`Navigator.__init__` tidak menyentuh disk, itulah sebabnya sebuah tes dapat membangunnya secara langsung. Ia membuat
`Shell`, yang membuat bilah menu, desktop, dan `Manager` pertama.
[`Navigator.on_start()`](../../reference/navigator/__main__.md#navigatoron_start) kemudian memulihkan desktop yang
tersimpan, menjalankan timer, dan memulai plugin paling akhir, tanpa menunggunya.

Dari aplikasi, objek-objek utama hanya berjarak satu atribut:

```python
app.shell                  # the Shell (also app.root)
app.shell.desktop          # the windows
app.shell.menu.file        # a menu of the bar, by its id
app.manager                # the first file manager
app.manager.active_panel   # and .passive_panel, .left, .right
```

## Panel

Sebuah panel menampilkan satu direktori. Tempatnya adalah
[`Panel.location`](../../reference/navigator/widgets/manager/panel/panel.md#panellocation), sebuah `Location`, yang
berlaku untuk drive apa pun; `Panel.path` adalah hal yang sama sebagai `Path` lokal dan memunculkan eksepsi pada drive
lain.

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

Daftar berkas dibaca pada sebuah thread. Kode yang memindahkan panel lalu membaca `items` harus menunggu pembacaan itu
(dalam tes, [`LISTED`](16-testing.md#menunggu-pekerjaan-pada-thread)).

## Perintah

Perintah adalah kelas kecil, subkelas `Event`, dinamai menurut perintah `cm*` DN jika ada. Perintah tidak membawa
kode; handler-nya adalah metode `on_*` yang dinamai menurut perintah itu dalam snake case, pada widget yang
menjawabnya.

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

Tombol, butir menu, bilah tombol, dan palet perintah semuanya memancarkan perintah dari widget yang memegang fokus;
widget terdekat yang memiliki handler menjalankannya. Perintah yang tidak ditangani siapa pun ditampilkan kelabu. Lihat
[Peristiwa, perintah, dan tombol](05-events-commands-keys.md) untuk mekanismenya.

## Menambahkan perintah, dari awal sampai akhir

Contoh ini menambahkan *Panel > Ukuran pilihan* pada Alt+Z ke pengelola berkas.

**1. Perintahnya**, dalam `navigator/widgets/manager/commands.py` (dan `__all__`-nya):

```python
class ShowSelectionSize(Command):
    """Panel > Selection size: how many bytes the selection holds."""

    title = "Size"
```

**2. Handler-nya.** Sebuah metode mixin memulai pekerjaan dan segera kembali; handler tidak pernah menunggu (await)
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

Perintah satu baris dapat ditaruh di bagian `commands:` markup sebagai gantinya, seperti kebanyakan perintah di
`manager.nml`: `ShowSelectionSize: root.spawn(root.show_selection_size(root.active_panel))`.

**3. Kapan perintah boleh dijalankan.** `refusal()` mengembalikan alasan penolakan, atau `""`; butir menu menampilkan
alasan itu sebagai tooltip-nya.

```python
def refusal(self, command: Any) -> str:
    panel = self.active_panel
    if isinstance(command, ShowSelectionSize) and not self.selection(panel):
        return tr("No file is tagged or at the cursor")
    ...
```

**4. Tombol dan butir menu**, dalam `manager.nml`: satu baris di `keys:` dan satu entri di menu Panel.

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

Butir menu menampilkan tombol yang diikat oleh tabel; `key='Alt-Z'` hanya untuk perintah yang tidak diikat tabel mana
pun. Perintah untuk seluruh aplikasi ditaruh di `Navigator.keys` dan `main_menu.nml` sebagai gantinya.

**5. Bangkitkan ulang dan periksa:**

```sh
./venv/bin/python -m navml build navkit navml navigator   # the generated halves of manager.nml
./venv/bin/python tools/keymap_default.py                  # keybindings_default.ini gains show_selection_size
./venv/bin/python tools/i18n.py extract lv                 # new captions into a catalogue (each language)
./venv/bin/python -m pytest tests/test_keybindings.py tests/test_nml_build.py
```

Baris perintah itu dalam `keybindings.ini` adalah nama kelasnya dalam snake case, jadi mengganti nama kelas juga
mengganti nama tombol pintas milik pengguna.

## Pengaturan

Setiap pengaturan adalah sebuah field dari [`Section`](../../reference/navigator/settings.md#section) pada `SETTINGS`
bersama. Nilainya reaktif: kode yang membacanya di dalam efek atau binding mengikuti perubahannya.

```python
from navigator.settings import SETTINGS

if SETTINGS.file_manager.beep_after_copy:
    app.bell()
```

Dalam markup, ikat padanya: `visible: SETTINGS.editor.show_options`.

**Menambahkan pengaturan** berarti sebuah [`Setting`](../../reference/navigator/settings.md#setting) pada bagian itu,
beserta kode yang membacanya. Tipe nilai bawaannya menentukan cara teks dalam berkas diurai; `doc` adalah komentar
dalam berkas dan tooltip pada halaman pengaturan.

```python
class FMSetupData(Section):
    name = "file_manager"
    ...
    confirm_symlinks: bool = Setting(False, doc="F5 asks before copying a symbolic link")
    sort_folders: str = Setting("first", choices=("first", "mixed"), doc="Where directories are listed")
```

Kotak centang kemudian memerlukan namanya di akhir tuple kelompok halaman itu (`BEHAVIOR`, `DISPLAY`) dan sebuah
keterangan di akhir `items` milik `CheckBoxes` tersebut dalam `.nml` halaman pengaturan. Bagian baru juga ditambahkan
ke `SECTIONS` dan dianotasikan pada `Settings`.

Mengubah dan menyimpan, seperti yang dilakukan tombol OK pada kotak dialog pengaturan:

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

`save(section=...)` membaca ulang berkas dan hanya mengganti bagian itu, sehingga suntingan tangan di tempat lain
tetap utuh. Dari jendela yang sering menyimpan, gunakan `navigator.settings.save_or_say(section, app)`, yang
melaporkan kegagalan satu kali.

## Drive dan `Location`

Berkas bisa berada di disk, di server, di dalam arsip, atau di memori. Sebuah
[`Location`](../../reference/navigator/lib/drives/location.md#location) menyatakan di mana; [drive](../../reference/navigator/lib/drives/base.md#drive)
yang ditemukan `drive_of()` untuknya membaca dan menulis di sana. Kode yang dimaksudkan untuk bekerja pada drive apa
pun menerima `Location` dan tidak pernah memanggil `open()` atau `os.*` padanya.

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

Sebuah drive menyatakan apa yang dapat dilakukannya; tanyakan dulu sebelum menawarkan sebuah perintah:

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

## Melakukan operasi berkas

Dua aturan berlaku untuk apa pun yang mengubah berkas:

- **Di luar loop.** Pekerjaan berjalan pada thread melalui [`run_with_progress()`](../../reference/navigator/lib/system/progress.md#run_with_progress),
  yang menampilkan kotak kemajuan hanya jika pekerjaannya lama. Thread dan loop berbagi sebuah
  [`Job`](../../reference/navigator/lib/system/job.md#job): field biasa dan sebuah flag berhenti, tidak pernah widget
  atau state reaktif.
- **Melalui hook `file.*`.** Tanyakan `before` (sebuah plugin boleh menolak) dan beri tahu `after`, atau plugin
  penjaga akan terlewati. Hook-hook itu dideklarasikan dalam `navigator/lib/plugins/hooks.py`.

Sebuah metode Manager yang dijalankan (spawn) oleh handler, mengosongkan isi berkas-berkas yang dipilih:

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

Operasi yang memiliki hook sendiri (salin, hapus, mkdir, ganti nama...) memakai `HOOKS.before(name, **payload)` dan
`HOOKS.fire(name, **payload)` secara langsung, seperti yang dilakukan F7:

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

Pekerja yang harus bertanya dari thread-nya memakai `navigator.lib.plugins.hooks.asker(job, origin)`, yang
menyampaikan pertanyaan ke loop melalui job itu. Job salin dan hapus yang berjalan lama adalah contoh yang lebih
lengkap: `navigator/lib/file_ops/filecopy.py` dan `fileerase.py`.

## Model dan basis data

Tabel-tabel Navigator adalah dokumen model di bawah `navigator/models/`, masing-masing satu direktori, dibangun seperti
komponen mana pun:

```nml
from navkit.database import Model

#: Something Navigator has done once in this database and must not do again.
Marker(Model):
    table: "markers"
    #: What was done, in words.
    field name: str
    unique by_name: name
```

Gunakan melalui kelasnya; basis data dibuka di `main()`, dan setiap tes mendapat basis data `:memory:` yang kosong.

```python
from navigator.models.marker import Marker

if not Marker.where(name="bookmarks seeded").exists():
    seed()
    Marker.create(name="bookmarks seeded")
```

Kueri itu cepat, tetapi tetap merupakan akses disk: dari sebuah handler, jaga agar jumlahnya sedikit, dan lakukan
pekerjaan massal pada thread. [Basis data](12-database.md) membahas model, kueri, dan migrasi.
