<!-- source: c908dedc028d -->
# Navigator sisältä päin

Tiedostonhallinta on navkit-sovellus, jonka juuriwidget on navml-komponentti. Tämä sivu kertoo, missä mikin on, ja käy
läpi tavallisimmat muutokset: komennon, asetuksen ja tiedostotoiminnon.

## Missä mikin on

| Polku | Mitä |
|---|---|
| `navigator/__main__.py` | `main()`, komentorivi ja [`Navigator`](../../reference/navigator/__main__.md#navigator), sovellus |
| `navigator/widgets/shell/shell/` | [`Shell`](../../reference/navigator/widgets/shell/shell/shell.md#shell), juuriwidget: konsoli, työpöytä, valikkorivi, komentorivi, näppäinrivi |
| `navigator/widgets/manager/manager/` | [`Manager`](../../reference/navigator/widgets/manager/manager/manager.md#manager), kaksipaneelinen ikkuna, jaettu ominaisuuksittain mixin-luokkiin |
| `navigator/widgets/manager/panel/` | [`Panel`](../../reference/navigator/widgets/manager/panel/panel.md#panel), yksi tiedostoluettelo |
| `navigator/commands.py`, `navigator/widgets/*/commands.py` | komennot, ryhmiteltyinä niitä käsittelevien widgetien kanssa |
| `navigator/settings.py` | [`SETTINGS`](../../reference/navigator/settings.md), `navigator.ini`:n jokainen osio |
| `navigator/lib/` | mallit: asemat, tiedostotoiminnot, katselin, muokkain, määritykset |
| `navigator/models/` | tietokannan taulut, kukin omana mallidokumenttinaan |

**Älä koskaan tuo widgetiä moduulista `navigator.__main__`.** Moduuli on jo ladattu nimellä `__main__`, ja sen
tuominen nimeltä rakentaa toisen kopion jokaisesta luokasta. Tuo kukin widget sen omasta moduulista:

```python
from navigator.widgets.manager.manager import Manager
from navigator.widgets.manager.panel.panel import Panel
from navigator.widgets.shell.shell import Shell
```

## Käynnistys

`main()` tekee kaiken, mikä koskee levyyn, tässä järjestyksessä, ja rakentaa sitten sovelluksen ja ajaa sen:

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

`Navigator.__init__` ei koske levyyn, minkä vuoksi testi voi rakentaa sellaisen suoraan. Se luo `Shell`-widgetin, joka
luo valikkorivin, työpöydän ja ensimmäisen `Manager`-ikkunan. [`Navigator.on_start()`](../../reference/navigator/__main__.md#navigatoron_start)
palauttaa sitten tallennetun työpöydän, käynnistää ajastimet ja käynnistää viimeisenä laajennukset odottamatta niitä.

Sovelluksesta pääobjektit ovat yhden attribuutin päässä:

```python
app.shell                  # the Shell (also app.root)
app.shell.desktop          # the windows
app.shell.menu.file        # a menu of the bar, by its id
app.manager                # the first file manager
app.manager.active_panel   # and .passive_panel, .left, .right
```

## Paneelit

Paneeli näyttää yhden hakemiston. Sen paikka on [`Panel.location`](../../reference/navigator/widgets/manager/panel/panel.md#panellocation),
`Location`, joka toimii millä tahansa asemalla; `Panel.path` on sama paikallisena `Path`-oliona ja nostaa poikkeuksen
millä tahansa muulla asemalla.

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

Luettelo luetaan säikeessä. Koodin, joka siirtää paneelia ja lukee sitten `items`-arvon, on odotettava lukua (testeissä
[`LISTED`](16-testing.md#säikeessä-tehtävän-työn-odottaminen)).

## Komennot

Komento on pieni luokka, `Event`-aliluokka, joka on nimetty DN:n `cm*`-komennon mukaan, jos sellainen oli. Siinä ei ole
koodia; käsittelijä on sen mukaan snake case -muodossa nimetty `on_*`-metodi widgetissä, joka vastaa siihen.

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

Näppäin, valikon kohta, näppäinrivi ja komentopaletti lähettävät kaikki komennon kohdistetusta widgetistä; lähin
widget, jolla on käsittelijä, suorittaa sen. Komento, jota kukaan ei käsittele, näkyy harmaana. Mekanismi on kuvattu
sivulla [Tapahtumat, komennot ja näppäimet](05-events-commands-keys.md).

## Komennon lisääminen alusta loppuun

Esimerkki lisää tiedostonhallintaan valikon kohdan *Paneeli > Valinnan koko* näppäimelle Alt+Z.

**1. Komento**, tiedostossa `navigator/widgets/manager/commands.py` (ja sen `__all__`-luettelossa):

```python
class ShowSelectionSize(Command):
    """Panel > Selection size: how many bytes the selection holds."""

    title = "Size"
```

**2. Käsittelijä.** Mixin-luokan metodi käynnistää työn ja palaa heti; käsittelijä ei koskaan odota valintaikkunaa.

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

Yhden rivin käsittelijä voi olla sen sijaan merkinnän `commands:`-osiossa, kuten useimmat `manager.nml`:n:
`ShowSelectionSize: root.spawn(root.show_selection_size(root.active_panel))`.

**3. Milloin se saa toimia.** `refusal()` palauttaa syyn, miksi ei, tai `""`; valikon kohta näyttää syyn
työkaluvihjeenään.

```python
def refusal(self, command: Any) -> str:
    panel = self.active_panel
    if isinstance(command, ShowSelectionSize) and not self.selection(panel):
        return tr("No file is tagged or at the cursor")
    ...
```

**4. Näppäin ja valikon kohta** tiedostossa `manager.nml`: rivi `keys:`-osioon ja kohta Paneeli-valikkoon.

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

Valikon kohta näyttää näppäimen, jonka näppäintaulukko sitoo; `key='Alt-Z'` on vain komennolle, jota mikään taulukko ei
sido. Koko sovelluksen komento menee sen sijaan `Navigator.keys`-taulukkoon ja tiedostoon `main_menu.nml`.

**5. Generoi uudelleen ja tarkista:**

```sh
./venv/bin/python -m navml build navkit navml navigator   # the generated halves of manager.nml
./venv/bin/python tools/keymap_default.py                  # keybindings_default.ini gains show_selection_size
./venv/bin/python tools/i18n.py extract lv                 # new captions into a catalogue (each language)
./venv/bin/python -m pytest tests/test_keybindings.py tests/test_nml_build.py
```

Komennon rivi `keybindings.ini`:ssä on sen luokan nimi snake case -muodossa, joten luokan uudelleennimeäminen nimeää
uudelleen myös käyttäjän näppäinsidoksen.

## Asetukset

Jokainen asetus on kenttä jaetun `SETTINGS`-olion [`Section`](../../reference/navigator/settings.md#section)-osiossa.
Arvo on reaktiivinen: koodi, joka lukee sen efektissä tai sidonnassa, seuraa muutosta.

```python
from navigator.settings import SETTINGS

if SETTINGS.file_manager.beep_after_copy:
    app.bell()
```

Merkinnässä siihen sidotaan: `visible: SETTINGS.editor.show_options`.

**Uuden lisääminen** tarkoittaa [`Setting`](../../reference/navigator/settings.md#setting)-kenttää osiossa sekä koodia,
joka lukee sen. Oletusarvon tyyppi ratkaisee, miten tiedoston teksti jäsennetään; `doc` on kommentti tiedostossa ja
työkaluvihje asetussivulla.

```python
class FMSetupData(Section):
    name = "file_manager"
    ...
    confirm_symlinks: bool = Setting(False, doc="F5 asks before copying a symbolic link")
    sort_folders: str = Setting("first", choices=("first", "mixed"), doc="Where directories are listed")
```

Valintaruutu tarvitsee sitten nimensä sivun ryhmätuplen (`BEHAVIOR`, `DISPLAY`) loppuun ja otsikon kyseisen
`CheckBoxes`-ohjausobjektin `items`-luettelon loppuun asetussivun `.nml`-tiedostossa. Uusi osio lisätään myös
`SECTIONS`-luetteloon ja annotoidaan `Settings`-luokkaan.

Muuttaminen ja tallentaminen, kuten asetusvalintaikkunan OK tekee:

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

`save(section=...)` lukee tiedoston uudelleen ja korvaa vain kyseisen osion, joten käsin tehdyt muutokset muualla
säilyvät. Usein tallentavasta ikkunasta käytä funktiota `navigator.settings.save_or_say(section, app)`, joka ilmoittaa
epäonnistumisesta kerran.

## Asemat ja `Location`

Tiedostot voivat olla levyllä, palvelimella, arkistossa tai muistissa. [`Location`](../../reference/navigator/lib/drives/location.md#location)
kertoo missä; [asema](../../reference/navigator/lib/drives/base.md#drive), jonka `drive_of()` sille löytää, lukee ja
kirjoittaa siellä. Koodi, jonka on määrä toimia millä tahansa asemalla, ottaa `Location`-olion eikä koskaan kutsu sille
`open()`- tai `os.*`-funktioita.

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

Asema ilmoittaa, mitä se osaa; kysy ennen kuin tarjoat komentoa:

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

## Tiedostotoiminnon tekeminen

Kaksi sääntöä pätee kaikkeen, mikä muuttaa tiedostoja:

- **Silmukan ulkopuolella.** Työ ajetaan säikeessä funktiolla [`run_with_progress()`](../../reference/navigator/lib/system/progress.md#run_with_progress),
  joka näyttää edistymisikkunan vain, jos työ kestää kauan. Säie ja silmukka jakavat
  [`Job`](../../reference/navigator/lib/system/job.md#job)-olion: tavallisia kenttiä ja pysäytyslipun, ei koskaan
  widgetiä eikä reaktiivista tilaa.
- **`file.*`-koukkujen kautta.** Kysy `before` (laajennus voi kieltäytyä) ja kerro `after`, tai vartijalaajennus
  ohitetaan. Koukut on esitelty tiedostossa `navigator/lib/plugins/hooks.py`.

Käsittelijän käynnistämä `Manager`-metodi, joka typistää valitut tiedostot:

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

Toiminto, jolla on oma koukkunsa (kopiointi, poisto, mkdir, uudelleennimeäminen...), käyttää suoraan kutsuja
`HOOKS.before(name, **payload)` ja `HOOKS.fire(name, **payload)`, kuten F7 tekee:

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

Työ, jonka on kysyttävä jotain säikeestään, käyttää funktiota `navigator.lib.plugins.hooks.asker(job, origin)`, joka
vie kysymyksen silmukalle työn kautta. Pitkäkestoiset kopiointi- ja poistotyöt ovat laajempia esimerkkejä:
`navigator/lib/file_ops/filecopy.py` ja `fileerase.py`.

## Mallit ja tietokanta

Navigatorin taulut ovat mallidokumentteja hakemistossa `navigator/models/`, kukin omassa hakemistossaan, ja ne
rakennetaan kuten mikä tahansa komponentti:

```nml
from navkit.database import Model

#: Something Navigator has done once in this database and must not do again.
Marker(Model):
    table: "markers"
    #: What was done, in words.
    field name: str
    unique by_name: name
```

Käytä niitä luokan kautta; tietokanta avataan `main()`-funktiossa, ja jokainen testi saa tyhjän `:memory:`-tietokannan.

```python
from navigator.models.marker import Marker

if not Marker.where(name="bookmarks seeded").exists():
    seed()
    Marker.create(name="bookmarks seeded")
```

Kyselyt ovat nopeita mutta silti levyn käyttöä: pidä ne käsittelijässä vähäisinä ja tee joukkotyö säikeessä.
[Tietokanta](12-database.md) käsittelee mallit, kyselyt ja migraation.
