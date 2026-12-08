<!-- source: c908dedc028d -->
# Navigator'ın içi

Dosya yöneticisi, kök widget'ı bir navml bileşeni olan bir navkit uygulamasıdır. Bu sayfa neyin nerede olduğunu
gösterir ve en sık yapılan değişiklikleri adım adım anlatır: bir komut, bir ayar, bir dosya işlemi.

## Ne nerede

| Yol | Ne |
|---|---|
| `navigator/__main__.py` | `main()`, komut satırı ve uygulamanın kendisi olan [`Navigator`](../../reference/navigator/__main__.md#navigator) |
| `navigator/widgets/shell/shell/` | Kök widget [`Shell`](../../reference/navigator/widgets/shell/shell/shell.md#shell): konsol, masaüstü, menü çubuğu, komut satırı, tuş çubuğu |
| `navigator/widgets/manager/manager/` | İki panelli pencere [`Manager`](../../reference/navigator/widgets/manager/manager/manager.md#manager), özelliklere göre mixin'lere bölünmüş |
| `navigator/widgets/manager/panel/` | Tek bir dosya listesi olan [`Panel`](../../reference/navigator/widgets/manager/panel/panel.md#panel) |
| `navigator/commands.py`, `navigator/widgets/*/commands.py` | Komutlar, onları işleyen widget'larla birlikte gruplanmış |
| `navigator/settings.py` | `navigator.ini`'nin her bölümü olan [`SETTINGS`](../../reference/navigator/settings.md) |
| `navigator/lib/` | Modeller: sürücüler, dosya işlemleri, görüntüleyici, düzenleyici, yapılandırma |
| `navigator/models/` | Veritabanı tabloları, her biri bir model belgesi |

**Bir widget'ı asla `navigator.__main__`'den içe aktarmayın.** O modül zaten `__main__` olarak yüklüdür ve onu adıyla
içe aktarmak her sınıfın ikinci bir kopyasını oluşturur. Her widget'ı kendi modülünden içe aktarın:

```python
from navigator.widgets.manager.manager import Manager
from navigator.widgets.manager.panel.panel import Panel
from navigator.widgets.shell.shell import Shell
```

## Başlangıç

`main()` diske dokunan her şeyi bu sırayla yapar, ardından uygulamayı oluşturup çalıştırır:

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

`Navigator.__init__` diske dokunmaz; bir testin onu doğrudan oluşturabilmesinin nedeni budur. `Shell`'i oluşturur, o
da menü çubuğunu, masaüstünü ve ilk `Manager`'ı oluşturur. Ardından
[`Navigator.on_start()`](../../reference/navigator/__main__.md#navigatoron_start) kaydedilmiş bir masaüstünü geri
yükler, zamanlayıcıları başlatır ve en son eklentileri, onları beklemeden başlatır.

Uygulamadan ana nesneler bir öznitelik uzaklıktadır:

```python
app.shell                  # the Shell (also app.root)
app.shell.desktop          # the windows
app.shell.menu.file        # a menu of the bar, by its id
app.manager                # the first file manager
app.manager.active_panel   # and .passive_panel, .left, .right
```

## Paneller

Bir panel tek bir dizini gösterir. Yeri, her sürücüde çalışan bir `Location` olan
[`Panel.location`](../../reference/navigator/widgets/manager/panel/panel.md#panellocation)'dır; `Panel.path` yerel bir
`Path` olarak aynı şeydir ve başka herhangi bir sürücüde istisna fırlatır.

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

Liste bir iş parçacığında okunur. Bir paneli taşıyıp ardından `items`'ı okuyan kod, okumanın bitmesini beklemelidir
(testlerde [`LISTED`](16-testing.md#bir-iş-parçacığındaki-işi-beklemek)).

## Komutlar

Komut küçük bir sınıftır, bir `Event` alt sınıfıdır ve varsa DN'in `cm*` komutunun adını taşır. Kod içermez; işleyici,
onu yanıtlayan widget üzerinde, adının snake case biçimini taşıyan bir `on_*` metodudur.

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

Bir tuş, bir menü öğesi, tuş çubuğu ve komut paleti, komutu odaktaki widget'tan yayar; işleyicisi olan en yakın widget
onu çalıştırır. Kimsenin işlemediği bir komut gri görünür. Mekanizma için
[Olaylar, komutlar ve tuşlar](05-events-commands-keys.md) sayfasına bakın.

## Baştan sona bir komut eklemek

Örnek, dosya yöneticisine `Alt+Z` tuşunda *Panel > Seçimin boyutu* ekler.

**1. Komut**, `navigator/widgets/manager/commands.py` içinde (ve onun `__all__` listesinde):

```python
class ShowSelectionSize(Command):
    """Panel > Selection size: how many bytes the selection holds."""

    title = "Size"
```

**2. İşleyici.** Bir mixin metodu işi başlatır ve hemen döner; bir işleyici asla bir iletişim kutusunu beklemez.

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

Tek satırlık bir iş bunun yerine, `manager.nml`'dekilerin çoğu gibi, işaretlemenin `commands:` bölümüne de konabilir:
`ShowSelectionSize: root.spawn(root.show_selection_size(root.active_panel))`.

**3. Ne zaman çalışabileceği.** `refusal()` nedenini ya da `""` döndürür; bir menü öğesi bu nedeni ipucu olarak
gösterir.

```python
def refusal(self, command: Any) -> str:
    panel = self.active_panel
    if isinstance(command, ShowSelectionSize) and not self.selection(panel):
        return tr("No file is tagged or at the cursor")
    ...
```

**4. Tuş ve menü öğesi**, `manager.nml` içinde: `keys:` içinde bir satır ve *Panel* menüsünde bir öğe.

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

Öğe, tablonun atadığı tuşu gösterir; `key='Alt-Z'` yalnızca hiçbir tablonun atamadığı bir komut içindir. Uygulamanın
tamamı için bir komut bunun yerine `Navigator.keys` ve `main_menu.nml` içine girer.

**5. Yeniden üretin ve denetleyin:**

```sh
./venv/bin/python -m navml build navkit navml navigator   # the generated halves of manager.nml
./venv/bin/python tools/keymap_default.py                  # keybindings_default.ini gains show_selection_size
./venv/bin/python tools/i18n.py extract lv                 # new captions into a catalogue (each language)
./venv/bin/python -m pytest tests/test_keybindings.py tests/test_nml_build.py
```

Komutun `keybindings.ini`'deki satırı, sınıf adının snake case biçimidir; bu yüzden sınıfı yeniden adlandırmak
kullanıcının tuş atamasını da yeniden adlandırır.

## Ayarlar

Her ayar, paylaşılan `SETTINGS` üzerindeki bir [`Section`](../../reference/navigator/settings.md#section)'ın bir
alanıdır. Değer reaktiftir: onu bir efektte ya da bir bağlamada okuyan kod değişikliği izler.

```python
from navigator.settings import SETTINGS

if SETTINGS.file_manager.beep_after_copy:
    app.bell()
```

İşaretlemede ona bağlayın: `visible: SETTINGS.editor.show_options`.

**Yeni bir ayar eklemek**, bölüme onu okuyan kodla birlikte bir [`Setting`](../../reference/navigator/settings.md#setting)
eklemek demektir. Dosyanın metninin nasıl ayrıştırılacağına varsayılan değerin türü karar verir; `doc`, dosyadaki
açıklama ve ayar sayfasındaki ipucudur.

```python
class FMSetupData(Section):
    name = "file_manager"
    ...
    confirm_symlinks: bool = Setting(False, doc="F5 asks before copying a symbolic link")
    sort_folders: str = Setting("first", choices=("first", "mixed"), doc="Where directories are listed")
```

Bir onay kutusu bunun üzerine, adının sayfanın grup demetinin (`BEHAVIOR`, `DISPLAY`) sonunda ve ayar sayfasının
`.nml` dosyasındaki o `CheckBoxes`'ın `items` listesinin sonunda bir başlığa ihtiyaç duyar. Yeni bir bölüm ayrıca
`SECTIONS`'a eklenir ve `Settings` üzerinde tür açıklamasıyla belirtilir.

Bir ayar iletişim kutusunun *Tamam* düğmesinin yaptığı gibi değiştirmek ve kaydetmek:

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

`save(section=...)` dosyayı yeniden okur ve yalnızca o bölümü değiştirir; böylece başka yerlerdeki elle yapılmış
düzenlemeler korunur. Sık kaydeden bir pencereden, bir hatayı bir kez bildiren `navigator.settings.save_or_say(section, app)`
kullanın.

## Sürücüler ve `Location`

Dosyalar diskte, bir sunucuda, bir arşivin içinde ya da bellekte olabilir. Bir
[`Location`](../../reference/navigator/lib/drives/location.md#location) nerede olduğunu söyler; `drive_of()`'un onun
için bulduğu [sürücü](../../reference/navigator/lib/drives/base.md#drive) orada okur ve yazar. Her sürücüde çalışması
amaçlanan kod bir `Location` alır ve onun üzerinde asla `open()` ya da `os.*` çağırmaz.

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

Bir sürücü ne yapabildiğini bildirir; bir komut sunmadan önce sorun:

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

## Bir dosya işlemi yapmak

Dosyaları değiştiren her şey için iki kural geçerlidir:

- **Döngünün dışında.** İş, [`run_with_progress()`](../../reference/navigator/lib/system/progress.md#run_with_progress)
  aracılığıyla bir iş parçacığında çalışır; bu, yalnızca uzun sürerse bir ilerleme kutusu gösterir. İş parçacığı ve
  döngü bir [`Job`](../../reference/navigator/lib/system/job.md#job) paylaşır: düz alanlar ve bir durdurma bayrağı,
  asla bir widget ya da reaktif durum değil.
- **`file.*` kancaları üzerinden.** `before` ile sorun (bir eklenti reddedebilir) ve `after` ile bildirin, yoksa bir
  koruma eklentisi atlanmış olur. Kancalar `navigator/lib/plugins/hooks.py` içinde bildirilir.

Bir işleyicinin başlattığı ve seçili dosyaları sıfır uzunluğa kesen bir `Manager` metodu:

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

Kendi kancası olan bir işlem (kopyalama, silme, mkdir, yeniden adlandırma...), F7'nin yaptığı gibi
`HOOKS.before(name, **payload)` ve `HOOKS.fire(name, **payload)`'ı doğrudan kullanır:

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

Kendi iş parçacığından soru sorması gereken bir işçi, soruyu iş aracılığıyla döngüye ileten
`navigator.lib.plugins.hooks.asker(job, origin)`'i kullanır. Daha kapsamlı örnekler uzun süren kopyalama ve silme
işleridir: `navigator/lib/file_ops/filecopy.py` ve `fileerase.py`.

## Modeller ve veritabanı

Navigator'ın tabloları `navigator/models/` altındaki model belgeleridir, her biri bir dizinde ve herhangi bir bileşen
gibi oluşturulur:

```nml
from navkit.database import Model

#: Something Navigator has done once in this database and must not do again.
Marker(Model):
    table: "markers"
    #: What was done, in words.
    field name: str
    unique by_name: name
```

Onları sınıf üzerinden kullanın; veritabanı `main()` içinde açılır ve her test boş bir `:memory:` veritabanı alır.

```python
from navigator.models.marker import Marker

if not Marker.where(name="bookmarks seeded").exists():
    seed()
    Marker.create(name="bookmarks seeded")
```

Sorgular hızlıdır ama yine de disk erişimidir: bir işleyiciden onları az tutun, toplu işleri bir iş parçacığında yapın.
[Veritabanı](12-database.md) modelleri, sorguları ve geçişi (migration) anlatır.
