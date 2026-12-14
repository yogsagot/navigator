<!-- source: ab11515117ab -->
# CheckBoxes

עמודה של תיבות הפעלה/כיבוי בלתי תלויות: `TCheckBoxes` של Turbo Vision. ה-`value` שלה הוא מספר אחד, ביט לכל פריט, כך ששלוש תיבות שהראשונה והאחרונה בהן מסומנות נקראות `0b101`. זהו [Cluster](cluster.md), כמו [RadioButtons](radio-buttons.md).

![שלוש תיבות סימון בתיבת דו-שיח: הראשונה והאחרונה מסומנות, האמצעית במצב מעורב](../../en/widgets/shots/check-boxes.svg)

## בסימון

```nml
from navml.widgets.dialog.check_boxes import CheckBoxes
from navml.widgets.dialog.dialog import Dialog

#: How to copy.
CopyOptions(Dialog):
    modal_width: 40
    modal_height: 10
    title: "Copy"

    CheckBoxes:
        id: options
        x: 2
        y: 2
        height: 3
        anchors:
            right: 2
        items: ["Copy ~a~ccess rights", "Follow ~l~inks", "~V~erify the copy"]
        tooltips: ["Keep the files' modes and owners", "", "Read each file back after writing it"]
```

את הסימונים מאתחלים מ-Python, כמספר: `dialog.options.value = 0b101`.

## ב-Python

<!-- shot: 46x12 -->
```python
from navml.widgets.dialog.check_boxes import CheckBoxes
from navml.widgets.dialog.dialog import Dialog


def example() -> Dialog:
    dialog = Dialog(title="Copy", modal_width=40, modal_height=10)
    CheckBoxes(parent=dialog, x=2, y=2, width=36, height=3,
               items=["Copy ~a~ccess rights", "Follow ~l~inks", "~V~erify the copy"],
               value=0b101, mixed=0b010)
    return dialog
```

קוראים את התוצאה לפי ביט או לפי כיתוב:

```python
from navml.widgets.dialog.check_boxes import CheckBoxes

options = CheckBoxes(items=["Copy ~a~ccess rights", "Follow ~l~inks"], value=0b01)
assert options.chosen(0) and not options.chosen(1)
assert options.checked == ("Copy access rights",)
```

`mixed` מציג תיבה כ-`[?]`, לא מסומנת ולא ריקה: תיבת דו-שיח אחת על כמה דברים שאינם מסכימים ביניהם. ביט כזה כבוי ב-`value`. לחיצה מעבירה אותו למצב מסומן; ביט שנמצא ב-`tristate` יכול לחזור שוב ל-`[?]`.

## מאפיינים

| מאפיין | ברירת מחדל | מה הוא |
|---|---|---|
| `items` | `[]` | הכיתובים, כל אחד עם אות `~A~` אופציונלית. |
| `value` | `0` | התיבות המסומנות, ביט *i* לפריט *i*. |
| `mixed` | `0` | התיבות שמוצגות `[?]`. |
| `tristate` | `0` | התיבות שלחיצה יכולה להחזיר ל-`[?]`. |
| `sel` | `0` | הפריט שהמקלדת עומדת עליו; הזזתו אינה מסמנת דבר. |
| `enable_mask` | `-1` | הפריטים שאפשר לשנות, ביט לכל אחד; ביט כבוי מאפיר את הפריט. |
| `tooltips` | `[]` | הרמז (tooltip) של כל פריט, בהתאמה ל-`items`. |
| `checked` | | הכיתובים המסומנים בלי סימני ה-`~` שלהם (לקריאה בלבד). |

שורות שאינן נכנסות ב-`height` ממשיכות בעמודה נוספת. הסימנים נקבעים לפי `--marks` של היישום (`[X]`, `[■]`...), או לפי מאפיין הסגנון `look`.

## מקשים

| מקש | מה הוא עושה |
|---|---|
| Up, Down, Home, End | מעבר בין הפריטים |
| Left, Right | העמודה הבאה, כשיש כמה |
| Space | סימון או ביטול סימון של הפריט |
| Alt+אות, אות | סימון או ביטול סימון של הפריט שהכיתוב שלו מסמן את האות |

לחיצת עכבר מסמנת את הפריט שמתחת לסמן.

## ראו גם

- [`CheckBoxes` בתיעוד הספרייה](../../../reference/navml/widgets/dialog/check_boxes/check_boxes.md#checkboxes)
- [RadioButtons](radio-buttons.md), [Cluster](cluster.md), [GroupBox](group-box.md)
- [תיבות דו-שיח ופקדים](../09-dialogs-and-controls.md)
