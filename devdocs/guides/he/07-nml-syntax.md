<!-- source: a4f4642c6a46 -->
# שפת `.nml`

מסמך `.nml` מצהיר על מחלקת ווידג'ט אחת: המאפיינים שלה, הילדים שלה ואיך הם ממוקמים, ותגובות של שורה אחת לאירועים. הבנייה הופכת אותו ל-Python (ראו [רכיבים](08-components.md)). התחביר מבוסס הזחה, כמו של Kivy; המודל הוא של QML: עץ של ווידג'טים שערכי המאפיינים שלהם הם ביטויים שנשארים מעודכנים.

## מסמך שלם

```nml
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.check_boxes import CheckBoxes
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.field import Field

#: Ask for a file's new name.
RenameDialog(Dialog):
    #: The name before the rename.
    property old_name: ""

    modal_width: 52
    modal_height: 10
    title: "Rename"

    Field:
        id: entry
        y: 2
        anchors:
            left: 2
            right: 14
        label_text: "~N~ew name"
        label_width: 10

    Button:
        id: browse
        y: 2
        width: 11
        height: 2
        anchors:
            right: 2
        text: "~B~rowse"

    CheckBoxes:
        id: options
        y: 4
        height: 1
        anchors:
            left: 2
            right: 2
        items: ["~K~eep the extension"]
        visible: "." in root.old_name
```

מלמעלה למטה: ייבואים של Python, הערת תיעוד `#:`, בלוק השורש שמציין את המחלקה ואת מחלקת הבסיס שלה, מאפיין מוצהר, שלוש שורות שקובעות מאפיינים שמחלקת הבסיס מצהירה עליהם, ואחר כך שלושה ילדים, כל אחד בלוק משלו.

## כללים לקסיקליים

- בלוקים נוצרים בהזחה, ברווחים. טאב הוא שגיאה.
- שורה שמסתיימת ב-`:` בלי שום דבר אחריו פותחת בלוק.
- שורה לוגית ממשיכה רק כל עוד סוגר פתוח, כמו ב-Python.
- `#` פותח הערה רק כשאחריו בא רווח, סוף השורה או `:`, כך ש-`#1e1e2e` בבלוק `style:` הוא צבע.
- שורות `#:` ישירות מעל הצהרה, שורת מאפיין או ילד הן התיעוד שלהם. המחולל מעתיק אותן לקוד ה-Python שהוא כותב.

```nml
from navml.widgets.dialog.static_text import StaticText

Banner:
    # An ordinary comment: dropped.
    #: The text shown.  Kept: it documents the property.
    property message: ""

    StaticText:
        x: 1
        width: max(0, parent.width - 2)
        text: parent.message
        style:
            bg: #1e1e2e
```

## ייבואים ובלוק השורש

מסמך מציין את הטיפוסים שלו בשורות `from ... import ...` רגילות של Python, שמועתקות כמות שהן למודול שנוצר. `import *` ו-`from __future__` נדחים.

