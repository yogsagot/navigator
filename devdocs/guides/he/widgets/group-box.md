<!-- source: 9e5d10a7bc22 -->
# GroupBox

מסגרת יחידה עם כותרת סביב פקדים קשורים, כפי ש*מידע מערכת* של DOS Navigator צייר את התיבות שלו: התצוגה הממוסגרת של Turbo Vision עם תווית בשורה העליונה שלה. היא אף פעם לא מקבלת את המקלדת; הפקדים שבתוכה מקבלים.

![תיבת קבוצה בשם Options סביב שתי תיבות סימון](../../en/widgets/shots/group-box.svg)

## בסימון

הילדים ממוקמים בקואורדינטות של התיבה עצמה; המסגרת תופסת את השורה והעמודה החיצוניות בכל צד, כך שהתא הפנוי הראשון הוא `x: 1`, `y: 1`.

```nml
from navml.widgets.dialog.check_boxes import CheckBoxes
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.group_box import GroupBox

#: Choose how to search.
SearchDialog(Dialog):
    modal_width: 40
    modal_height: 10
    title: "Search"

    GroupBox:
        x: 2
        y: 2
        height: 4
        anchors:
            right: 2
        title: "~O~ptions"

        CheckBoxes:
            id: options
            x: 1
            y: 1
            height: 2
            anchors:
                right: 1
            items: ["~C~ase sensitive", "~W~hole words"]
```

## ב-Python

<!-- shot: 44x12 -->
```python
from navml.widgets.dialog.check_boxes import CheckBoxes
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.group_box import GroupBox


def example() -> Dialog:
    dialog = Dialog(title="Search", modal_width=40, modal_height=10)
    box = GroupBox(parent=dialog, x=2, y=2, width=36, height=4, title="~O~ptions")
    CheckBoxes(parent=box, x=1, y=1, width=34, height=2, items=["~C~ase sensitive", "~W~hole words"])
    return dialog
```

## מאפיינים

| מאפיין | ברירת מחדל | מה הוא |
|---|---|---|
| `title` | `""` | הכיתוב על הקצה העליון, שני תאים פנימה, עם רווח משני צדיו; קטע `~A~` מצויר בצבע קיצור הדרך. ריק: אין כיתוב. |

| מאפיין סגנון | ברירת מחדל | מה הוא |
|---|---|---|
| `border` | `single` | התווים של המסגרת: אחת מערכות תווי המסגרת (`single`, `double`...). |

החלקים שלה הם `title` ו-`shortcut`, כדי שגיליון סגנונות יצבע את הכיתוב ואת האות המסומנת שלו.

## ראו גם

- [`GroupBox` בתיעוד הספרייה](../../../reference/navml/widgets/dialog/group_box/group_box.md#groupbox)
- [Dialog](dialog.md), [CheckBoxes](check-boxes.md), [RadioButtons](radio-buttons.md)
- [גיליונות סגנונות](../06-stylesheets.md)
