<!-- source: 6b5688c2e2ed -->
# תיבות דו-שיח ופקדים

תיבת דו-שיח היא [`Dialog`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialog): תיבה מודאלית ממוסגרת וממורכזת, עם שורת כפתורים ותשובה. העמוד הזה בונה תיבה כזאת, מריץ אותה וקורא את התשובה שלה.

## תיבת דו-שיח בסימון

```nml
from navml.widgets.dialog.check_boxes import CheckBoxes
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.field import Field
from navml.widgets.dialog.label import Label
from navml.widgets.dialog.radio_buttons import RadioButtons

#: Find files by name.
FindDialog(Dialog):
    modal_width: 50
    modal_height: 13
    title: "Find files"
    help_topic: "find.md"

    Field:
        id: mask
        y: 2
        anchors:
            left: 2
            right: 2
        label_text: "~M~ask"
        label_width: 8
        history_id: "find_mask"

    CheckBoxes:
        id: options
        y: 4
        height: 2
        anchors:
            left: 2
            right: 2
        items: ["~C~ase sensitive", "~H~idden files"]

    Label:
        x: 2
        y: 7
        width: 12
        text: "~W~here"
        link: where

    RadioButtons:
        id: where
        x: 14
        y: 7
        height: 1
        anchors:
            right: 2
        items: ["~H~ere", "~E~verywhere"]
```

```python
# find_dialog.py
from typing import Any

from navml.widgets.dialog.dialog import Dialog


class FindDialog(Dialog):
    def accept(self) -> Any:
        """What OK answers: the mask, the two options and where to look."""
        return (
            self.mask.value,
            bool(self.options.value & 1),
            bool(self.options.value & 2),
            ("here", "everywhere")[self.where.value],
        )
```

- `modal_width`/`modal_height` קובעים את גודל התיבה; מחלקת הבסיס ממרכזת אותה.
- בלי שורת `buttons:` התיבה מציגה אישור וביטול, בתחתיתה.
- Tab עובר על הפקדים לפי סדר העץ, והכפתורים של התיבה עצמה אחרונים. Alt+אות מגיע לפקד שהכיתוב שלו מסמן את האות הזאת ב-`~`.

## פקדים