הכותרת של בלוק השורש מציינת את המחלקה. `Name(Base):` יורשת ממחלקה מיובאת; `Name:` בלבד יורשת מ-[`Widget`](../../reference/navkit/widget.md#widget).

```nml
from navml.widgets.window import Window

#: A window on the desktop.
NotesWindow(Window):
    title: "Notes"
```

- בלוק השורש אינו מקבל `id`: בכל ביטוי הוא `root`.
- כתבו `Banner:` בלבד, לעולם לא `Banner(Widget):`; מחלקת בסיס בעלת שם חייבת להיות מיובאת.
- הטיפוס של ילד חייב להיות ניתן לבנייה בלי ארגומנטים: בלוק של ילד מתקמפל ל-`Type(parent=self)`.

## ילדים ו-ids

כותרת שמתחילה באות גדולה בתוך בלוק היא ווידג'ט-ילד. `id` הופך אותו לתכונה של השורש, נגיש מכל ביטוי במסמך ומהחצי של Python.

```nml
from navml.widgets.dialog.input_line import InputLine
from navml.widgets.dialog.label import Label

Prompt:
    Label:
        x: 0
        width: 8
        text: "~Q~uery"
        link: query

    InputLine:
        id: query
        x: 9
        width: max(0, parent.width - 9)
```

- id ייחודי במסמך ואסור לו להסתיר מאפיין של השורש (`name` הוא `Widget.name`, ולכן הוא נדחה).
- ב-Python הילד הוא `prompt.query`.

## שורות מאפיינים

`name: expression` קובעת מאפיין. ביטוי שקורא משהו ריאקטיבי הופך ל**קישור**: הוא מחושב מחדש בכל פעם שמה שהוא קרא משתנה.

```nml
from navml.widgets.dialog.static_text import StaticText

Status:
    property count: 0

    StaticText:
        id: line
        width: parent.width
        text: "Nothing" if root.count == 0 else str(root.count)
        visible: parent.height > 0
```

שמות בביטוי נפתרים בסדר הזה:

| שם | משמעות |
|---|---|
| `self` | הווידג'ט שהשורה נמצאת עליו |
| `parent` | ההורה של אותו ווידג'ט |
| `root` | הרכיב שהמסמך מצהיר עליו |
| מאפיין של הווידג'ט עצמו (`width`, `text`) | אותו מאפיין |
| `id` | אותו ילד של השורש |
| כל דבר אחר | שם גלובלי: פונקציה מובנית או ייבוא |

שם בלבד פירושו קודם כול מאפיין של הווידג'ט עצמו: תחת `Label`, ‏`text` הוא הכיתוב של התווית גם אם יש `id: text`. כתבו `root.text` כדי להגיע לילד.

שורה שאינה קוראת שום דבר ריאקטיבי היא הצבה רגילה (`width: 11`). שורה שקוראת מודול או אובייקט מיובא (`SETTINGS.interface.clock`) מקושרת, כי הם יכולים להשתנות.

## הצבה חד-פעמית: `name = expression`

`=` במקום `:` מחשב את הביטוי פעם אחת, בזמן שהווידג'ט נבנה, ומציב את התוצאה. השתמשו בזה עבור מאפיין שהווידג'ט עצמו משנה מאוחר יותר (הנתיב של לוח, המלבן של חלון), דבר שקישור היה אוסר.

```nml
from navml.widgets.window import Window

#: Opens at a fixed place; the user moves it afterwards.
ToolWindow(Window):
    x = 4
    y = 2
    width = 40
    height = 12
    title: "Tools"
```

הצבה מעל קישור פעיל זורקת חריגה, ולכן כל מה שמנווט במאפיין אסור לו לקשר אותו.

## הצהרות

חמש שורות הוראה מצהירות על דברים במחלקה של השורש. כולן שורות של בלוק השורש.

```nml
from navml.widgets.dialog.input_line import InputLine

Search:
    #: A new reactive property, with its default.
    property case_sensitive: False

    #: A property a stylesheet sets: its default, then the other values allowed.
    style_property icons: auto | none

    #: Another name for a child's property, read and written through.
    alias query: entry.value

    #: Override a plain class attribute the base already has.
    class default_height: 1

    #: An event class this component emits, created in the generated module.
    event Submitted

    InputLine:
        id: entry
        width: parent.width
```

- ערכי `property` הם ביטויים; הטיפוס מוסק מברירת המחדל.
- ערכי `style_property` הם ערכי גיליון סגנונות, לא Python: `auto | none`, `0`, `true`.
- היעדים של `alias` הם `id.attribute`, ברמה אחת בלבד. קישור שמוצב דרך כינוי מחושב מול הווידג'ט שמגדיר את הכינוי.
- `class` חייבת לציין תכונה שכבר קיימת במחלקת הבסיס, והערך שלה רשאי להשתמש רק בייבואים.
- `event Submitted` נותנת למחלקה רשומה ב-`emits` ושם מטפל, `on_submitted`. אירוע שהחצי של Python שולח מוצהר ב-Python, לעולם לא בשני המקומות.

## מטפלים

`on_<event>: statement` על ווידג'ט הוא מטפל של שורה אחת. הארגומנט היחיד שלו הוא `event`; הוא תמיד צורך את האירוע. מותר להשתמש ב-`await`.

```nml
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.dialog import Dialog

AskDialog(Dialog):
    buttons: "none"
    event Picked

    Button:
        id: pick
        x: 2
        y: 2
        width: 11
        height: 2
        text: "~P~ick"
        on_click: await root.emit(Picked())

    Button:
        id: later
        x: 15
        y: 2
        width: 11
        height: 2
        text: "~L~ater"
        on_click: root.close("later")
```

- שורה רשאית לטפל רק באירוע שהמחלקה של הווידג'ט שולחת (`Button` שולח `ClickEvent`, ולכן `on_click`).
- כל מה שארוך מהוראה אחת הוא מתודה בחצי של Python, שהשורה קוראת לה.
- כדי לפתוח תיבת דו-שיח ממטפל, העבירו אותה ל-`spawn`: `on_click: root.spawn(root.edit_link())`. לעולם אל תמתינו (await) לתיבת דו-שיח בתוך מטפל.

כל ילד עם `id` מקבל גם מתודה `on_<id>_<event>` עבור כל אירוע שהמחלקה שלו שולחת. המתודה שנוצרת אינה עושה דבר; דרסו אותה בחצי של Python:

```nml
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.dialog import Dialog

PathDialog(Dialog):
    Button:
        id: browse
        x: 2
        y: 2
        width: 11
        height: 2
        text: "~B~rowse"
```

```python
# path_dialog.py
from navkit.events import Event
from navml.widgets.dialog.dialog import Dialog


class PathDialog(Dialog):
    async def on_browse_click(self, event: Event) -> bool:
        self.spawn(self.browse())
        return True

    async def browse(self) -> None:
        ...
```

שורת `on_click:` מפורשת על אותו ילד מחליפה את הניתוב ל-`on_browse_click`.

## צורת הילד המוטבעת

הכותרת של ילד יכולה לשאת את המאפיינים שלו כארגומנטים בעלי שם. כל אחד מהם הופך לשורת המאפיין שהוא מייצג, כך שהתוצאה זהה לצורת הבלוק. גוף עדיין יכול לבוא אחריה.

```nml
from navml.commands import CloseWindow, ZoomWindow
from navml.widgets.menu.menu_item import MenuItem
from navml.widgets.menu.menu_line import MenuLine
from navml.widgets.menu.sub_menu import SubMenu
from navml.widgets.window import Window

ViewerWindow(Window):
    SubMenu: text='~V~iew', after='File'
        id: view_menu
        tooltip: "What the viewer shows"
        MenuItem: text='~Z~oom', command=ZoomWindow, key='Alt-Z'
        MenuLine:
        MenuItem: text='~C~lose', command=CloseWindow
            tooltip: "Close this window"
```

אסור בכותרת: `id=`, `on_*=`, והבלוקים (`style`, `keys`, `anchors`, `when`). לבלוק השורש אין צורה מוטבעת.

## `style:`

בלוק `style:` על כל ווידג'ט שהוא הוא סדרת הצהרות של גיליון סגנונות עבור אותו ווידג'ט בלבד. הוא נבדק בזמן הבנייה; `$variables` נפתרים כשהתוכנית רצה. ראו [גיליונות סגנונות](06-stylesheets.md).

```nml
from navml.widgets.dialog.static_text import StaticText

Footer:
    style:
        bg: $dialog-bg

    StaticText:
        width: parent.width
        text: "Ready"
        style:
            fg: yellow
            bold: true
```

## `keys:`

על השורש בלבד: טבלת המקשים של הרכיב, מתיאור מקש לפקודה.

```nml
from navml.commands import CloseWindow, ZoomWindow
from navml.widgets.window import Window

LogWindow(Window):
    keys:
        escape: CloseWindow
        f5: ZoomWindow
        ctrl+k z: ZoomWindow
```

`ctrl+k z` הוא אקורד: שני מקשים בזה אחר זה. ראו [אירועים, פקודות ומקשים](05-events-commands-keys.md).

## `commands:`

על השורש בלבד: הפקודות שהרכיב הזה מטפל בהן, הוראה אחת לכל אחת. שורות `enabled:` ו-`checked:` תחת פקודה אומרות מתי היא יכולה לרוץ והאם תפריט מסמן אותה.

```nml
from navml.commands import ZoomWindow
from navml.widgets.dialog.commands import Clear
from navml.widgets.dialog.input_line import InputLine
from navml.widgets.window import Window

EditorWindow(Window):
    commands:
        ZoomWindow: root.toggle_zoom()
            checked: root.zoomed
        Clear: root.entry.value = ""
            enabled: root.entry.value != ""

    InputLine:
        id: entry
        x: 1
        y: 1
        width: max(0, parent.width - 2)
```

כל שורה מתקמפלת למתודה שהפקודה נמסרת אליה (`on_zoom_window`, `on_clear`). מטפל שצריך יותר מהוראה אחת, או שחייב לסרב לפקודה, נשאר ב-Python.

## `anchors:`

היכן ווידג'ט יושב, כפי שהוא מתואר בקצוות. הבנייה הופכת אותם לקישורים של `x`/`y`/`width`/`height`.

```nml
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.list_viewer import ListViewer
from navml.widgets.dialog.static_text import StaticText

Picker:
    StaticText:
        id: heading
        anchors:
            left: 1
            right: 1
            top: 0
        text: "Pick one"

    ListViewer:
        id: list
        anchors:
            left: 1
            right: 1
            below: heading + 1
            bottom: 3

    Button:
        id: ok
        width: 11
        height: 2
        anchors:
            center: horizontal
            bottom: 0
        text: "O~K~"
```

| מפתח | משמעות |
|---|---|
| `left`, `top` | מרחק פנימה מקצה ההתחלה של ההורה |
| `right`, `bottom` | מרחק פנימה מקצה הסוף של ההורה; לבדו, הווידג'ט שומר על גודלו |
| `after: id + gap`, `below: id + gap` | במרחק כזה אחרי קצה הסוף של אח |
| `before: id + gap`, `above: id + gap` | במרחק כזה לפני קצה ההתחלה של אח |
| התחלה וסוף על אותו ציר | נמתח ביניהם |
| `fill: N` | כל ארבעת המרחקים |
| `center: horizontal`, `vertical`, `both` | ממורכז בתוך ההורה |

צד מעוגן אינו יכול להיכתב גם כשורת מאפיין. ילדים של פריסה ממוקמים על ידי הפריסה ואינם מקבלים עוגנים.

## בלוקי `when`

`when CONDITION:` מכיל שורות מאפיינים (ולכל היותר בלוק `anchors:` אחד) שמחליפות את אלה של הווידג'ט עצמו כל עוד התנאי מתקיים. כל שורה שהוא מחליף חייבת להיכתב גם מחוץ לו.

```nml
from navml.widgets.dialog.label import Label
from navml.widgets.dialog.radio_buttons import RadioButtons

Choice:
    Label:
        x: 2
        y: 1
        width: 14
        when parent.width < 60:
            y: 2
        text: "~M~ode"
        link: mode

    RadioButtons:
        id: mode
        x: 18
        y: 1
        width: max(0, parent.width - 20)
        height: 1
        when parent.width < 60:
            x: 2
            y: 3
            width: max(0, parent.width - 4)
            height: 2
        items: ["~F~ast", "~S~afe"]
```

כמה בלוקי `when`: הראשון שהתנאי שלו מתקיים גובר.

## שמות שמורים

- ל-`self`, ‏`root`, ‏`parent` ו-`event` יש משמעות בכל ביטוי; אף id, מאפיין או ייבוא אינו רשאי לקחת אותם.
- `when` היא מילת מפתח; אף מאפיין או id אינו רשאי להיקרא כך.
- כל מה שהמחולל כותב לעצמו מתחיל ב-`_`, כך שכל שם אחר פנוי.

## כיתובים מתורגמים

ליטרל מחרוזת שניתן ל-`text`, ‏`title`, ‏`label_text`, ‏`items` או `prompt` מתורגם אוטומטית ועוקב אחר החלפת שפה. מחרוזות של מאפיינים אחרים (`key:`, ‏`history_id:`) הן שמות ונשארות כפי שנכתבו. ראו [תרגום וטקסט מימין לשמאל](13-i18n.md).
