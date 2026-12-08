<!-- source: c908dedc028d -->
# Navigator מבפנים

מנהל הקבצים הוא יישום navkit שהווידג'ט השורשי שלו הוא רכיב navml. דף זה ממפה היכן נמצא כל דבר ועובר על השינויים הנפוצים ביותר: פקודה, הגדרה, פעולת קבצים.

## היכן נמצא כל דבר

| נתיב | מה |
|---|---|
| `navigator/__main__.py` | `main()`, שורת הפקודה, ו-[`Navigator`](../../reference/navigator/__main__.md#navigator), היישום |
| `navigator/widgets/shell/shell/` | [`Shell`](../../reference/navigator/widgets/shell/shell/shell.md#shell), הווידג'ט השורשי: מסוף, שולחן עבודה, שורת תפריט, שורת פקודה, שורת מקשים |
| `navigator/widgets/manager/manager/` | [`Manager`](../../reference/navigator/widgets/manager/manager/manager.md#manager), החלון הדו-לוחי, מפוצל ל-mixins לפי תכונה |
| `navigator/widgets/manager/panel/` | [`Panel`](../../reference/navigator/widgets/manager/panel/panel.md#panel), רשימת קבצים אחת |
| `navigator/commands.py`, `navigator/widgets/*/commands.py` | הפקודות, מקובצות יחד עם הווידג'טים שמטפלים בהן |
| `navigator/settings.py` | [`SETTINGS`](../../reference/navigator/settings.md), כל מקטע של `navigator.ini` |
| `navigator/lib/` | המודלים: כוננים, פעולות קבצים, מציג, עורך, תצורה |
| `navigator/models/` | הטבלאות של מסד הנתונים, מסמך מודל אחד לכל אחת |

**לעולם אל תייבאו ווידג'ט מ-`navigator.__main__`.** המודול הזה כבר טעון בשם `__main__`, וייבוא שלו בשמו בונה עותק שני של כל מחלקה. ייבאו כל ווידג'ט מהמודול שלו:

```python
from navigator.widgets.manager.manager import Manager
from navigator.widgets.manager.panel.panel import Panel
from navigator.widgets.shell.shell import Shell
```

## הפעלה

`main()` עושה את כל מה שנוגע בדיסק, בסדר הזה, ואז בונה את היישום ומריץ אותו:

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

`Navigator.__init__` אינו נוגע בדיסק כלל, ולכן בדיקה יכולה לבנות אחד ישירות. הוא יוצר את ה-`Shell`, שיוצר את שורת התפריט, את שולחן העבודה ואת ה-`Manager` הראשון. אחר כך [`Navigator.on_start()`](../../reference/navigator/__main__.md#navigatoron_start) משחזר שולחן עבודה שמור, מפעיל את הטיימרים, ומפעיל את התוספים אחרונים, בלי לחכות להם.

מהיישום, האובייקטים העיקריים נמצאים במרחק תכונה אחת:

```python
app.shell                  # the Shell (also app.root)
app.shell.desktop          # the windows
app.shell.menu.file        # a menu of the bar, by its id
app.manager                # the first file manager
app.manager.active_panel   # and .passive_panel, .left, .right
```

## לוחות

לוח מציג תיקייה אחת. המקום שלו הוא [`Panel.location`](../../reference/navigator/widgets/manager/panel/panel.md#panellocation), `Location` שעובד בכל כונן; `Panel.path` הוא אותו מקום כ-`Path` מקומי, וזורק חריגה בכל כונן אחר.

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

הרשימה נקראת בתהליכון. קוד שמזיז לוח ואחר כך קורא את `items` חייב לחכות לקריאה (בבדיקות, [`LISTED`](16-testing.md#המתנה-לעבודה-בתהליכון)).

## פקודות

פקודה היא מחלקה קטנה, תת-מחלקה של `Event`, הקרויה על שם פקודת ה-`cm*` של DN כשהייתה כזו. היא אינה נושאת קוד; המטפל הוא מתודת `on_*` הקרויה על שמה ב-snake case, בווידג'ט שעונה לה.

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

מקש, פריט תפריט, שורת המקשים ולוח הפקודות פולטים כולם את הפקודה מהווידג'ט שבמיקוד; הווידג'ט הקרוב ביותר שיש לו מטפל מריץ אותה. פקודה שאיש אינו מטפל בה מוצגת באפור. ראו [אירועים, פקודות ומקשים](05-events-commands-keys.md) למנגנון.

## הוספת פקודה, מתחילה ועד סוף

הדוגמה מוסיפה למנהל הקבצים את *לוח > גודל הבחירה* על Alt+Z.

**1. הפקודה**, ב-`navigator/widgets/manager/commands.py` (וב-`__all__` שלו):

```python
class ShowSelectionSize(Command):
    """Panel > Selection size: how many bytes the selection holds."""

    title = "Size"
```

**2. המטפל.** מתודה של mixin מתחילה את העבודה וחוזרת מיד; מטפל לעולם אינו ממתין לתיבת דו-שיח.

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

שורה אחת יכולה במקום זאת להיכנס למקטע `commands:` של הסימון, כמו רוב אלה של `manager.nml`: `ShowSelectionSize: root.spawn(root.show_selection_size(root.active_panel))`.

**3. מתי מותר לה לרוץ.** `refusal()` מחזירה את הסיבה לסירוב, או `""`; פריט תפריט מציג את הסיבה כחלונית העזר שלו.

```python
def refusal(self, command: Any) -> str:
    panel = self.active_panel
    if isinstance(command, ShowSelectionSize) and not self.selection(panel):
        return tr("No file is tagged or at the cursor")
    ...
```

**4. המקש ופריט התפריט**, ב-`manager.nml`: שורה ב-`keys:` ופריט בתפריט לוח.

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

הפריט מציג את המקש שהטבלה מקצה; `key='Alt-Z'` מיועד רק לפקודה שאף טבלה אינה מקצה לה מקש. פקודה של היישום כולו נכנסת במקום זאת ל-`Navigator.keys` ול-`main_menu.nml`.

**5. יצירה מחדש ובדיקה:**

```sh
./venv/bin/python -m navml build navkit navml navigator   # the generated halves of manager.nml
./venv/bin/python tools/keymap_default.py                  # keybindings_default.ini gains show_selection_size
./venv/bin/python tools/i18n.py extract lv                 # new captions into a catalogue (each language)
./venv/bin/python -m pytest tests/test_keybindings.py tests/test_nml_build.py
```

השורה של הפקודה ב-`keybindings.ini` היא שם המחלקה שלה ב-snake case, כך ששינוי שם המחלקה משנה את שם ההקצאה של המשתמש.

## הגדרות

כל הגדרה היא שדה של [`Section`](../../reference/navigator/settings.md#section) על ה-`SETTINGS` המשותף. ערך הוא ריאקטיבי: קוד שקורא אותו באפקט או בקישור עוקב אחרי שינוי.

```python
from navigator.settings import SETTINGS

if SETTINGS.file_manager.beep_after_copy:
    app.bell()
```

בסימון, קשרו אליו: `visible: SETTINGS.editor.show_options`.

**הוספת הגדרה** פירושה [`Setting`](../../reference/navigator/settings.md#setting) במקטע, יחד עם הקוד שקורא אותה. הטיפוס של ברירת המחדל קובע כיצד מפוענח הטקסט שבקובץ; `doc` הוא ההערה בקובץ וחלונית העזר בדף ההגדרות.

```python
class FMSetupData(Section):
    name = "file_manager"
    ...
    confirm_symlinks: bool = Setting(False, doc="F5 asks before copying a symbolic link")
    sort_folders: str = Setting("first", choices=("first", "mixed"), doc="Where directories are listed")
```

תיבת סימון צריכה אז את שמה בסוף ה-tuple של הקבוצה בדף (`BEHAVIOR`, `DISPLAY`) וכיתוב בסוף ה-`items` של אותו `CheckBoxes` בקובץ ה-`.nml` של דף ההגדרות. מקטע חדש מתווסף גם ל-`SECTIONS` ומקבל הערת טיפוס ב-`Settings`.

שינוי ושמירה, כפי שעושה אישור בתיבת הגדרות:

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

`save(section=...)` קורא את הקובץ מחדש ומחליף רק את המקטע הזה, כך שעריכות ידניות במקומות אחרים נשמרות. מחלון ששומר לעתים קרובות, השתמשו ב-`navigator.settings.save_or_say(section, app)`, שמדווח על כישלון פעם אחת.

## כוננים ו-`Location`

קבצים יכולים להיות בדיסק, בשרת, בארכיון או בזיכרון. [`Location`](../../reference/navigator/lib/drives/location.md#location) אומר היכן; ה[כונן](../../reference/navigator/lib/drives/base.md#drive) ש-`drive_of()` מוצא עבורו קורא וכותב שם. קוד שאמור לעבוד בכל כונן מקבל `Location` ולעולם אינו קורא עליו ל-`open()` או ל-`os.*`.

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

כונן מצהיר מה הוא יכול לעשות; שאלו אותו לפני שאתם מציעים פקודה:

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

## ביצוע פעולת קבצים

שני כללים חלים על כל דבר שמשנה קבצים:

- **מחוץ ללולאה.** העבודה רצה בתהליכון דרך [`run_with_progress()`](../../reference/navigator/lib/system/progress.md#run_with_progress), שמציג תיבת התקדמות רק אם היא נמשכת זמן רב. התהליכון והלולאה חולקים [`Job`](../../reference/navigator/lib/system/job.md#job): שדות פשוטים ודגל עצירה, לעולם לא ווידג'ט או מצב ריאקטיבי.
- **דרך ה-hooks של `file.*`.** שאלו את `before` (תוסף עשוי לסרב) ודווחו ל-`after`, אחרת תוסף שומר נעקף. ה-hooks מוצהרים ב-`navigator/lib/plugins/hooks.py`.

מתודה של `Manager` שמטפל מפעיל, וקוטמת את הקבצים הנבחרים:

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

פעולה שיש לה hook משלה (העתקה, מחיקה, mkdir, שינוי שם...) משתמשת ישירות ב-`HOOKS.before(name, **payload)` וב-`HOOKS.fire(name, **payload)`, כפי ש-F7 עושה:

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

worker שצריך לשאול מתוך התהליכון שלו משתמש ב-`navigator.lib.plugins.hooks.asker(job, origin)`, שמעביר את השאלה ללולאה דרך ה-job. משימות ההעתקה והמחיקה הארוכות הן הדוגמאות המלאות יותר: `navigator/lib/file_ops/filecopy.py` ו-`fileerase.py`.

## מודלים ומסד הנתונים

הטבלאות של Navigator הן מסמכי מודל תחת `navigator/models/`, תיקייה אחת לכל אחד, הנבנים כמו כל רכיב:

```nml
from navkit.database import Model

#: Something Navigator has done once in this database and must not do again.
Marker(Model):
    table: "markers"
    #: What was done, in words.
    field name: str
    unique by_name: name
```

השתמשו בהם דרך המחלקה; מסד הנתונים נפתח ב-`main()`, וכל בדיקה מקבלת מסד `:memory:` ריק משלה.

```python
from navigator.models.marker import Marker

if not Marker.where(name="bookmarks seeded").exists():
    seed()
    Marker.create(name="bookmarks seeded")
```

שאילתות מהירות, אבל הן עדיין גישה לדיסק: ממטפל, הסתפקו במעטות, ועשו עבודה בכמויות גדולות בתהליכון. [מסד הנתונים](12-database.md) עוסק במודלים, בשאילתות ובהגירה.
