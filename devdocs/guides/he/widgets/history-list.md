<!-- source: 712ab3f62a2c -->
# HistoryList

רשימת השורות שהוקלדו קודם, שנפתחת מעל שורת קלט בעזרת הכפתור `▐↓▌` שלצדה: ה-`THistory` וה-`THistoryWindow` של Turbo Vision. אתם ממקמים את הכפתור, `History`; הרשימה, `HistoryList`, היא מה שהוא פותח. כל הכפתורים שנותנים את אותו `history_id` חולקים רשימה אחת, שנשמרת במסד הנתונים בין הפעלות.

![תיבת דו-שיח "Find" שההיסטוריה שלה פתוחה מעל השורה, והסמן על הרשומה השנייה](../../en/widgets/shots/history-list.svg)

## בסימון

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.history import History
from navml.widgets.dialog.input_line import InputLine
from navml.widgets.dialog.label import Label

#: Ask what to look for, offering what was looked for before.
FindDialog(Dialog):
    modal_width: 44
    modal_height: 12
    title: "Find"

    Label:
        x: 2
        y: 2
        width: 20
        text: "~T~ext to find"
        link: text

    InputLine:
        id: text
        x: 3
        y: 3
        anchors:
            right: 6

    History:
        link: text
        history_id: "find"
        y: 3
        width: 3
        anchors:
            right: 3
```

הכפתור בא מיד אחרי השורה שלו ונותן לה שם בעזרת `link`. [Field](field.md) הוא כותרת, שורה והכפתור הזה באחד: `history_id: "find"` על שדה הוא כל מה שצריך.

## ב-Python

<!-- shot: 48x14 -->
```python
from navml.history import HISTORY
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.history import History
from navml.widgets.dialog.input_line import InputLine
from navml.widgets.dialog.label import Label


def example() -> Dialog:
    for earlier in ("TODO", "def render", "class Widget", "import asyncio"):
        HISTORY.add("find", earlier)          # newest first: "import asyncio" on top
    dialog = Dialog(title="Find", modal_width=44, modal_height=12)
    text = InputLine(parent=dialog, x=3, y=3, width=35, value="on_key")
    Label(parent=dialog, x=2, y=2, width=20, text="~T~ext to find", link=text)
    History(parent=dialog, x=38, y=3, width=3, link=text, history_id="find")
    return dialog
```

`HISTORY` הוא המאגר שכל כפתור משתמש בו: `add(id, text)` מוסיף שורה בראש (רשימה שומרת עשרים, החדשה ראשונה), `entries(id)` קורא רשימה בחזרה, `remove` ו-`clear` שוכחים. את הרשימה שבתמונה פתח `History.open()`, כמו ש-Down בשורה עושה. הוא רשם קודם את ה-`on_key` של השורה עצמה, ולכן הרשימה נפתחת על הרשומה השנייה, זו שלפניה.

אין צורך לעשות דבר נוסף כדי לזכור את מה שמוקלד: אישור התיבה רושם כל שורה שיש לה היסטוריה, וביטולה אינו רושם דבר. קראו ל-`button.record()` כדי לעשות זאת בעצמכם.

### רשימה קבועה במקום

כפתור שקיבל `choices` פותח אותן במקום היסטוריה: רשימה שהתוכנית מעבירה, למשל המשתמשים שאפשר להעביר אליהם קובץ. הוא אינו רושם דבר, נפתח על הרשומה שהשורה כבר מחזיקה, והקלדה מחפשת בו.

```python
from navml.widgets.dialog.history import History
from navml.widgets.dialog.input_line import InputLine

owner = InputLine(x=3, y=3, width=20, value="root")
users = History(x=23, y=3, width=3, link=owner, choices=["root", "daemon", "www-data", "nobody"])
```

## מאפיינים

`History`, הכפתור:

| מאפיין | ברירת מחדל | מה הוא |
|---|---|---|
| `link` | `None` | ה-[InputLine](input-line.md) שאת הטקסט שלו הוא זוכר ומחליף. |
| `history_id` | `""` | איזו רשימה; כל הכפתורים שנותנים את אותו מזהה חולקים אותה. |
| `choices` | `[]` | רשימה קבועה לפתוח במקום ההיסטוריה, כשאינה ריקה. |

`store` הוא ה-`HistoryStore` שהוא קורא, `HISTORY` אלא אם תוכנית מעבירה אחר. ה-`HistoryList` שהוא פותח הוא [ListViewer](list-viewer.md) רחב מהשורה בעמודה אחת מכל צד ובגובה שמונה שורות, חתוך לגבולות התיבה.

## אירועים ומקשים

| מקש | מה הוא עושה |
|---|---|
| Down בשורה, או לחיצה על `▐↓▌` | רושם את השורה ופותח את הרשימה |
| Enter, לחיצה כפולה | שם את הרשומה בשורה, מסומנת כולה, כך שהקלדה מחליפה אותה |
| Esc | סוגר את הרשימה; השורה נשארת כפי שהייתה |
| Del | שוכח את הרשומה שמתחת לסמן (בהיסטוריה בלבד) |
| הקלדה | מחפשת ברשימת `choices`: הרשומה הראשונה שמתחילה כך |

## ראו גם

- [`History` ו-`HistoryList` בתיעוד הספרייה](../../../reference/navml/widgets/dialog/history/history.md#history)
- [Field](field.md), [InputLine](input-line.md), [ListViewer](list-viewer.md)
- [מסד הנתונים](../12-database.md)
