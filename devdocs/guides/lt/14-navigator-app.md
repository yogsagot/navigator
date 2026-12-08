<!-- source: c908dedc028d -->
# Navigator iš vidaus

Failų tvarkytuvė yra navkit programa, kurios šakninis valdiklis yra navml komponentas. Šis puslapis parodo, kur kas yra,
ir žingsnis po žingsnio aprašo dažniausiai daromus pakeitimus: komandą, nustatymą, failų operaciją.

## Kur kas yra

| Kelias | Kas |
|---|---|
| `navigator/__main__.py` | `main()`, komandų eilutė ir [`Navigator`](../../reference/navigator/__main__.md#navigator), pati programa |
| `navigator/widgets/shell/shell/` | [`Shell`](../../reference/navigator/widgets/shell/shell/shell.md#shell), šakninis valdiklis: konsolė, darbalaukis, meniu juosta, komandų eilutė, klavišų juosta |
| `navigator/widgets/manager/manager/` | [`Manager`](../../reference/navigator/widgets/manager/manager/manager.md#manager), dviejų skydelių langas, pagal funkcijas suskaidytas į priemaišas |
| `navigator/widgets/manager/panel/` | [`Panel`](../../reference/navigator/widgets/manager/panel/panel.md#panel), vienas failų sąrašas |
| `navigator/commands.py`, `navigator/widgets/*/commands.py` | komandos, sugrupuotos kartu su jas apdorojančiais valdikliais |
| `navigator/settings.py` | [`SETTINGS`](../../reference/navigator/settings.md), kiekvienas `navigator.ini` skyrius |
| `navigator/lib/` | modeliai: diskai, failų operacijos, peržiūra, redaktorius, konfigūracija |
| `navigator/models/` | duomenų bazės lentelės, po vieną modelio dokumentą kiekvienai |

**Niekada neimportuokite valdiklio iš `navigator.__main__`.** Tas modulis jau įkeltas kaip `__main__`, o importuojant
jį pagal pavadinimą sukuriama antra kiekvienos klasės kopija. Kiekvieną valdiklį importuokite iš jo paties modulio:

```python
from navigator.widgets.manager.manager import Manager
from navigator.widgets.manager.panel.panel import Panel
from navigator.widgets.shell.shell import Shell
```

## Paleidimas

`main()` atlieka viską, kas liečia diską, šia tvarka, tada sukuria programą ir ją paleidžia:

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

`Navigator.__init__` disko neliečia, todėl testas gali jį sukurti tiesiogiai. Jis sukuria `Shell`, kuris sukuria meniu
juostą, darbalaukį ir pirmąjį `Manager`. Tada [`Navigator.on_start()`](../../reference/navigator/__main__.md#navigatoron_start)
atkuria išsaugotą darbalaukį, paleidžia laikmačius ir paskiausiai, jų nelaukdamas, paleidžia papildinius.

Iš programos pagrindiniai objektai pasiekiami per vieną atributą:

```python
app.shell                  # the Shell (also app.root)
app.shell.desktop          # the windows
app.shell.menu.file        # a menu of the bar, by its id
app.manager                # the first file manager
app.manager.active_panel   # and .passive_panel, .left, .right
```

## Skydeliai

Skydelis rodo vieną katalogą. Jo vieta yra [`Panel.location`](../../reference/navigator/widgets/manager/panel/panel.md#panellocation),
`Location`, kuri veikia bet kuriame diske; `Panel.path` yra tas pats kaip vietinis `Path` ir bet kuriame kitame diske
iškelia išimtį.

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

Sąrašas skaitomas gijoje. Kodas, kuris perkelia skydelį ir tada skaito `items`, turi palaukti, kol skaitymas baigsis
(testuose -- [`LISTED`](16-testing.md#darbo-gijoje-laukimas)).

## Komandos

Komanda yra maža klasė, `Event` poklasis, pavadinta pagal DN `cm*` komandą, jei tokia buvo. Joje nėra kodo; apdorojimo
funkcija yra `on_*` metodas, pavadintas pagal ją snake case stiliumi, tame valdiklyje, kuris į ją atsako.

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

Klavišas, meniu punktas, klavišų juosta ir komandų paletė komandą išsiunčia iš fokusą turinčio valdiklio; ją vykdo
artimiausias valdiklis, turintis apdorojimo funkciją. Komanda, kurios niekas neapdoroja, rodoma pilkai. Mechanizmas
aprašytas puslapyje [Įvykiai, komandos ir klavišai](05-events-commands-keys.md).

## Komandos pridėjimas nuo pradžios iki galo

Pavyzdys prie failų tvarkytuvės prideda *Skydelis > Žymėjimo dydis* su `Alt+Z`.

**1. Komanda**, faile `navigator/widgets/manager/commands.py` (ir jo `__all__`):

```python
class ShowSelectionSize(Command):
    """Panel > Selection size: how many bytes the selection holds."""

    title = "Size"
```

**2. Apdorojimo funkcija.** Priemaišos metodas pradeda darbą ir iškart grįžta; apdorojimo funkcija niekada nelaukia
dialogo lango.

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

Vienos eilutės komanda gali būti ir žymėjimo skyriuje `commands:`, kaip dauguma `manager.nml` komandų:
`ShowSelectionSize: root.spawn(root.show_selection_size(root.active_panel))`.

**3. Kada ji gali būti vykdoma.** `refusal()` grąžina priežastį, kodėl ne, arba `""`; meniu punktas tą priežastį rodo
kaip patarimą.

```python
def refusal(self, command: Any) -> str:
    panel = self.active_panel
    if isinstance(command, ShowSelectionSize) and not self.selection(panel):
        return tr("No file is tagged or at the cursor")
    ...
```

**4. Klavišas ir meniu punktas**, faile `manager.nml`: eilutė skyriuje `keys:` ir punktas meniu *Skydelis*.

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

Punktas rodo klavišą, kurį priskiria lentelė; `key='Alt-Z'` reikalingas tik komandai, kurios nepriskiria jokia
lentelė. Visos programos komanda dedama į `Navigator.keys` ir `main_menu.nml`.

**5. Sugeneruokite iš naujo ir patikrinkite:**

```sh
./venv/bin/python -m navml build navkit navml navigator   # the generated halves of manager.nml
./venv/bin/python tools/keymap_default.py                  # keybindings_default.ini gains show_selection_size
./venv/bin/python tools/i18n.py extract lv                 # new captions into a catalogue (each language)
./venv/bin/python -m pytest tests/test_keybindings.py tests/test_nml_build.py
```

Komandos eilutė faile `keybindings.ini` yra jos klasės pavadinimas snake case stiliumi, todėl pervadinus klasę
pervadinamas ir naudotojo klavišų priskyrimas.

## Nustatymai

Kiekvienas nustatymas yra bendro `SETTINGS` [`Section`](../../reference/navigator/settings.md#section) laukas. Reikšmė
yra reaktyvioji: kodas, kuris ją skaito efekte ar susiejime, seka jos pakeitimą.

```python
from navigator.settings import SETTINGS

if SETTINGS.file_manager.beep_after_copy:
    app.bell()
```

Žymėjime susiekite su ja: `visible: SETTINGS.editor.show_options`.

**Naujo pridėjimas** reiškia [`Setting`](../../reference/navigator/settings.md#setting) skyriuje kartu su kodu, kuris
jį skaito. Numatytosios reikšmės tipas nulemia, kaip analizuojamas failo tekstas; `doc` yra komentaras faile ir
patarimas nustatymų puslapyje.

```python
class FMSetupData(Section):
    name = "file_manager"
    ...
    confirm_symlinks: bool = Setting(False, doc="F5 asks before copying a symbolic link")
    sort_folders: str = Setting("first", choices=("first", "mixed"), doc="Where directories are listed")
```

Tada žymimajam langeliui reikia jo pavadinimo puslapio grupės rinkinio (`BEHAVIOR`, `DISPLAY`) gale ir užrašo to
`CheckBoxes` `items` gale nustatymų puslapio `.nml`. Naujas skyrius dar pridedamas į `SECTIONS` ir anotuojamas klasėje
`Settings`.

Keitimas ir išsaugojimas, kaip tai daro nustatymų dialogo mygtukas *OK*:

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

`save(section=...)` iš naujo perskaito failą ir pakeičia tik tą skyrių, todėl rankiniai pakeitimai kitur išlieka. Iš
lango, kuris išsaugo dažnai, naudokite `navigator.settings.save_or_say(section, app)`, kuris apie nesėkmę praneša vieną
kartą.

## Diskai ir `Location`

Failai gali būti diske, serveryje, archyve ar atmintyje. [`Location`](../../reference/navigator/lib/drives/location.md#location)
nurodo kur; ten skaito ir rašo [diskas](../../reference/navigator/lib/drives/base.md#drive), kurį jai randa
`drive_of()`. Kodas, skirtas veikti bet kuriame diske, priima `Location` ir niekada nekviečia jai `open()` ar `os.*`.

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

Diskas deklaruoja, ką gali; prieš siūlydami komandą, paklauskite:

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

## Failų operacijos atlikimas

Viskam, kas keičia failus, galioja dvi taisyklės:

- **Ne įvykių cikle.** Darbas vyksta gijoje per [`run_with_progress()`](../../reference/navigator/lib/system/progress.md#run_with_progress),
  kuri eigos langą rodo tik tada, jei darbas užtrunka. Gija ir ciklas dalijasi
  [`Job`](../../reference/navigator/lib/system/job.md#job): paprastais laukais ir sustabdymo vėliavėle, niekada
  valdikliu ar reaktyviąja būsena.
- **Per `file.*` kabliukus.** Paklauskite `before` (papildinys gali atsisakyti) ir praneškite `after`, kitaip apsauginis
  papildinys apeinamas. Kabliukai deklaruoti faile `navigator/lib/plugins/hooks.py`.

`Manager` metodas, kurį paleidžia apdorojimo funkcija, sutrumpinantis pažymėtus failus:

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

Operacija su savo kabliuku (kopijavimas, šalinimas, mkdir, pervadinimas...) tiesiogiai naudoja
`HOOKS.before(name, **payload)` ir `HOOKS.fire(name, **payload)`, kaip tai daro F7:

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

Darbininkas, kuriam reikia paklausti iš savo gijos, naudoja `navigator.lib.plugins.hooks.asker(job, origin)`, kuris
klausimą perduoda ciklui per užduotį. Ilgai trunkančios kopijavimo ir šalinimo užduotys yra išsamesni pavyzdžiai:
`navigator/lib/file_ops/filecopy.py` ir `fileerase.py`.

## Modeliai ir duomenų bazė

Navigator lentelės yra modelių dokumentai kataloge `navigator/models/`, kiekvienas savo kataloge, sukurti kaip bet
kuris komponentas:

```nml
from navkit.database import Model

#: Something Navigator has done once in this database and must not do again.
Marker(Model):
    table: "markers"
    #: What was done, in words.
    field name: str
    unique by_name: name
```

Naudokite juos per klasę; duomenų bazė atveriama `main()`, o kiekvienas testas gauna tuščią `:memory:` duomenų bazę.

```python
from navigator.models.marker import Marker

if not Marker.where(name="bookmarks seeded").exists():
    seed()
    Marker.create(name="bookmarks seeded")
```

Užklausos greitos, bet tai vis tiek kreipimasis į diską: iš apdorojimo funkcijos jų darykite nedaug, o masinį darbą
atlikite gijoje. [Duomenų bazė](12-database.md) aprašo modelius, užklausas ir migraciją.
