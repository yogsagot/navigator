<!-- source: 2211cbe34092 -->
# רכיבים

רכיב הוא מחלקת ווידג'ט אחת, שנכתבת בסימון, ב-Python או בשניהם. הדף הזה מסביר איך החצאים משתלבים, לאן הקבצים הולכים ואיך בונים אותם.

## הקבצים

`navml/widgets/dialog/label/` מכילה רכיב עם שני החצאים:

```text
label/
    __init__.py      re-exports Label
    label.nml        the markup half: declarations and children
    label.py         the hand-written half: painting, methods, handlers
    label_nml.py     generated from label.nml -- never edit
    label.pyi        generated type stub -- never edit
```

`from navml.widgets.dialog.label import Label` נותן את המחלקה הממוזגת. בזמן הייבוא המחלקה שנוצרה אוטומטית הופכת למחלקת הבסיס של זו הכתובה ביד, כך ש-`label.py` רואה כל מאפיין וכל ילד שהסימון מצהיר עליהם.

שלוש הצורות ניתנות להחלפה מבחינת מי שמייבא את הרכיב:

| צורה | דוגמה | מתי |
|---|---|---|
| סימון בלבד | [`Field`](../../reference/navml/widgets/dialog/field/field.md#field) | הוא רק מצהיר על ילדים וממקם אותם |
| Python בלבד | [`CheckBoxes`](../../reference/navml/widgets/dialog/check_boxes/check_boxes.md#checkboxes) | הוא אינו מצהיר על שום דבר שסימון היה מבטא טוב יותר |
| שניהם | [`Label`](../../reference/navml/widgets/dialog/label/label.md#label), [`Dialog`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialog) | יש לו ילדים *וגם* הוא מצייר, או שהוא צריך מתודות |

## שני החצאים

חצי הסימון:

```nml
from navml.widgets.dialog.control import Control

#: A caption that belongs to the control beside it.
Label(Control):
    #: The caption, with one ``~A~`` run marking the letter that reaches it.
    property text: ""

    #: ``left``, ``center`` or ``right``.
    property align: "left"
```

החצי הכתוב ביד מציין את אותה מחלקה ואת אותה מחלקת בסיס כמו הסימון, לעולם לא את המחלקה שנוצרה אוטומטית:

```python
# label.py
from navkit.screen import Surface
from navml.widgets.dialog.control import Control


class Label(Control):
    """A caption that belongs to the control beside it."""

    def render(self, surface: Surface) -> None:
        surface.draw_text(0, 0, self.text, self.style, self.width)
```

- `__init__` שנכתב ביד קורא קודם כול ל-`super().__init__(**kwargs)`; כל ילד עם `id` קיים אחרי הקריאה הזו.
- המאפיינים המוצהרים של רכיב מגיעים כארגומנטים בעלי שם: `Label(text="~N~ame", link=entry)`. ארגומנט לא מוכר זורק חריגה.
- [`Component.built()`](../../reference/navml/component.md#componentbuilt) רצה ברגע שכל העץ קיים, כולל הילדים של מסמך יורש. דרסו אותה עבור עבודה שצריכה את כל הילדים אבל לא יישום.
- מאפיין שהביטויים של הסימון קוראים חייב להיות מוצהר בסימון (`property`), לא רק ב-Python.

## תיקיות ו-`__init__.py`

כל רכיב מקבל תיקייה שנקראת על שם המודול שלו, והקבצים חוזרים על השם הזה. ה-`__init__.py` של התיקייה מייצא מחדש את המחלקה:

```python
"""The ``Label`` component."""

from navml.widgets.dialog.label.label import Label

__all__ = ["Label"]
```

חבילה של רכיבים רושמת את עצמה פעם אחת, ב-`__init__.py` שלה, כך שהסימון שלה נמצא בזמן הייבוא:

```python
import navml

navml.register(__name__)
```

רכיבים מקובצים בקבוצות (`navml/widgets/dialog/`, `navml/widgets/menu/`, `navigator/widgets/manager/`). ה-`__init__.py` של קבוצה מכיל docstring ותו לא: ייבוא רכיב אחד אסור שייבא את שכניו, כי בניית מסמך מייבאת את הרכיבים שהוא משתמש בהם.

## בנייה

אחרי עריכה של `.nml` כלשהו, צרו מחדש. ציינו כל חבילה שמכילה סימון:

```sh
./venv/bin/python -m navml build navkit navml navigator
./venv/bin/python -m navml build --check navkit navml navigator
```

`--check` אינו כותב דבר ויוצא עם 1 כשקובץ שנוצר אוטומטית כבר אינו תואם לסימון שלו. ה-stub ‏`.pyi` מעתיק גם את המתודות והייבואים של החצי הכתוב ביד, כך שגם עריכה של ה-`.py` של רכיב (או של אחד מה-mixins שלו) יכולה להפוך אותו ללא מעודכן: בנו מחדש גם אחרי זה.

- קובץ שנוצר אוטומטית מתחיל ב-`# navml: generated`, והוא נדרס רק אם הוא אכן מתחיל כך.
- לעולם אל תערכו `*_nml.py` או `.pyi` ביד; הבנייה הבאה מחליפה אותם.
- `python -m navml build` בלי ארגומנטים בונה רק את החבילה `navml` המותקנת.

אותה בנייה היא גם פונקציה, [`navml.build.build()`](../../reference/navml/build.md#build). הקוד הזה בונה רכיב בחבילה זמנית ומשתמש בו:

<!-- test -->
```python
import importlib
import sys
import textwrap
from pathlib import Path

from navml.build import build

package = Path("greeting")
component = package / "greeter"
component.mkdir(parents=True)
(package / "__init__.py").write_text("import navml\nnavml.register(__name__)\n")
(component / "__init__.py").write_text("from greeting.greeter.greeter import Greeter\n")
(component / "greeter.nml").write_text(textwrap.dedent("""\
    from navml.widgets.dialog.static_text import StaticText

    Greeter:
        property who: "world"

        StaticText:
            id: line
            width: parent.width
            text: "Hello, " + root.who
"""))
(component / "greeter.py").write_text(textwrap.dedent("""\
    from navkit.widget import Widget


    class Greeter(Widget):
        def shout(self) -> str:
            return self.line.text.upper()
"""))

report = build([package])
assert sorted(p.name for p in report.written) == ["greeter.pyi", "greeter_nml.py"]

sys.path.insert(0, ".")
try:
    from greeting.greeter import Greeter

    greeter = Greeter(who="Ada", width=20)
    assert greeter.line.text == "Hello, Ada"
    greeter.who = "Grace"
    assert greeter.shout() == "HELLO, GRACE"
finally:
    sys.path.remove(".")
    for name in [m for m in sys.modules if m.startswith("greeting")]:
        del sys.modules[name]
    importlib.invalidate_caches()
```

## ירושה מרכיב

מסמך יורש מרכיב אחר כמו כל מחלקה. הילדים שלו עצמו נבנים אחרי אלה של מחלקת הבסיס, ושורות המאפיינים שלו קובעות את מה שמחלקת הבסיס מצהירה עליו:

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.field import Field

#: F7: make a directory.
MkdirDialog(Dialog):
    modal_width: 52
    modal_height: 8
    title: "Make directory"

    Field:
        id: entry
        y: 2
        anchors:
            left: 2
            right: 2
        label_text: "~D~irectory name"
        label_width: 21
        history_id: "mkdir"
```

```python
# mkdir_dialog.py
from typing import Any

from navml.widgets.dialog.dialog import Dialog


class MkdirDialog(Dialog):
    def accept(self) -> Any:
        return self.entry.value.strip() or None
```

`modal_width: 52` מציב ערך במאפיין שמחלקת הבסיס מקשרת ממנו את הגאומטריה שלה. כתיבת `width: 52` במקומו הייתה מציבה ערך מעל הקישור של מחלקת הבסיס וזורקת חריגה.

## רכיבים ב-Python בלבד

רכיב בלי סימון הוא מחלקה רגילה בתיקיית רכיב, עם אותו `__init__.py`. הוא מקבל ארגומנטים בעלי שם כמו כל `Widget`:

```python
from navkit.reactive import reactive
from navkit.screen import Surface
from navkit.widget import Widget


class Meter(Widget):
    """A bar as wide as *value* out of *total*."""

    value: int = reactive(0)
    total: int = reactive(100)

    def __init__(self, **kwargs) -> None:
        super().__init__(**kwargs)
        self.height = 1

    def render(self, surface: Surface) -> None:
        filled = self.width * self.value // max(1, self.total)
        surface.draw_text(0, 0, "#" * filled, self.style, self.width)
```

## פיצול מחלקה גדולה ל-mixins

חצי כתוב ביד שגדול מכדי להיכנס לקובץ אחד מפוצל לפי תכונות למודולים של [`Mixin`](../../reference/navkit/widget.md#mixin) (מחלקות ערבוב) בתיקיית הרכיב. כל אחד מהם מכיל מתודות בלבד; מצב, `keys` ו-`checks` נשארים במחלקה.

```text
manager/manager/
    manager.nml
    manager.py         class Manager(Copying, Views, Window)
    copying.py         class Copying(_Base)
    views.py           class Views(_Base)
```

```python
# copying.py
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from navigator.widgets.manager.manager import Manager as _Base
else:
    from navkit.widget import Mixin as _Base


class Copying(_Base):
    async def on_copy(self, event) -> bool:
        self.spawn(self.copy_files())
        return True

    async def copy_files(self) -> None:
        ...
```

```python
# manager.py
from navml.widgets.window import Window

from navigator.widgets.manager.manager.copying import Copying
from navigator.widgets.manager.manager.views import Views


class Manager(Copying, Views, Window):
    ...
```

- ה-mixins באים ראשונים ברשימת מחלקות הבסיס; מחלקת הבסיס של הסימון באה אחרונה.
- mixin אינו רשאי להצהיר על `keys`, ‏`checks`, ‏`enables` או על `reactive`/`computed` כלשהו; זה נדחה בזמן הייבוא.
- כל מתודת `on_*` היא `async def`, ב-mixin כמו בכל מקום אחר.
- פונקציות עזר שכמה mixins חולקים נכנסות למודול אח (`helpers.py`), לא ל-`.py` של המחלקה, שהיה יוצר ייבוא מעגלי.
- מחלקה מפוצלת שכולה Python (בלי `.nml`) מקבלת קובץ `<stem>_surface.pyi` שנוצר אוטומטית, שה-mixins שלה מייבאים בתור `_Base` תחת `TYPE_CHECKING`; ‏`navml build` כותב אותו.
