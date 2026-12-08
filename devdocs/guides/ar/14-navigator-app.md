<!-- source: c908dedc028d -->
# داخل Navigator

مدير الملفات تطبيق navkit ويدجته الجذر مكوّن navml. ترسم هذه الصفحة خريطة لمواضع الأشياء، وتمرّ بالتغييرات الأكثر شيوعا: أمر، وإعداد، وعملية على الملفات.

## أين توجد الأشياء

| المسار | ما فيه |
|---|---|
| `navigator/__main__.py` | `main()`، وسطر الأوامر، و[`Navigator`](../../reference/navigator/__main__.md#navigator) أي التطبيق |
| `navigator/widgets/shell/shell/` | [`Shell`](../../reference/navigator/widgets/shell/shell/shell.md#shell)، الويدجت الجذر: الطرفية، وسطح المكتب، وشريط القوائم، وسطر الأوامر، وشريط المفاتيح |
| `navigator/widgets/manager/manager/` | [`Manager`](../../reference/navigator/widgets/manager/manager/manager.md#manager)، نافذة اللوحتين، مقسّمة إلى أصناف خلط (mixins) بحسب الميزة |
| `navigator/widgets/manager/panel/` | [`Panel`](../../reference/navigator/widgets/manager/panel/panel.md#panel)، قائمة ملفات واحدة |
| `navigator/commands.py`, `navigator/widgets/*/commands.py` | الأوامر، مجمّعة مع الويدجتات التي تعالجها |
| `navigator/settings.py` | [`SETTINGS`](../../reference/navigator/settings.md)، كل أقسام `navigator.ini` |
| `navigator/lib/` | النماذج: الأقراص، والعمليات على الملفات، والعارض، والمحرر، والتهيئة |
| `navigator/models/` | جداول قاعدة البيانات، لكل منها مستند نموذج |

**لا تستورد ويدجت من `navigator.__main__` أبدا.** فتلك الوحدة محمّلة أصلا باسم `__main__`، واستيرادها باسمها يبني نسخة ثانية من كل صنف. استورد كل ويدجت من وحدته الخاصة:

```python
from navigator.widgets.manager.manager import Manager
from navigator.widgets.manager.panel.panel import Panel
from navigator.widgets.shell.shell import Shell
```

## بدء التشغيل

`main()` تتولى كل ما يمس القرص، بهذا الترتيب، ثم تبني التطبيق وتشغّله:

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

`Navigator.__init__` لا يمس القرص، ولهذا يستطيع الاختبار أن يبني واحدا مباشرة. وهو يصنع `Shell`، الذي يصنع شريط القوائم وسطح المكتب وأول `Manager`. ثم يستعيد [`Navigator.on_start()`](../../reference/navigator/__main__.md#navigatoron_start) سطح مكتب محفوظا، ويشغّل المؤقتات، ويشغّل الإضافات أخيرا دون انتظارها.

من التطبيق، تبعد الكائنات الرئيسية سمة واحدة فقط:

```python
app.shell                  # the Shell (also app.root)
app.shell.desktop          # the windows
app.shell.menu.file        # a menu of the bar, by its id
app.manager                # the first file manager
app.manager.active_panel   # and .passive_panel, .left, .right
```

## اللوحات

تعرض اللوحة مجلدا واحدا. ومكانها هو [`Panel.location`](../../reference/navigator/widgets/manager/panel/panel.md#panellocation)، وهو `Location` يصلح لأي قرص؛ أما `Panel.path` فهو المكان نفسه بصفته `Path` محليا، ويرفع استثناء على أي قرص آخر.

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

تُقرأ القائمة على خيط (thread). والشيفرة التي تنقل لوحة ثم تقرأ `items` يجب أن تنتظر القراءة (في الاختبارات، [`LISTED`](16-testing.md#انتظار-عمل-على-خيط)).

## الأوامر

الأمر صنف صغير، صنف فرعي من `Event`، يُسمّى باسم أمر `cm*` المقابل في DN حيث وُجد. لا يحمل أي شيفرة؛ فالمعالج تابع `on_*` مسمّى باسمه بصيغة snake case، على الويدجت الذي يجيبه.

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

المفتاح، وعنصر القائمة، وشريط المفاتيح، ولوحة الأوامر، كلها تُطلق الأمر من الويدجت الذي عليه التركيز؛ وأقرب ويدجت له معالج هو الذي ينفّذه. والأمر الذي لا يعالجه أحد يظهر باهتا. راجع [الأحداث والأوامر والمفاتيح](05-events-commands-keys.md) لمعرفة الآلية.

## إضافة أمر من البداية إلى النهاية

يضيف المثال *لوحة > حجم التحديد* على Alt+Z إلى مدير الملفات.

**1. الأمر**، في `navigator/widgets/manager/commands.py` (وفي `__all__` الخاص بها):

```python
class ShowSelectionSize(Command):
    """Panel > Selection size: how many bytes the selection holds."""

    title = "Size"
```

**2. المعالج.** تابع في صنف خلط يبدأ العمل ويعود فورا؛ فالمعالج لا ينتظر حوارا أبدا.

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

ويمكن أن يوضع سطر واحد بسيط في قسم `commands:` من الترميز بدلا من ذلك، كما هو حال معظم أوامر `manager.nml`: `ShowSelectionSize: root.spawn(root.show_selection_size(root.active_panel))`.

**3. متى يجوز تشغيله.** `refusal()` تعيد سبب المنع، أو `""`؛ ويعرض عنصر القائمة السبب تلميحا له.

```python
def refusal(self, command: Any) -> str:
    panel = self.active_panel
    if isinstance(command, ShowSelectionSize) and not self.selection(panel):
        return tr("No file is tagged or at the cursor")
    ...
```

**4. المفتاح وعنصر القائمة**، في `manager.nml`: سطر في `keys:` وعنصر في قائمة لوحة.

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

يعرض العنصر المفتاح الذي يربطه الجدول؛ و`key='Alt-Z'` هو فقط لأمر لا يربطه أي جدول. والأمر الخاص بالتطبيق كله يوضع في `Navigator.keys` و`main_menu.nml` بدلا من ذلك.

**5. أعد التوليد وتحقق:**

```sh
./venv/bin/python -m navml build navkit navml navigator   # the generated halves of manager.nml
./venv/bin/python tools/keymap_default.py                  # keybindings_default.ini gains show_selection_size
./venv/bin/python tools/i18n.py extract lv                 # new captions into a catalogue (each language)
./venv/bin/python -m pytest tests/test_keybindings.py tests/test_nml_build.py
```

سطر الأمر في `keybindings.ini` هو اسم صنفه بصيغة snake case، ولذلك فإن إعادة تسمية الصنف تعيد تسمية ربط المستخدم.

## الإعدادات

كل إعداد حقل في [`Section`](../../reference/navigator/settings.md#section) على `SETTINGS` المشترك. والقيمة تفاعلية: الشيفرة التي تقرؤها في تأثير (effect) أو ربط تتبع تغييرها.

```python
from navigator.settings import SETTINGS

if SETTINGS.file_manager.beep_after_copy:
    app.bell()
```

وفي الترميز، اربطه به: `visible: SETTINGS.editor.show_options`.

**إضافة إعداد** تعني [`Setting`](../../reference/navigator/settings.md#setting) في القسم، مع الشيفرة التي تقرؤه. نوع القيمة الافتراضية يحدد كيف يُحلَّل نص الملف؛ و`doc` هو التعليق في الملف والتلميح في صفحة الإعداد.

```python
class FMSetupData(Section):
    name = "file_manager"
    ...
    confirm_symlinks: bool = Setting(False, doc="F5 asks before copying a symbolic link")
    sort_folders: str = Setting("first", choices=("first", "mixed"), doc="Where directories are listed")
```

بعد ذلك يحتاج مربع الاختيار إلى اسمه في آخر صف المجموعة الخاص بالصفحة (`BEHAVIOR`، `DISPLAY`)، وإلى تسمية في آخر `items` لذلك الـ `CheckBoxes` في ملف `.nml` الخاص بصفحة الإعداد. والقسم الجديد يُضاف أيضا إلى `SECTIONS` ويُعلَن نوعه على `Settings`.

التغيير والحفظ، كما يفعل زر موافق في حوار إعداد:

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

`save(section=...)` تعيد قراءة الملف وتستبدل ذلك القسم وحده، فتبقى التعديلات اليدوية في غيره. ومن نافذة تحفظ كثيرا، استعمل `navigator.settings.save_or_say(section, app)`، التي تبلّغ عن الإخفاق مرة واحدة.

## الأقراص و`Location`

قد تكون الملفات على القرص، أو على خادم، أو في أرشيف، أو في الذاكرة. [`Location`](../../reference/navigator/lib/drives/location.md#location) يقول أين؛ و[القرص](../../reference/navigator/lib/drives/base.md#drive) الذي تجده `drive_of()` له يقرأ ويكتب هناك. والشيفرة المصمَّمة لتعمل على أي قرص تأخذ `Location` ولا تستدعي عليه `open()` أو `os.*` أبدا.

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

يعلن القرص ما يستطيع فعله؛ فاسأله قبل أن تعرض أمرا:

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

## تنفيذ عملية على الملفات

قاعدتان تسريان على كل ما يغيّر الملفات:

- **خارج الحلقة.** يجري العمل على خيط عبر [`run_with_progress()`](../../reference/navigator/lib/system/progress.md#run_with_progress)، التي لا تعرض مربع تقدّم إلا إذا طال الأمر. ويتشارك الخيط والحلقة [`Job`](../../reference/navigator/lib/system/job.md#job): حقول عادية وعلامة إيقاف، لا ويدجت ولا حالة تفاعلية أبدا.
- **عبر خطافات `file.*`.** اسأل `before` (قد ترفض إضافة) وأخبر `after`، وإلا تُجووزت إضافة الحماية. والخطافات معلنة في `navigator/lib/plugins/hooks.py`.

تابع في `Manager` يطلقه معالج، ويقتطع الملفات المحددة إلى طول صفر:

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

العملية التي لها خطاف خاص بها (النسخ، والحذف، وإنشاء مجلد، وإعادة التسمية...) تستعمل `HOOKS.before(name, **payload)` و`HOOKS.fire(name, **payload)` مباشرة، كما يفعل F7:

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

العامل الذي يحتاج إلى أن يسأل من خيطه يستعمل `navigator.lib.plugins.hooks.asker(job, origin)`، التي توصل السؤال إلى الحلقة عبر المهمة. ومهام النسخ والحذف الطويلة هي الأمثلة الأوفى: `navigator/lib/file_ops/filecopy.py` و`fileerase.py`.

## النماذج وقاعدة البيانات

جداول Navigator مستندات نماذج تحت `navigator/models/`، لكل منها مجلد، وتُبنى كأي مكوّن:

```nml
from navkit.database import Model

#: Something Navigator has done once in this database and must not do again.
Marker(Model):
    table: "markers"
    #: What was done, in words.
    field name: str
    unique by_name: name
```

استعملها عبر الصنف؛ فقاعدة البيانات تُفتح في `main()`، وكل اختبار يحصل على قاعدة `:memory:` فارغة.

```python
from navigator.models.marker import Marker

if not Marker.where(name="bookmarks seeded").exists():
    seed()
    Marker.create(name="bookmarks seeded")
```

الاستعلامات سريعة لكنها تبقى وصولا إلى القرص: من داخل معالج، اجعلها قليلة، وأنجز العمل الكثير على خيط. يغطي دليل [قاعدة البيانات](12-database.md) النماذج والاستعلامات والترحيل.
