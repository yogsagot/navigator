<!-- source: c908dedc028d -->
# Navigator von innen

Der Dateimanager ist eine navkit-Anwendung, deren Wurzel-Widget eine navml-Komponente ist. Diese Seite zeigt, wo was
liegt, und geht die am häufigsten vorgenommenen Änderungen durch: einen Befehl, eine Einstellung, eine Dateioperation.

## Wo was liegt

| Pfad | Was |
|---|---|
| `navigator/__main__.py` | `main()`, die Befehlszeile und [`Navigator`](../../reference/navigator/__main__.md#navigator), die Anwendung |
| `navigator/widgets/shell/shell/` | [`Shell`](../../reference/navigator/widgets/shell/shell/shell.md#shell), das Wurzel-Widget: Konsole, Desktop, Menüleiste, Befehlszeile, Tastenleiste |
| `navigator/widgets/manager/manager/` | [`Manager`](../../reference/navigator/widgets/manager/manager/manager.md#manager), das Fenster mit zwei Panels, nach Funktionen in Mixins aufgeteilt |
| `navigator/widgets/manager/panel/` | [`Panel`](../../reference/navigator/widgets/manager/panel/panel.md#panel), eine Dateiliste |
| `navigator/commands.py`, `navigator/widgets/*/commands.py` | die Befehle, gruppiert bei den Widgets, die sie behandeln |
| `navigator/settings.py` | [`SETTINGS`](../../reference/navigator/settings.md), jeder Abschnitt von `navigator.ini` |
| `navigator/lib/` | die Modelle: Laufwerke, Dateioperationen, Betrachter, Editor, Konfiguration |
| `navigator/models/` | die Datenbanktabellen, je ein Modelldokument |

**Importieren Sie nie ein Widget aus `navigator.__main__`.** Dieses Modul ist bereits als `__main__` geladen, und ein
Import unter seinem Namen erzeugt eine zweite Kopie jeder Klasse. Importieren Sie jedes Widget aus seinem eigenen
Modul:

```python
from navigator.widgets.manager.manager import Manager
from navigator.widgets.manager.panel.panel import Panel
from navigator.widgets.shell.shell import Shell
```

## Start

`main()` erledigt alles, was die Festplatte berührt, in dieser Reihenfolge, baut dann die Anwendung und führt sie aus:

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

`Navigator.__init__` berührt keine Festplatte, deshalb kann ein Test eine Instanz direkt erzeugen. Es erzeugt die
`Shell`, die die Menüleiste, den Desktop und den ersten `Manager` erzeugt.
[`Navigator.on_start()`](../../reference/navigator/__main__.md#navigatoron_start) stellt dann einen gespeicherten
Desktop wieder her, startet die Timer und startet zuletzt die Plugins, ohne auf sie zu warten.

Von der Anwendung aus sind die wichtigsten Objekte ein Attribut entfernt:

```python
app.shell                  # the Shell (also app.root)
app.shell.desktop          # the windows
app.shell.menu.file        # a menu of the bar, by its id
app.manager                # the first file manager
app.manager.active_panel   # and .passive_panel, .left, .right
```

## Panels

Ein Panel zeigt ein Verzeichnis. Sein Ort ist
[`Panel.location`](../../reference/navigator/widgets/manager/panel/panel.md#panellocation), eine `Location`, die für
jedes Laufwerk funktioniert; `Panel.path` ist dasselbe als lokaler `Path` und löst auf jedem anderen Laufwerk eine
Ausnahme aus.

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

Die Liste wird in einem Thread gelesen. Code, der ein Panel bewegt und danach `items` liest, muss auf das Lesen warten
(in Tests mit [`LISTED`](16-testing.md#auf-arbeit-in-einem-thread-warten)).

## Befehle

Ein Befehl ist eine kleine Klasse, eine Unterklasse von `Event`, benannt nach DNs `cm*`-Befehl, wo es einen gab. Er
enthält keinen Code; der Handler ist eine `on_*`-Methode, die nach ihm in snake_case benannt ist, auf dem Widget, das
ihn beantwortet.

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

Eine Taste, ein Menüeintrag, die Tastenleiste und die Befehlspalette senden den Befehl alle vom fokussierten Widget
aus; das nächstgelegene Widget mit einem Handler führt ihn aus. Ein Befehl, den niemand behandelt, wird ausgegraut.
Den Mechanismus beschreibt [Ereignisse, Befehle und Tasten](05-events-commands-keys.md).

## Einen Befehl hinzufügen, von Anfang bis Ende

Das Beispiel fügt dem Dateimanager *Panel > Auswahlgröße* auf Alt+Z hinzu.

**1. Der Befehl**, in `navigator/widgets/manager/commands.py` (und dessen `__all__`):

```python
class ShowSelectionSize(Command):
    """Panel > Selection size: how many bytes the selection holds."""

    title = "Size"
```

**2. Der Handler.** Eine Mixin-Methode startet die Arbeit und kehrt sofort zurück; ein Handler wartet nie auf einen
Dialog.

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

Ein Einzeiler kann stattdessen im Abschnitt `commands:` des Markups stehen, wie die meisten in `manager.nml`:
`ShowSelectionSize: root.spawn(root.show_selection_size(root.active_panel))`.

**3. Wann er laufen darf.** `refusal()` gibt den Grund zurück, warum nicht, oder `""`; ein Menüeintrag zeigt den Grund
als Tooltip.

```python
def refusal(self, command: Any) -> str:
    panel = self.active_panel
    if isinstance(command, ShowSelectionSize) and not self.selection(panel):
        return tr("No file is tagged or at the cursor")
    ...
```

**4. Die Taste und der Menüeintrag**, in `manager.nml`: eine Zeile in `keys:` und ein Eintrag im Menü Panel.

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

Der Eintrag zeigt die Taste, die die Tastentabelle bindet; `key='Alt-Z'` ist nur für einen Befehl gedacht, den keine
Tabelle bindet. Ein Befehl für die ganze Anwendung gehört stattdessen in `Navigator.keys` und `main_menu.nml`.

**5. Neu generieren und prüfen:**

```sh
./venv/bin/python -m navml build navkit navml navigator   # the generated halves of manager.nml
./venv/bin/python tools/keymap_default.py                  # keybindings_default.ini gains show_selection_size
./venv/bin/python tools/i18n.py extract lv                 # new captions into a catalogue (each language)
./venv/bin/python -m pytest tests/test_keybindings.py tests/test_nml_build.py
```

Die Zeile des Befehls in `keybindings.ini` ist sein Klassenname in snake_case; eine Umbenennung der Klasse benennt
also auch die Tastenbelegung des Benutzers um.

## Einstellungen

Jede Einstellung ist ein Feld einer [`Section`](../../reference/navigator/settings.md#section) im gemeinsamen
`SETTINGS`. Ein Wert ist reaktiv: Code, der ihn in einem Effekt oder einer Bindung liest, folgt einer Änderung.

```python
from navigator.settings import SETTINGS

if SETTINGS.file_manager.beep_after_copy:
    app.bell()
```

Im Markup binden Sie daran: `visible: SETTINGS.editor.show_options`.

**Eine hinzufügen** bedeutet ein [`Setting`](../../reference/navigator/settings.md#setting) im Abschnitt, zusammen mit
dem Code, der es liest. Der Typ des Standardwerts bestimmt, wie der Text der Datei geparst wird; `doc` ist der
Kommentar in der Datei und der Tooltip auf der Einrichtungsseite.

```python
class FMSetupData(Section):
    name = "file_manager"
    ...
    confirm_symlinks: bool = Setting(False, doc="F5 asks before copying a symbolic link")
    sort_folders: str = Setting("first", choices=("first", "mixed"), doc="Where directories are listed")
```

Ein Kontrollkästchen braucht dann seinen Namen am Ende des Gruppentupels der Seite (`BEHAVIOR`, `DISPLAY`) und eine
Beschriftung am Ende der `items` dieser `CheckBoxes` in der `.nml` der Einrichtungsseite. Ein neuer Abschnitt wird
außerdem zu `SECTIONS` hinzugefügt und in `Settings` annotiert.

Ändern und speichern, wie es das OK eines Einrichtungsdialogs tut:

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

`save(section=...)` liest die Datei neu ein und ersetzt nur diesen Abschnitt, sodass Änderungen von Hand an anderer
Stelle erhalten bleiben. Aus einem Fenster, das oft speichert, verwenden Sie
`navigator.settings.save_or_say(section, app)`, das einen Fehlschlag einmal meldet.

## Laufwerke und `Location`

Dateien können auf der Festplatte, auf einem Server, in einem Archiv oder im Speicher liegen. Eine
[`Location`](../../reference/navigator/lib/drives/location.md#location) sagt, wo; das
[Laufwerk](../../reference/navigator/lib/drives/base.md#drive), das `drive_of()` dafür findet, liest und schreibt dort.
Code, der auf jedem Laufwerk funktionieren soll, nimmt eine `Location` und ruft darauf nie `open()` oder `os.*` auf.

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

Ein Laufwerk erklärt, was es kann; fragen Sie, bevor Sie einen Befehl anbieten:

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

## Eine Dateioperation ausführen

Für alles, was Dateien ändert, gelten zwei Regeln:

- **Nicht auf der Schleife.** Die Arbeit läuft in einem Thread über
  [`run_with_progress()`](../../reference/navigator/lib/system/progress.md#run_with_progress), das nur dann einen
  Fortschrittsdialog zeigt, wenn es lange dauert. Thread und Schleife teilen sich einen
  [`Job`](../../reference/navigator/lib/system/job.md#job): einfache Felder und ein Stopp-Flag, nie ein Widget oder
  reaktiven Zustand.
- **Über die `file.*`-Hooks.** Fragen Sie `before` (ein Plugin darf ablehnen) und melden Sie `after`, sonst wird ein
  Schutz-Plugin umgangen. Die Hooks sind in `navigator/lib/plugins/hooks.py` deklariert.

Eine Manager-Methode, von einem Handler gestartet, die die ausgewählten Dateien auf null kürzt:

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

Eine Operation mit einem eigenen Hook (Kopieren, Löschen, mkdir, Umbenennen...) verwendet
`HOOKS.before(name, **payload)` und `HOOKS.fire(name, **payload)` direkt, wie F7:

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

Ein Worker, der aus seinem Thread heraus fragen muss, verwendet `navigator.lib.plugins.hooks.asker(job, origin)`, das
die Frage über den Job an die Schleife weitergibt. Die lang laufenden Kopier- und Lösch-Jobs sind die ausführlicheren
Beispiele: `navigator/lib/file_ops/filecopy.py` und `fileerase.py`.

## Modelle und die Datenbank

Die Tabellen von Navigator sind Modelldokumente unter `navigator/models/`, je ein Verzeichnis, gebaut wie jede
Komponente:

```nml
from navkit.database import Model

#: Something Navigator has done once in this database and must not do again.
Marker(Model):
    table: "markers"
    #: What was done, in words.
    field name: str
    unique by_name: name
```

Verwenden Sie sie über die Klasse; die Datenbank wird in `main()` geöffnet, und jeder Test bekommt eine leere
`:memory:`-Datenbank.

```python
from navigator.models.marker import Marker

if not Marker.where(name="bookmarks seeded").exists():
    seed()
    Marker.create(name="bookmarks seeded")
```

Abfragen sind schnell, aber trotzdem Festplattenzugriffe: Halten Sie sie in einem Handler gering, und erledigen Sie
Massenarbeit in einem Thread. [Die Datenbank](12-database.md) behandelt Modelle, Abfragen und Migration.