| פקד | מה הוא מחזיק |
|---|---|
| [`StaticText`](../../reference/navml/widgets/dialog/static_text/static_text.md#statictext) | `text`, עם גלישת שורות כשמוגדר `wrap: True`; אף פעם לא מקבל מיקוד |
| [`Label`](../../reference/navml/widgets/dialog/label/label.md#label) | כיתוב שהאות `~X~` שלו מעבירה את המיקוד ל-`link` שלו |
| [`InputLine`](../../reference/navml/widgets/dialog/input_line/input_line.md#inputline) | שורת טקסט אחת, `value`; עם `password: True` מוצג `*` |
| [`Field`](../../reference/navml/widgets/dialog/field/field.md#field) | `Label`, `InputLine` וכפתור היסטוריה אופציונלי בשורה אחת; `value`, `label_text`, `label_width`, `history_id` |
| [`CheckBoxes`](../../reference/navml/widgets/dialog/check_boxes/check_boxes.md#checkboxes) | `items`; `value` הוא קבוצת ביטים, ביט *i* עבור פריט *i* |
| [`RadioButtons`](../../reference/navml/widgets/dialog/radio_buttons/radio_buttons.md#radiobuttons) | `items`; `value` הוא האינדקס שנבחר |
| [`Button`](../../reference/navml/widgets/dialog/button/button.md#button) | `text`, `default`, `command`; משדר `ClickEvent` |
| [`ListViewer`](../../reference/navml/widgets/dialog/list_viewer/list_viewer.md#listviewer) | `items` ו-`cursor` |

פקדים של שורה אחת (`Label`, `InputLine`, `Field`, `StaticText`) הם בגובה שורה אחת כברירת מחדל; אל תכתבו תחתם `height: 1`.

### היסטוריה

`history_id` ב-`Field` מוסיף כפתור `▐↓▌` שפותח את השורות שהוקלדו קודם בשדות עם אותו מזהה. אישור שומר את השורה; ביטול לא. המזהים הם מחרוזות פשוטות, משותפות לכל תיבות הדו-שיח:

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.field import Field

GotoDialog(Dialog):
    modal_width: 40
    modal_height: 8
    title: "Go to"

    Field:
        id: target
        y: 2
        anchors:
            left: 2
            right: 2
        label_text: "~D~irectory"
        label_width: 11
        history_id: "goto"
```

רשימה קבועה במקום היסטוריה: קבעו את `choices` של השדה מ-Python (`self.target.choices = ["/", "/tmp"]`).

## כפתורים

`buttons:` בוחר את השורה שהתיבה מציגה:

| `buttons` | שורה | תשובות |
|---|---|---|
| `"ok"` | אישור | `accept()` |
| `"ok-cancel"` (ברירת מחדל) | אישור, ביטול | `accept()`, `None` |
| `"ok-cancel-help"` | אישור, ביטול, עזרה | כמו למעלה |
| `"yes-no"` | כן, לא | `True`, `False`; Esc `None` |
| `"yes-no-cancel"` | כן, לא, ביטול | `True`, `False`, `None` |
| `"none"` | כלום | מה שהכפתורים של התיבה עצמה אומרים |

כפתורים אחרים: כתבו `buttons: "none"`, שימו את הכפתורים שלכם ב-[`ButtonRow`](../../reference/navml/widgets/dialog/button_row/button_row.md#buttonrow) ופרטו אותם ב-`buttons_row`, כדי שיהיו אחרונים בסדר המעבר ב-Tab.

```nml
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.button_row import ButtonRow
from navml.widgets.dialog.commands import Help
from navml.widgets.dialog.dialog import Dialog

OverwriteQuery(Dialog):
    modal_width: 46
    modal_height: 8
    title: "File exists"
    prompt: "Overwrite the file?"
    buttons: "none"
    buttons_row: (overwrite, skip, cancel_all, helper)

    ButtonRow:
        anchors:
            left: 0
            right: 0
            bottom: 2

        Button:
            id: overwrite
            text: "~O~verwrite"
            default: True
            on_click: root.close("overwrite")

        Button:
            id: skip
            text: "~S~kip"
            on_click: root.close("skip")

        Button:
            id: cancel_all
            text: "Cancel"
            on_click: root.close(None)

        Button:
            id: helper
            text: "Help"
            command: Help
```

- `default: True` הוא הכפתור ש-Enter לוחץ עליו, בכל מקום שהמיקוד נמצא בו.
- `command:` גורם לכפתור לבקש פקודה, כמו שהמקש שלה היה עושה, במקום לשדר לחיצה.
- `prompt` הוא ההודעה מעל הכפתורים; היא מוצגת רק כל עוד היא לא ריקה.

## הרצת תיבת דו-שיח

[`Dialog.execute()`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialogexecute) מציג את התיבה ומחזיר את התשובה שלה כשהיא נסגרת. **מטפל מתחיל אותה וחוזר; הוא אף פעם לא ממתין לה (await)**, כי המטפל מחזיק את הלולאה שהייתה אמורה לצייר את התיבה. `execute()` זורק חריגה אם מנסים.

```python
from navkit.commands import Command
from navkit.widget import Widget


class FindFiles(Command):
    title = "Find"


class Browser(Widget):
    async def on_find_files(self, event: FindFiles) -> bool:
        self.spawn(self.find())          # start it; do not await it here
        return True

    async def find(self) -> None:
        from mypackage.find_dialog import FindDialog

        answer = await FindDialog().execute(self.application)
        if answer is None:               # Cancel, Esc or the close icon
            return
        mask, case, hidden, where = answer
        ...
```

תיבת הודעה לא צריכה מסמך משלה:

```python
from navkit.i18n import tr
from navml.widgets import Dialog


async def confirm_delete(app, name: str) -> bool:
    answer = await Dialog(
        title=tr("Delete"),
        prompt=tr("Delete {name}?").format(name=name),
        buttons="yes-no",
    ).execute(app)
    return answer is True
```

## תיבת דו-שיח שנבנתה ב-Python, מורצת ללא מסך

אותו הדבר עובד גם בלי סימון בכלל. ילדים של תיבת דו-שיח שומרים על הגאומטריה שניתנה להם:

<!-- test -->
```python
from navkit.application import Application
from navkit.events import KeyEvent
from navkit.widget import Widget
from navml.widgets import CheckBoxes, Dialog, Field
from navigator.testing import FakeTerminal, Until, run_app


class AskName(Dialog):
    def __init__(self, **kwargs) -> None:
        super().__init__(title="Name", modal_width=40, modal_height=9, **kwargs)
        self.name_field = Field(parent=self, x=2, y=2, width=36, label_text="~N~ame", label_width=6)
        self.upper = CheckBoxes(parent=self, x=2, y=4, width=36, height=1, items=["~U~pper case"])

    def accept(self):
        text = self.name_field.value
        return text.upper() if self.upper.value & 1 else text


answers = []


async def ask(app: Application) -> None:
    answers.append(await AskName().execute(app))


app = Application(Widget(), terminal=FakeTerminal(60, 16))
run_app(app, [
    lambda app: app.spawn(ask(app)),
    *[KeyEvent(key=c, char=c) for c in "ada"],
    KeyEvent(key="u", alt=True),        # Alt+U ticks "Upper case"
    KeyEvent(key="enter"),              # the default button: OK
    Until(lambda app: answers),
])
assert answers == ["ADA"]
```

## אימות

[`valid()`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialogvalid) נשאל לפני שאישור סוגר את התיבה. החזירו False כדי להשאיר אותה פתוחה עם מה שהמשתמש הקליד; הסבירו את הסיבה בעצמכם.

```python
from typing import Any

from navml.widgets.dialog.dialog import Dialog


class PortDialog(Dialog):
    def valid(self) -> bool:
        text = self.port.value.strip()
        if text.isdigit() and 0 < int(text) < 65536:
            return True
        self.prompt = "A port is a number from 1 to 65535."
        self.port.entry.focus()
        return False

    def accept(self) -> Any:
        return int(self.port.value)
```

שאלה לפני סגירה (Esc, סמל הסגירה, לחיצה מחוץ לתיבה) היא [`must_ask()`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialogmust_ask) ו-[`ask_to_close()`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialogask_to_close), אותו זוג שיש לחלון (ראו [חלונות ותפריטים](10-windows-and-menus.md#שאלה-לפני-סגירה)).

מ-Python, [`close(result)`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialogclose) סוגר תיבת דו-שיח עם התשובה הזאת.

## ארבעה כללים

- **מטפל מתחיל תיבת דו-שיח; הוא לא ממתין לה.** `self.spawn(self.work())`, ואז `await dialog.execute()` בתוך `work`.
- **הגאומטריה של תיבת דו-שיח קשורה.** קבעו `modal_width`/`modal_height`, אף פעם לא `width`/`height`: גודל מילולי נדרס למסך מלא כשהתיבה מוצגת, והשמה מעל הקישור של מחלקת הבסיס זורקת חריגה.
- **הפקדים של תיבה נגזרת באים בעץ אחרי הכפתורים של מחלקת הבסיס.** `Dialog` מעביר את הכפתורים שלו לסוף סדר המעבר ב-Tab; תיבה עם כפתורים משלה מפרטת אותם ב-`buttons_row`.
- **אפקטים שייכים ל-`mounted()`, לא ל-`__init__`**, כי תיבת דו-שיח מוסרת כשהיא נסגרת, וזה מבטל אותם.

## פריסות

פריסה ממקמת את הילדים שלה; הם לא מקבלים `x`/`y`/`anchors`. כל ילד מבקש מקום ברמזי סגנון: `basis` (תאים), `grow` (חלק ממה שנשאר, 1 כברירת מחדל).

```nml
from navml.widgets.dialog.list_viewer import ListViewer
from navml.widgets.layout.horizontal_layout import HorizontalLayout

TwoLists(HorizontalLayout):
    spacing: 1

    ListViewer:
        id: left
        style:
            basis: 20
            grow: 0

    ListViewer:
        id: right
```

`HorizontalLayout`, `VerticalLayout`, `GridLayout`, `DockLayout` ו-`StackLayout` נמצאים ב-`navml/widgets/layout/`.
