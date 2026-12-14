<!-- source: bb334b16b18d -->
# Control

הבסיס של כל מה שתיבת דו-שיח יכולה להעביר אליו את המקלדת: ה-view של Turbo Vision שיכול לקבל מיקוד. `Control` הוא [Widget](widget.md) שמקבל מיקוד אלא אם הוא מושבת, עונה לאות `~X~` שלו ומקבל את המאפיינים שהוא מצהיר עליהם כארגומנטים בשם של הבנאי. גזרו ממנו תת-מחלקה לפקד שאין בספרייה.

![תיבת דו-שיח עם בורר כמות הבנוי על Control, וכפתור OK](../../en/widgets/shots/control.svg)

## בסימון

החצי של הסימון של פקד מצהיר מה הוא מחזיק; איך הוא מצויר ומה המקשים עושים שייך לחצי הכתוב ביד (`stepper.py` לצד `stepper.nml`):

```nml
from navml.widgets.dialog.control import Control

#: A number changed with the arrows, between two bounds.
Stepper(Control):
    class default_height: 1

    #: The caption, with its ~letter~.
    property text: ""
    property value: 1
    property minimum: 0
    property maximum: 99
```

כשמציבים אותו בתיבת דו-שיח הוא ככל פקד אחר: `Stepper:` עם `text: "~Q~uantity"` ו-`value: 3`, וסדר ה-Tab של התיבה, האות שלו ו-`disabled` עובדים מיד.

## ב-Python

<!-- shot: 40x10 -->
```python
from navkit.events import KeyEvent
from navkit.reactive import reactive
from navkit.screen import Surface
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.control import Control
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.static_text import draw_caption


class Stepper(Control):
    """A number changed with the arrows, between two bounds."""

    text: str = reactive("")
    value: int = reactive(1)
    minimum: int = reactive(0)
    maximum: int = reactive(99)

    parts = ("shortcut", "value")
    default_height = 1

    def render(self, surface: Surface) -> None:
        surface.fill(0, 0, self.width, self.height, " ", self.style)
        used = draw_caption(surface, 0, 0, self.text, self.style, self.part_style("shortcut"))
        surface.draw_text(used + 1, 0, f" ◄ {self.value:>2} ► ", self.part_style("value"))

    async def on_key(self, event: KeyEvent) -> bool:
        if self.inert:
            return False
        if event.key in ("left", "-"):
            self.value = max(self.minimum, self.value - 1)
        elif event.key in ("right", "plus"):
            self.value = min(self.maximum, self.value + 1)
        else:
            return False
        return True


def example() -> Dialog:
    dialog = Dialog(title="Order", buttons="none", modal_width=34, modal_height=8)
    Stepper(parent=dialog, x=3, y=2, width=24, text="~Q~uantity", value=3, maximum=10)
    Button("~O~K", parent=dialog, x=11, y=4, width=10, height=2, default=True)
    return dialog
```

`take_declared` הוא מה שמאפשר ל-`Stepper(value=3)` לעבוד: כל ערך ריאקטיבי שהמחלקה מצהירה עליו הוא ארגומנט בשם. הפקד הראשון בתיבה מקבל את המקלדת, ולכן בתמונה הבורר נמצא במיקוד.

גיליון סגנונות מעצב אותו לפי שם המחלקה שלו, החלקים שלו והמצבים שלו (המשתנים של ערכת הצבעים עצמה שומרים אותו במראה של התיבה):

```nss
Stepper                  { fg: $dialog-label-normal-fg; bg: $dialog-label-normal-bg }
Stepper::shortcut        { fg: $dialog-label-shortcut-fg }
Stepper::value           { fg: $dialog-input-normal-fg; bg: $dialog-input-normal-bg }
Stepper:focused::value   { fg: $dialog-input-selected-fg; bg: $dialog-input-selected-bg }
```

## מה הוא מוסיף ל-Widget

| שם | מה הוא |
|---|---|
| `accepts_focus` | תכונת מחלקה: האם הוא היה מקבל את המקלדת אילו היה זמין. `False` ב-[Label](label.md). |
| `disabled` | מוציא אותו מסדר ה-Tab ומאפיר אותו; `inert` אמת כל עוד הוא או אחד מאבותיו מושבת. |
| `can_focus` | קשור ל-`accepts_focus and not inert`: קראו אותו, אל תציבו בו ערך. |
| `key` | מה שהוא עורך, לפי שם, בשביל עמוד שמאתחל ואוסף את הפקדים שלו לפיו. |
| `shortcut` | מחושב: ה-`~letter~` של ה-`text` שלו, באות קטנה, או `""`. |
| `shortcut_match(letter)` | האם האות מגיעה אליו עכשיו. |
| `activate(letter)` | מה האות עושה: מעבירה אליו את המיקוד, אלא אם תת-מחלקה קובעת יותר (כפתור נלחץ). |
| `on_mouse_click` | מעביר אליו את המיקוד בלחיצה שמאלית ולא תופס דבר: קראו לו ראשון מתוך דריסה. |

`parse_shortcut("~O~K")` נותן `("OK", 0, "o")`; `shortcut_runs` ו-`draw_caption` מציירים כיתוב עם האות שלו מודגשת בקריאה אחת.

## ראו גם

- [`Control` בתיעוד הספרייה](../../../reference/navml/widgets/dialog/control/control.md#control)
- [Cluster](cluster.md), הפקד שמאחורי תיבות סימון וכפתורי רדיו
- [Widget](widget.md), ו-[תיבות דו-שיח ופקדים](../09-dialogs-and-controls.md)
