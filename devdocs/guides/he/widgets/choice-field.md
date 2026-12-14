<!-- source: 5cc31465d886 -->
# ChoiceField

כיתוב, [ChoiceLine](choice-line.md) והכפתור `▐↓▌` שפותח את האפשרויות שלה, בשורה אחת: [Field](field.md) שהערך שלו יכול להיות רק אחד מרשימה קבועה. סימון בלבד, `HorizontalLayout` של שלושה.

![שני שדות בחירה בתיבת דו-שיח, בעלים "root" וקבוצה "staff"](../../en/widgets/shots/choice-field.svg)

## בסימון

```nml
from navml.widgets.dialog.choice_field import ChoiceField
from navml.widgets.dialog.dialog import Dialog

#: Give a file to another user and group.
OwnerDialog(Dialog):
    modal_width: 44
    modal_height: 10
    title: "Owner"

    ChoiceField:
        id: owner
        y: 2
        anchors:
            left: 2
            right: 2
        label_text: "~O~wner"
        label_width: 8
        choices: ["root", "daemon", "www-data", "nobody"]

    ChoiceField:
        id: group
        y: 4
        anchors:
            left: 2
            right: 2
        label_text: "~G~roup"
        label_width: 8
        choices: ["root", "staff", "users"]
```

## ב-Python

<!-- shot: 50x12 -->
```python
from navml.widgets.dialog.choice_field import ChoiceField
from navml.widgets.dialog.dialog import Dialog


def example() -> Dialog:
    dialog = Dialog(title="Owner", modal_width=44, modal_height=10)
    owner = ChoiceField(parent=dialog, x=2, y=2, width=40, label_text="~O~wner", label_width=8)
    owner.choices = ["root", "daemon", "www-data", "nobody"]
    owner.value = "root"
    group = ChoiceField(parent=dialog, x=2, y=4, width=40, label_text="~G~roup", label_width=8)
    group.choices = ["root", "staff", "users"]
    group.value = "staff"
    return dialog
```

`value` ו-`choices` הם כינויים (aliases) של אלה של השורה ושל הכפתור, כך שהקוד הקורא אף פעם לא צריך להיכנס פנימה: `dialog.owner.value`. כינוי מגיע אל היעד שלו רק אחרי שהשדה בנה את הילדים שלו, ולכן הציבו אותם אחרי שבניתם אותו, ולא כארגומנטים של הבנאי.

## מאפיינים

| מאפיין | ברירת מחדל | מה הוא |
|---|---|---|
| `label_text` | `""` | הכיתוב, עם אות `~A~` אחת שמעבירה את המיקוד לשורה. |
| `label_width` | `12` | העמודות שהכיתוב תופס לפני השורה. |
| `value` | `""` | הטקסט שבשורה: אחד מ-`choices`, או מה שהוזן בה בהתחלה. |
| `choices` | `[]` | מה שהכפתור פותח. |
| `key` | `""` | מה הוא עורך, לפי שם, עבור דף שממלא את השדות שלו ואוסף אותם. |

הוא בגובה שורה אחת; אל תכתבו תחתיו `height: 1`. הילדים הם `caption`, `entry` ו-`history`.

## מקשים

כמו של [ChoiceLine](choice-line.md): כל מקש מלבד Tab, Shift+Tab, Esc, Up, Down ו-Alt+letter פותח את הרשימה, ומקש של תו מדפיס מחפש בה. Alt עם האות של הכיתוב מעביר את המקלדת לשורה.

## ראו גם

- [`ChoiceField` בתיעוד הספרייה](../../../reference/navml/widgets/dialog/choice_field/choice_field.md#choicefield)
- [ChoiceLine](choice-line.md), [Field](field.md), [DropDown](drop-down.md)
- [תיבות דו-שיח ופקדים](../09-dialogs-and-controls.md)
