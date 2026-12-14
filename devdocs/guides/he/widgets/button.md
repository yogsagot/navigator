<!-- source: c05477d6bb32 -->
# Button

תיבה שאפשר ללחוץ עליה, עם כיתוב ממורכז וצל של חצי בלוק: ה-`TButton` של Turbo Vision כפי ש-DOS Navigator מצייר אותו. `►` ו-`◄` מסמנים את הכפתור ש-Enter ילחץ עליו. כשלוחצים עליו, הוא מבקש את ה-`command` שלו, או שולח לחיצה (click).

![תיבת דו-שיח עם כפתור עיון ליד שדה, מעל אישור וביטול](../../en/widgets/shots/button.svg)

## בסימון

```nml
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.field import Field

#: Pick a directory to copy into.
TargetDialog(Dialog):
    modal_width: 50
    modal_height: 10
    title: "Copy"

    Field:
        id: target
        y: 2
        anchors:
            left: 2
            right: 2
        label_text: "~T~o"
        label_width: 4

    Button:
        id: browse
        x: 2
        y: 4
        width: 14
        height: 2
        text: "~B~rowse..."
        on_click: root.close("browse")
```

כפתור גבוה שתי שורות (הפנים שלו והצל שלו) ורחב בעמודה אחת מהפנים שלו. `on_click:` הוא מטפל בשורה אחת; כשאין שורה כזאת, לחיצה על ילד שיש לו `id` מגיעה לחצי ה-Python בתור `on_<id>_click`:

```python
from navkit.events import Event
from navml.widgets.dialog.dialog import Dialog


class TargetDialog(Dialog):
    async def on_browse_click(self, event: Event) -> bool:
        self.target.value = "/srv/backup/"
        return True
```

## ב-Python

<!-- shot: 56x12 -->
```python
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.field import Field


def example() -> Dialog:
    dialog = Dialog(title="Copy", modal_width=50, modal_height=10)
    target = Field(parent=dialog, x=2, y=2, width=46, label_text="~T~o", label_width=4)
    target.value = "/srv/backup/"
    Button("~B~rowse...", parent=dialog, x=2, y=4, width=14, height=2)
    return dialog
```

כפתור שמריץ פקודה במקום לשלוח לחיצה מקבל אותה בתור `command=`: מחלקת פקודה או מופע שלה, שמתבקשת כפי שמקש או פריט תפריט היו מבקשים אותה.

## מאפיינים

| מאפיין | ברירת מחדל | מה הוא |
|---|---|---|
| `text` | `""` | הכיתוב, עם רצף `~A~` אחד שמסמן את האות שלוחצת עליו. |
| `default` | `False` | האם Enter לוחץ על הכפתור הזה מכל מקום בתיבת הדו-שיח. אחד בכל תיבה. |
| `command` | `None` | מחלקת פקודה או מופע שלה לבקש כשלוחצים עליו; `None` שולח לחיצה במקום. |
| `flat` | `False` | מצויר בלי הצל, והפנים ממלאים את המלבן: כפתור קטן בשורה אחת ליד שורת קלט. |
| `down` | `False` | האם הוא מצויר לחוץ: מוחזק תחת העכבר או תחת Space. |

## אירועים ומקשים

| אירוע | מתי |
|---|---|
| `ClickEvent` (`on_click`) | נלחץ ב-Enter, ב-Space, ב-Alt+האות שלו או בלחיצת עכבר, ואין לו `command` |

| מקש | מה הוא עושה |
|---|---|
| Enter, Space | לוחץ עליו; Space לוחץ כשמשחררים אותו |
| Alt+letter | מעביר אליו את המקלדת ולוחץ, מכל מקום בתיבת הדו-שיח |
| Left, Up, Right, Down | מעביר את המקלדת לכפתור השכן בשורה |

הלחיצה מגיעה כשמשחררים את לחצן העכבר מעליו. הרמז (tooltip) שלו מציינת את המקשים שלוחצים עליו.

## ראו גם

- [`Button` בתיעוד הספרייה](../../../reference/navml/widgets/dialog/button/button.md#button)
- [ButtonRow](button-row.md), [Dialog](dialog.md)
- [תיבות דו-שיח ופקדים](../09-dialogs-and-controls.md), [אירועים, פקודות ומקשים](../05-events-commands-keys.md)
