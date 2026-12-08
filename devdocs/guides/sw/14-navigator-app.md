<!-- source: c908dedc028d -->
# Ndani ya Navigator

Kidhibiti cha faili ni programu (application) ya navkit ambayo wijeti yake ya mzizi ni kijenzi cha navml. Ukurasa huu
unaonyesha mahali vitu vilipo na unapitia mabadiliko yanayofanywa mara nyingi zaidi: amri, mpangilio, operesheni ya
faili.

## Mahali vitu vilipo

| Njia | Nini |
|---|---|
| `navigator/__main__.py` | `main()`, mstari wa amri, na [`Navigator`](../../reference/navigator/__main__.md#navigator), programu yenyewe |
| `navigator/widgets/shell/shell/` | [`Shell`](../../reference/navigator/widgets/shell/shell/shell.md#shell), wijeti ya mzizi: kiweko, eneo-kazi, upau wa menyu, mstari wa amri, upau wa vitufe |
| `navigator/widgets/manager/manager/` | [`Manager`](../../reference/navigator/widgets/manager/manager/manager.md#manager), dirisha la paneli mbili, lililogawanywa katika mixin kwa kipengele |
| `navigator/widgets/manager/panel/` | [`Panel`](../../reference/navigator/widgets/manager/panel/panel.md#panel), orodha moja ya faili |
| `navigator/commands.py`, `navigator/widgets/*/commands.py` | amri, zikiwa zimepangwa pamoja na wijeti zinazozishughulikia |
| `navigator/settings.py` | [`SETTINGS`](../../reference/navigator/settings.md), kila sehemu ya `navigator.ini` |
| `navigator/lib/` | modeli: diski, operesheni za faili, kitazamaji, kihariri, usanidi |
| `navigator/models/` | majedwali ya hifadhidata, hati moja ya modeli kwa kila jedwali |

**Usiingize (import) kamwe wijeti kutoka `navigator.__main__`.** Moduli hiyo tayari imepakiwa kama `__main__`, na
kuiingiza kwa jina lake hujenga nakala ya pili ya kila darasa. Ingiza kila wijeti kutoka moduli yake yenyewe:

```python
from navigator.widgets.manager.manager import Manager
from navigator.widgets.manager.panel.panel import Panel
from navigator.widgets.shell.shell import Shell
```

## Kuanza

`main()` hufanya kila kitu kinachogusa diski, kwa mpangilio huu, kisha hujenga programu na kuiendesha:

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

`Navigator.__init__` haigusi diski, ndiyo sababu jaribio linaweza kujenga moja moja kwa moja. Hutengeneza `Shell`,
ambayo hutengeneza upau wa menyu, eneo-kazi na `Manager` wa kwanza.
[`Navigator.on_start()`](../../reference/navigator/__main__.md#navigatoron_start) kisha hurejesha eneo-kazi
lililohifadhiwa, huanzisha vipima muda, na huanzisha programu-jalizi mwisho, bila kuzisubiri.

Kutoka kwa programu, vitu vikuu viko umbali wa atribuuti moja:

```python
app.shell                  # the Shell (also app.root)
app.shell.desktop          # the windows
app.shell.menu.file        # a menu of the bar, by its id
app.manager                # the first file manager
app.manager.active_panel   # and .passive_panel, .left, .right
```

## Paneli

Paneli huonyesha folda moja. Mahali pake ni
[`Panel.location`](../../reference/navigator/widgets/manager/panel/panel.md#panellocation), `Location`, ambayo
hufanya kazi kwa diski yoyote; `Panel.path` ni kitu kilekile kama `Path` ya ndani na hutupa hitilafu (exception) kwa
diski nyingine yoyote.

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

Orodha husomwa kwenye uzi (thread). Msimbo unaohamisha paneli kisha kusoma `items` lazima usubiri usomaji huo (katika
majaribio, [`LISTED`](16-testing.md#kusubiri-kazi-kwenye-uzi)).

## Amri

Amri ni darasa fupi, darasa dogo (subclass) la `Event`, lililopewa jina la amri ya `cm*` ya DN pale ilipokuwepo.
Halibebi msimbo; kishughulikiaji ni mbinu (method) ya `on_*` iliyopewa jina lake kwa snake case, kwenye wijeti
inayoijibu.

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

Kitufe, kipengee cha menyu, upau wa vitufe na paleti ya amri vyote hutoa amri kutoka kwa wijeti inayolengwa; wijeti
iliyo karibu zaidi yenye kishughulikiaji huiendesha. Amri isiyoshughulikiwa na yeyote huwa na rangi ya kijivu. Tazama
[Matukio, amri na vitufe](05-events-commands-keys.md) kwa utaratibu wenyewe.

## Kuongeza amri, kutoka mwanzo hadi mwisho

Mfano huu unaongeza *Paneli > Ukubwa wa uteuzi* kwenye Alt+Z katika kidhibiti cha faili.

**1. Amri**, katika `navigator/widgets/manager/commands.py` (na `__all__` yake):

```python
class ShowSelectionSize(Command):
    """Panel > Selection size: how many bytes the selection holds."""

    title = "Size"
```

**2. Kishughulikiaji.** Mbinu ya mixin huanzisha kazi na kurudi mara moja; kishughulikiaji hakisubiri (await) kamwe
kisanduku cha mazungumzo.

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

Amri ya mstari mmoja inaweza kuwekwa badala yake katika sehemu ya `commands:` ya markup, kama nyingi za
`manager.nml` zilivyo: `ShowSelectionSize: root.spawn(root.show_selection_size(root.active_panel))`.

**3. Lini inaweza kuendeshwa.** `refusal()` hurudisha sababu ya kutoweza, au `""`; kipengee cha menyu huonyesha
sababu hiyo kama kidokezo chake.

```python
def refusal(self, command: Any) -> str:
    panel = self.active_panel
    if isinstance(command, ShowSelectionSize) and not self.selection(panel):
        return tr("No file is tagged or at the cursor")
    ...
```

**4. Kitufe na kipengee cha menyu**, katika `manager.nml`: mstari katika `keys:` na kipengee katika menyu ya Paneli.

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

Kipengee huonyesha kitufe ambacho jedwali hukifunga; `key='Alt-Z'` ni kwa amri ambayo hakuna jedwali linaloifunga
tu. Amri ya programu nzima huwekwa katika `Navigator.keys` na `main_menu.nml` badala yake.

**5. Zalisha upya na kagua:**

```sh
./venv/bin/python -m navml build navkit navml navigator   # the generated halves of manager.nml
./venv/bin/python tools/keymap_default.py                  # keybindings_default.ini gains show_selection_size
./venv/bin/python tools/i18n.py extract lv                 # new captions into a catalogue (each language)
./venv/bin/python -m pytest tests/test_keybindings.py tests/test_nml_build.py
```

Mstari wa amri katika `keybindings.ini` ni jina la darasa lake kwa snake case, hivyo kubadilisha jina la darasa
hubadilisha njia ya mkato ya mtumiaji.

## Mipangilio

Kila mpangilio ni sehemu ya [`Section`](../../reference/navigator/settings.md#section) kwenye `SETTINGS` ya pamoja.
Thamani ni tendaji (reactive): msimbo unaoisoma katika athari (effect) au ufungaji (binding) hufuata mabadiliko.

```python
from navigator.settings import SETTINGS

if SETTINGS.file_manager.beep_after_copy:
    app.bell()
```

Katika markup, ifunge: `visible: SETTINGS.editor.show_options`.

**Kuongeza mmoja** kunamaanisha [`Setting`](../../reference/navigator/settings.md#setting) kwenye sehemu hiyo,
pamoja na msimbo unaousoma. Aina ya thamani chaguomsingi huamua jinsi maandishi ya faili yanavyochanganuliwa; `doc`
ni maoni katika faili na kidokezo kwenye ukurasa wa usanidi.

```python
class FMSetupData(Section):
    name = "file_manager"
    ...
    confirm_symlinks: bool = Setting(False, doc="F5 asks before copying a symbolic link")
    sort_folders: str = Setting("first", choices=("first", "mixed"), doc="Where directories are listed")
```

Kisanduku cha kuteua kisha kinahitaji jina lake mwishoni mwa tuple ya kundi la ukurasa (`BEHAVIOR`, `DISPLAY`) na
manukuu mwishoni mwa `items` za `CheckBoxes` hizo katika `.nml` ya ukurasa wa usanidi. Sehemu mpya pia huongezwa
kwenye `SECTIONS` na hupewa annotation kwenye `Settings`.

Kubadilisha na kuhifadhi, kama OK ya kisanduku cha usanidi inavyofanya:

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

`save(section=...)` husoma faili upya na hubadilisha sehemu hiyo tu, hivyo mabadiliko yaliyofanywa kwa mkono
kwingineko yanabaki. Kutoka kwa dirisha linalohifadhi mara kwa mara, tumia
`navigator.settings.save_or_say(section, app)`, ambayo huripoti kushindwa mara moja.

## Diski na `Location`

Faili zinaweza kuwa kwenye diski, kwenye seva, ndani ya jalada au kwenye kumbukumbu.
[`Location`](../../reference/navigator/lib/drives/location.md#location) husema wapi;
[diski](../../reference/navigator/lib/drives/base.md#drive) ambayo `drive_of()` huipata kwa ajili yake husoma na
kuandika hapo. Msimbo unaokusudiwa kufanya kazi kwenye diski yoyote huchukua `Location` na kamwe hauiti `open()` au
`os.*` juu yake.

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

Diski hutangaza inachoweza kufanya; uliza kabla ya kutoa amri:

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

## Kufanya operesheni ya faili

Kanuni mbili hushika kwa kitu chochote kinachobadilisha faili:

- **Nje ya kitanzi.** Kazi huendeshwa kwenye uzi kupitia
  [`run_with_progress()`](../../reference/navigator/lib/system/progress.md#run_with_progress), ambayo huonyesha
  kisanduku cha maendeleo ikiwa tu inachukua muda mrefu. Uzi na kitanzi hushiriki
  [`Job`](../../reference/navigator/lib/system/job.md#job): sehemu za kawaida na bendera ya kusimamisha, kamwe si
  wijeti au hali tendaji.
- **Kupitia hook za `file.*`.** Uliza `before` (programu-jalizi inaweza kukataa) na ujulishe `after`, la sivyo
  programu-jalizi ya ulinzi inarukwa. Hook zimetangazwa katika `navigator/lib/plugins/hooks.py`.

Mbinu ya Manager inayozinduliwa (spawn) na kishughulikiaji, ikikata faili zilizochaguliwa hadi ukubwa sifuri:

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

Operesheni yenye hook yake yenyewe (copy, erase, mkdir, rename...) hutumia `HOOKS.before(name, **payload)` na
`HOOKS.fire(name, **payload)` moja kwa moja, kama F7 inavyofanya:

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

Mfanyakazi (worker) anayehitaji kuuliza kutoka kwa uzi wake hutumia
`navigator.lib.plugins.hooks.asker(job, origin)`, ambayo hupeleka swali kwa kitanzi kupitia kazi (job) hiyo. Kazi
ndefu za kunakili na kufuta ndizo mifano kamili zaidi: `navigator/lib/file_ops/filecopy.py` na `fileerase.py`.

## Modeli na hifadhidata

Majedwali ya Navigator ni hati za modeli chini ya `navigator/models/`, folda moja kwa kila moja, zilizojengwa kama
kijenzi chochote:

```nml
from navkit.database import Model

#: Something Navigator has done once in this database and must not do again.
Marker(Model):
    table: "markers"
    #: What was done, in words.
    field name: str
    unique by_name: name
```

Zitumie kupitia darasa; hifadhidata hufunguliwa katika `main()`, na kila jaribio hupata moja tupu ya `:memory:`.

```python
from navigator.models.marker import Marker

if not Marker.where(name="bookmarks seeded").exists():
    seed()
    Marker.create(name="bookmarks seeded")
```

Maswali (queries) ni ya haraka lakini bado ni ufikiaji wa diski: kutoka kwa kishughulikiaji, yawe machache, na fanya
kazi kubwa kwenye uzi. [Hifadhidata](12-database.md) inashughulikia modeli, maswali na uhamishaji.
