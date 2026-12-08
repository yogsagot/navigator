<!-- source: 720aa5a61f92 -->
# אירועים, פקודות ומקשים

קלט יורד אל הווידג'ט שבמיקוד; האירועים של הווידג'ט עצמו עולים ממנו למעלה. פקודה היא אירוע שהמשתמש מבקש, במקש, בתפריט או בכפתור, בכל מקום שבו נמצאת המקלדת.

## אירועים והמטפלים שלהם

[`Event`](../../reference/navkit/events.md#event) הוא dataclass קפוא (frozen). שם המטפל שלו נגזר משם המחלקה: מסירים את `Event`, ממירים את השאר ל-snake_case ומוסיפים בתחילתו `on_`.

| אירוע | מטפל |
|---|---|
| `KeyEvent` | `on_key` |
| `MouseClickEvent` | `on_mouse_click` |
| `DoubleClickEvent` | `on_double_click` |
| `PasteEvent` | `on_paste` |
| `ClickEvent` (שלכם) | `on_click` |
| `MakeDirectory` (פקודה) | `on_make_directory` |

כל מטפל הוא `async def` ומחזיר `True` כשטיפל באירוע.

## שליחת אירועים משלכם

הצהירו על האירוע, רשמו אותו ב-`emits` של הווידג'ט, ושלחו אותו ב-[`emit()`](../../reference/navkit/widget.md#widgetemit). האירוע מגיע לווידג'ט עצמו, אחר כך לכל אחד מאבותיו, ואחר כך ליישום, ונעצר במטפל הראשון שמחזיר `True`.

```python
from dataclasses import dataclass

from navkit.events import Event


@dataclass(frozen=True, slots=True)
class PickedEvent(Event):  # handled by on_picked
    name: str
```

<!-- test -->
```python
from navkit.application import Application
from navkit.events import Event, KeyEvent
from navkit.widget import Widget
from navigator.testing import FakeTerminal, run_app


class PickedEvent(Event):  # no fields, so no @dataclass needed
    pass


class Chooser(Widget):
    emits = (PickedEvent,)

    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.can_focus = True

    async def on_key(self, event):
        if event.matches("enter"):
            await self.emit(PickedEvent())
            return True
        return False


class Window(Widget):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.picked = 0
        self.chooser = self.add(Chooser())

    async def on_picked(self, event):
        self.picked += 1
        return True


window = Window()
app = Application(window, terminal=FakeTerminal())
window.chooser.focus()
run_app(app, [KeyEvent("enter")])
assert window.picked == 1
```

הסימון מחבר אירוע של ווידג'ט-ילד למתודה לפי ה-id שלו: `on_<id>_<event>` (ראו [שפת `.nml`](07-nml-syntax.md)).

## פקודות

[`Command`](../../reference/navkit/commands.md#command) היא אירוע עם `title` עבור תפריטים ועבור שורת המקשים. היא נשלחת מהווידג'ט שבמיקוד החוצה, כך **שהווידג'ט הקרוב ביותר שיש לו את המטפל מריץ אותה**, לא משנה מי קישר את המקש.

```python
from dataclasses import dataclass

from navkit.commands import Command


class MakeDirectory(Command):
    title = "Make directory"
    key_title = "MkDir"  # shorter, for the key bar


@dataclass(frozen=True, slots=True)
class GoTo(Command):  # a command with fields is a dataclass
    title = "Go to"
    line: int = 0
```

## טבלאות מקשים

`keys` של ווידג'ט ממפה תיאורי מקשים לפקודות. כשמקש מגיע לווידג'ט שעל נתיב המיקוד, מחפשים אותו בטבלה שלו לפני ה-`on_key` שלו. הטבלאות מתמזגות לאורך היררכיית המחלקות, והקצאה של תת-מחלקה גוברת.

<!-- test -->
```python
from navkit.application import Application
from navkit.commands import Command
from navkit.events import KeyEvent
from navkit.widget import Widget
from navigator.testing import FakeTerminal, run_app


class Save(Command):
    title = "Save"


class Editor(Widget):
    keys = {"ctrl+s": Save, "f2": Save}

    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.can_focus = True
        self.saved = 0
        self.modified = False

    def refusal(self, command):
        if isinstance(command, Save) and not self.modified:
            return "Nothing to save"
        return ""

    async def on_save(self, command):
        self.saved += 1
        self.modified = False
        return True

    async def on_key(self, event):
        if event.is_printable:
            self.modified = True
            return True
        return False


editor = Editor()
app = Application(editor, terminal=FakeTerminal())
editor.focus()
run_app(app, [KeyEvent("f2"), KeyEvent("a", "a"), KeyEvent("s", ctrl=True)])
assert editor.saved == 1  # the first F2 found Save disabled, so the key fell through
assert not app.command_enabled(Save)
```

- **תיאורי מקשים** נכתבים באותיות קטנות, והמקשים המשנים בסדר `ctrl+alt+shift+super`; רווח הוא `space`, ו-`+` הוא `plus`. אקורד הוא מקשים מופרדים ברווח: `"ctrl+k b"`. תיאור שאינו יכול להתאים לאף מקש נדחה כבר כשהמחלקה נוצרת.
- **פקודה שאף אחד אינו מטפל בה מושבתת**, והמקש של פקודה מושבתת עובר הלאה כאילו לא הוקצה.
- **המטפל הקרוב ביותר מחליט.** דרסו את [`refusal(command)`](../../reference/navkit/widget.md#widgetrefusal) כדי לומר מדוע לא (פריט מאופר בתפריט או בשורת המקשים מציג זאת כטיפ); [`enables()`](../../reference/navkit/widget.md#widgetenables) הוא `not refusal(...)`.
- [`checks(command)`](../../reference/navkit/widget.md#widgetchecks) מחזירה `True`/`False` עבור מתג, שתפריט מציג כסימון; ו-`None` עבור כל דבר אחר.
- קראו את אלה ממצב ריאקטיבי: התפריטים ושורת המקשים שואלים אותם בכל פריים.

בסימון הטבלה היא בלוק `keys:` על השורש:

```nml
from navkit.widget import Widget
from navml.widgets.dialog.commands import Cancel, Default

Picker(Widget):
    keys:
        escape: Cancel
        enter: Default
```

## הטבלה של היישום

`Application.keys` נבדקת לפני כל ווידג'ט, עבור מקשים שחייבים לפעול בכל מקום, ו**זזה הצידה כל עוד תיבה מודאלית פתוחה**. ה-`on_key` של היישום עצמו רואה מקש אחרי הטבלה הזו ולפני הווידג'טים.

```python
from navkit.application import Application
from navkit.commands import Command


class Quit(Command):
    title = "Quit"


class MyApp(Application):
    keys = {"alt+x": Quit, "f10": OpenMenu}

    async def on_quit(self, command):
        self.exit()
        return True
```

## הרצת פקודה מהקוד

[`run_command(binding, start=None)`](../../reference/navkit/app/input.md#inputrun_command) מבקשת פקודה כאילו נלחץ המקש שלה; פריטי תפריט וכפתורי שורת המקשים קוראים לה. [`command_enabled()`](../../reference/navkit/app/input.md#inputcommand_enabled) ו-[`command_checked()`](../../reference/navkit/app/input.md#inputcommand_checked) עונות על מה שתפריט צריך להציג.

```python
async def on_mouse_click(self, event):
    if event.action == "press":
        await self.application.run_command(GoTo(line=1))
        return True
    return False
```

## שורת המקשים

שורת המקשים של Navigator נקראת מתוך הקצאות המקשים: [`app.bindings()`](../../reference/navkit/app/input.md#inputbindings) היא כל מקש שמבקש פקודה מהמקום שבו המקלדת נמצאת עכשיו, הקרוב ביותר ראשון. [`key_label()`](../../reference/navkit/commands.md#key_label) מאיית מקש לתצוגה, ו-[`key_for()`](../../reference/navkit/commands.md#key_for) מוצאת את המקש שמריץ פקודה.

<!-- test -->
```python
from navkit.application import Application
from navkit.commands import Command, key_for, key_label
from navkit.widget import Widget


class View(Command):
    title = "View"


class Edit(Command):
    title = "Edit"


class Files(Widget):
    keys = {"f3": View, "f4": Edit}

    async def on_view(self, command):
        return True


files = Files()
app = Application(files)
files.can_focus = True
files.focus()
assert {key: type(command) for key, command in app.bindings().items()} == {"f3": View, "f4": Edit}
assert app.command_enabled(View) and not app.command_enabled(Edit)  # nobody handles Edit
assert key_label(key_for(app, View)) == "F3"
```

כך שורת מקשים מציגה את *F3 הצג* במלואו ואת *F4 ערוך* באפור. מקשים שווידג'ט מקבל בלי טבלה (Space של רשימה, החצים של מצב מסוים) מוצעים לשורת המקשים דרך [`key_hints()`](../../reference/navkit/widget.md#widgetkey_hints) כזוגות `(label, caption)`. כל רמז מקש שייך לשורת המקשים, לעולם לא למסגרת של חלון.
