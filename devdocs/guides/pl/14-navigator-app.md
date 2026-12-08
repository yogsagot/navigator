<!-- source: c908dedc028d -->
# Navigator od środka

Menedżer plików jest aplikacją navkit, której widżetem głównym jest komponent navml. Ta strona pokazuje, gdzie co się
znajduje, i omawia najczęstsze zmiany: polecenie, ustawienie, operację na plikach.

## Gdzie co jest

| Ścieżka | Co |
|---|---|
| `navigator/__main__.py` | `main()`, wiersz poleceń i [`Navigator`](../../reference/navigator/__main__.md#navigator), czyli aplikacja |
| `navigator/widgets/shell/shell/` | [`Shell`](../../reference/navigator/widgets/shell/shell/shell.md#shell), widżet główny: konsola, pulpit, pasek menu, wiersz poleceń, pasek klawiszy |
| `navigator/widgets/manager/manager/` | [`Manager`](../../reference/navigator/widgets/manager/manager/manager.md#manager), okno dwupanelowe, podzielone na domieszki według funkcji |
| `navigator/widgets/manager/panel/` | [`Panel`](../../reference/navigator/widgets/manager/panel/panel.md#panel), jedna lista plików |
| `navigator/commands.py`, `navigator/widgets/*/commands.py` | polecenia, pogrupowane razem z widżetami, które je obsługują |
| `navigator/settings.py` | [`SETTINGS`](../../reference/navigator/settings.md), każda sekcja `navigator.ini` |
| `navigator/lib/` | modele: napędy, operacje na plikach, podgląd, edytor, konfiguracja |
| `navigator/models/` | tabele bazy danych, każda jako osobny dokument modelu |

**Nigdy nie importuj widżetu z `navigator.__main__`.** Ten moduł jest już załadowany jako `__main__`, a
zaimportowanie go po nazwie tworzy drugą kopię każdej klasy. Każdy widżet importuje się z jego własnego modułu:

```python
from navigator.widgets.manager.manager import Manager
from navigator.widgets.manager.panel.panel import Panel
from navigator.widgets.shell.shell import Shell
```

## Uruchamianie

`main()` wykonuje wszystko, co dotyka dysku, w tej kolejności, a potem tworzy aplikację i ją uruchamia:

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

`Navigator.__init__` nie dotyka dysku, dlatego test może utworzyć go bezpośrednio. Tworzy on `Shell`, który tworzy
pasek menu, pulpit i pierwszy `Manager`. [`Navigator.on_start()`](../../reference/navigator/__main__.md#navigatoron_start)
następnie przywraca zapisany pulpit, uruchamia liczniki czasu i na końcu uruchamia wtyczki, nie czekając na nie.

Z poziomu aplikacji główne obiekty są o jeden atrybut dalej:

```python
app.shell                  # the Shell (also app.root)
app.shell.desktop          # the windows
app.shell.menu.file        # a menu of the bar, by its id
app.manager                # the first file manager
app.manager.active_panel   # and .passive_panel, .left, .right
```

## Panele

Panel pokazuje jeden katalog. Jego położeniem jest [`Panel.location`](../../reference/navigator/widgets/manager/panel/panel.md#panellocation),
obiekt `Location`, który działa dla każdego napędu; `Panel.path` to to samo jako lokalna `Path` i na każdym innym
napędzie zgłasza wyjątek.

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

Lista jest czytana w wątku. Kod, który przenosi panel, a potem czyta `items`, musi poczekać na odczyt (w testach:
[`LISTED`](16-testing.md#czekanie-na-pracę-w-wątku)).

## Polecenia

Polecenie to mała klasa, podklasa `Event`, nazwana według polecenia `cm*` z DN, jeśli takie istniało. Nie zawiera
kodu; procedura obsługi to metoda `on_*` nazwana od niego w snake case, w widżecie, który na nie odpowiada.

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

Klawisz, pozycja menu, pasek klawiszy i paleta poleceń emitują polecenie z widżetu mającego fokus; uruchamia je
najbliższy widżet z procedurą obsługi. Polecenie, którego nikt nie obsługuje, jest wyszarzone. Mechanizm opisuje
[Zdarzenia, polecenia i klawisze](05-events-commands-keys.md).

## Dodawanie polecenia od początku do końca

Przykład dodaje do menedżera plików *Panel > Rozmiar zaznaczenia* pod Alt+Z.

**1. Polecenie**, w `navigator/widgets/manager/commands.py` (i w jego `__all__`):

```python
class ShowSelectionSize(Command):
    """Panel > Selection size: how many bytes the selection holds."""

    title = "Size"
```

**2. Procedura obsługi.** Metoda domieszki rozpoczyna pracę i od razu wraca; procedura obsługi nigdy nie czeka na
okno dialogowe.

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

Jednowierszowiec może zamiast tego trafić do sekcji `commands:` w znacznikach, jak większość tych w `manager.nml`:
`ShowSelectionSize: root.spawn(root.show_selection_size(root.active_panel))`.

**3. Kiedy może działać.** `refusal()` zwraca powód odmowy albo `""`; pozycja menu pokazuje powód jako podpowiedź.

```python
def refusal(self, command: Any) -> str:
    panel = self.active_panel
    if isinstance(command, ShowSelectionSize) and not self.selection(panel):
        return tr("No file is tagged or at the cursor")
    ...
```

**4. Klawisz i pozycja menu**, w `manager.nml`: wiersz w `keys:` i pozycja w menu Panel.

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

Pozycja pokazuje klawisz, który wiąże tablica; `key='Alt-Z'` służy tylko poleceniu, którego nie wiąże żadna
tablica. Polecenie dla całej aplikacji trafia zamiast tego do `Navigator.keys` i `main_menu.nml`.

**5. Regeneracja i sprawdzenie:**

```sh
./venv/bin/python -m navml build navkit navml navigator   # the generated halves of manager.nml
./venv/bin/python tools/keymap_default.py                  # keybindings_default.ini gains show_selection_size
./venv/bin/python tools/i18n.py extract lv                 # new captions into a catalogue (each language)
./venv/bin/python -m pytest tests/test_keybindings.py tests/test_nml_build.py
```

Wiersz polecenia w `keybindings.ini` to nazwa jego klasy w snake case, więc zmiana nazwy klasy zmienia nazwę skrótu
klawiszowego użytkownika.

## Ustawienia

Każde ustawienie jest polem [`Section`](../../reference/navigator/settings.md#section) we wspólnym `SETTINGS`.
Wartość jest reaktywna: kod, który czyta ją w efekcie lub wiązaniu, podąża za zmianą.

```python
from navigator.settings import SETTINGS

if SETTINGS.file_manager.beep_after_copy:
    app.bell()
```

W znacznikach wiąże się z nim: `visible: SETTINGS.editor.show_options`.

**Dodanie nowego** oznacza [`Setting`](../../reference/navigator/settings.md#setting) w sekcji wraz z kodem, który
je czyta. Typ wartości domyślnej decyduje, jak parsowany jest tekst pliku; `doc` to komentarz w pliku i podpowiedź na
stronie ustawień.

```python
class FMSetupData(Section):
    name = "file_manager"
    ...
    confirm_symlinks: bool = Setting(False, doc="F5 asks before copying a symbolic link")
    sort_folders: str = Setting("first", choices=("first", "mixed"), doc="Where directories are listed")
```

Pole wyboru wymaga wtedy jeszcze swojej nazwy na końcu krotki grupy strony (`BEHAVIOR`, `DISPLAY`) i napisu na końcu
`items` tego `CheckBoxes` w pliku `.nml` strony ustawień. Nowa sekcja jest też dodawana do `SECTIONS` i adnotowana
w `Settings`.

Zmiana i zapis, tak jak robi to przycisk OK okna ustawień:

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

`save(section=...)` czyta plik ponownie i zastępuje tylko tę sekcję, więc ręczne zmiany w innych miejscach
przetrwają. Z okna, które często zapisuje, należy używać `navigator.settings.save_or_say(section, app)`, które
zgłasza niepowodzenie jeden raz.

## Napędy i `Location`

Pliki mogą być na dysku, na serwerze, w archiwum lub w pamięci. [`Location`](../../reference/navigator/lib/drives/location.md#location)
mówi gdzie; [napęd](../../reference/navigator/lib/drives/base.md#drive), który znajduje dla niej `drive_of()`, tam
czyta i zapisuje. Kod, który ma działać na każdym napędzie, przyjmuje `Location` i nigdy nie wywołuje na niej
`open()` ani `os.*`.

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

Napęd deklaruje, co potrafi; zanim zaoferuje się polecenie, należy zapytać:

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

## Wykonywanie operacji na plikach

Wszystko, co zmienia pliki, podlega dwóm zasadom:

- **Poza pętlą.** Praca biegnie w wątku przez [`run_with_progress()`](../../reference/navigator/lib/system/progress.md#run_with_progress),
  które pokazuje okno postępu tylko wtedy, gdy trwa to długo. Wątek i pętla współdzielą
  [`Job`](../../reference/navigator/lib/system/job.md#job): zwykłe pola i flagę zatrzymania, nigdy widżet ani stan
  reaktywny.
- **Przez haki `file.*`.** Należy zapytać `before` (wtyczka może odmówić) i powiadomić `after`, inaczej wtyczka
  strażnik zostanie ominięta. Haki są zadeklarowane w `navigator/lib/plugins/hooks.py`.

Metoda klasy Manager uruchamiana przez procedurę obsługi, przycinająca wybrane pliki do zera:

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

Operacja z własnym hakiem (kopiowanie, usuwanie, mkdir, zmiana nazwy...) używa bezpośrednio
`HOOKS.before(name, **payload)` i `HOOKS.fire(name, **payload)`, tak jak F7:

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

Wątek roboczy, który musi zadać pytanie ze swojego wątku, używa `navigator.lib.plugins.hooks.asker(job, origin)`,
które przekazuje pytanie do pętli przez zadanie (`Job`). Pełniejszymi przykładami są długotrwałe zadania kopiowania
i usuwania: `navigator/lib/file_ops/filecopy.py` i `fileerase.py`.

## Modele i baza danych

Tabele Navigatora to dokumenty modeli w `navigator/models/`, każdy w osobnym katalogu, budowane jak każdy komponent:

```nml
from navkit.database import Model

#: Something Navigator has done once in this database and must not do again.
Marker(Model):
    table: "markers"
    #: What was done, in words.
    field name: str
    unique by_name: name
```

Używa się ich przez klasę; baza danych jest otwierana w `main()`, a każdy test dostaje pustą bazę `:memory:`.

```python
from navigator.models.marker import Marker

if not Marker.where(name="bookmarks seeded").exists():
    seed()
    Marker.create(name="bookmarks seeded")
```

Zapytania są szybkie, ale to wciąż dostęp do dysku: w procedurze obsługi powinno ich być niewiele, a pracę masową
wykonuje się w wątku. [Baza danych](12-database.md) opisuje modele, zapytania i migrację.
