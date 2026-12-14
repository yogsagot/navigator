<!-- source: ff1567019586 -->
# ChoiceLine

שורה שבוחרים לתוכה ואף פעם לא מקלידים בה: הטקסט שלה יכול לבוא רק מרשימה קבועה, שהכפתור `▐↓▌` שלצדה פותח. היא נראית ומקבלת את המיקוד כמו [InputLine](input-line.md), כך ששגיאת הקלדה אינה אפשרית. רוב תיבות הדו-שיח משתמשות בה דרך [ChoiceField](choice-field.md), שמוסיף את הכיתוב ואת הכפתור.

![שורת בחירה שמכילה "root", עם כפתור הפתיחה שלה](../../en/widgets/shots/choice-line.svg)

## בסימון

הרשימה שייכת לכפתור, `History` שקיבל `choices` ומקושר לשורה:

```nml
from navml.widgets.dialog.choice_line import ChoiceLine
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.history import History
from navml.widgets.dialog.label import Label

#: Give a file to another user.
OwnerDialog(Dialog):
    modal_width: 40
    modal_height: 8
    title: "Owner"

    Label:
        x: 2
        y: 2
        width: 8
        text: "~O~wner"
        link: owner

    ChoiceLine:
        id: owner
        x: 11
        y: 2
        width: 24

    History:
        x: 35
        y: 2
        width: 3
        height: 1
        link: owner
        choices: ["root", "daemon", "www-data", "nobody"]
```

## ב-Python

<!-- shot: 46x10 -->
```python
from navml.widgets.dialog.choice_line import ChoiceLine
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.history import History
from navml.widgets.dialog.label import Label


def example() -> Dialog:
    dialog = Dialog(title="Owner", modal_width=40, modal_height=8)
    owner = ChoiceLine(parent=dialog, x=11, y=2, width=24, value="root")
    History(parent=dialog, x=35, y=2, width=3, height=1, link=owner,
            choices=["root", "daemon", "www-data", "nobody"])
    Label(parent=dialog, x=2, y=2, width=8, text="~O~wner", link=owner)
    return dialog
```

`owner.drop()` פותח את הרשימה מהקוד; `owner.value` הוא הבחירה.

## מאפיינים

`ChoiceLine` אינו מוסיף מאפיין על אלה של [InputLine](input-line.md): `value` הוא הטקסט, אחד מה-`choices` של הכפתור או הערך שאיתו אותחל. הרשימה היא ה-`choices` של ה-`History` המקושר.

## מקשים

| מקש | מה הוא עושה |
|---|---|
| כל מקש מלבד אלה שלהלן, כולל Enter | פותח את הרשימה; מקש של תו מדפיס גם מתחיל בה חיפוש, כך ש-`ro` נוחת על `root` |
| Tab, Shift+Tab, Esc, Alt+אות | מושארים לתיבת הדו-שיח |
| Up, Down | מושארים לתיבת הדו-שיח |

גם לחיצת עכבר פותחת את הרשימה; הדבקה נדחית. ברשימה הפתוחה, Enter או לחיצה כפולה לוקחים את הרשומה, ו-Esc משאיר את השורה כפי שהייתה.

## ראו גם

- [`ChoiceLine` בתיעוד הספרייה](../../../reference/navml/widgets/dialog/choice_line/choice_line.md#choiceline)
- [ChoiceField](choice-field.md), [HistoryList](history-list.md), [DropDown](drop-down.md)
- [תיבות דו-שיח ופקדים](../09-dialogs-and-controls.md)
