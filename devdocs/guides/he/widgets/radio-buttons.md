<!-- source: 6d035ea79436 -->
# RadioButtons

עמודה של אפשרויות שבדיוק אחת מהן נבחרת: ה-`TRadioButtons` של Turbo Vision. ה-`value` שלה הוא האינדקס של האפשרות הנבחרת. זהו [Cluster](cluster.md), כמו [CheckBoxes](check-boxes.md).

![שלושה כפתורי רדיו בתיבת דו-שיח, השני נבחר](../../en/widgets/shots/radio-buttons.svg)

## בסימון

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.label import Label
from navml.widgets.dialog.radio_buttons import RadioButtons

#: How to sort.
SortDialog(Dialog):
    modal_width: 36
    modal_height: 10
    title: "Sort"

    Label:
        x: 2
        y: 2
        width: 10
        text: "~S~ort by"
        link: order

    RadioButtons:
        id: order
        x: 13
        y: 2
        height: 3
        anchors:
            right: 2
        items: ["~N~ame", "Si~z~e", "~D~ate"]
```

## ב-Python

<!-- shot: 42x12 -->
```python
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.label import Label
from navml.widgets.dialog.radio_buttons import RadioButtons


def example() -> Dialog:
    dialog = Dialog(title="Sort", modal_width=36, modal_height=10)
    order = RadioButtons(parent=dialog, x=13, y=2, width=21, height=3,
                         items=["~N~ame", "Si~z~e", "~D~ate"], value=1)
    Label(parent=dialog, x=2, y=2, width=10, text="~S~ort by", link=order)
    return dialog
```

קראו את התשובה כאינדקס או ככיתוב שלה:

```python
from navml.widgets.dialog.radio_buttons import RadioButtons

order = RadioButtons(items=["~N~ame", "Si~z~e", "~D~ate"], value=2)
assert order.value == 2 and order.choice == "Date"
```

## מאפיינים

| מאפיין | ברירת מחדל | מה הוא |
|---|---|---|
| `items` | `[]` | הכיתובים, כל אחד עם אות `~A~` אופציונלית. |
| `value` | `0` | האינדקס של הפריט הנבחר. |
| `sel` | `0` | הפריט שהמקלדת עליו; כאן הזזתו בוחרת גם את הפריט. |
| `enable_mask` | `-1` | הפריטים שאפשר לבחור, ביט לכל אחד; ביט כבוי מאפיר את הפריט. |
| `tooltips` | `[]` | הרמז של כל פריט, בהתאמה ל-`items`. |
| `choice` | | הכיתוב הנבחר, בלי סימן ה-`~` שלו (לקריאה בלבד). |

שורות שה-`height` לא מכיל ממשיכות בעמודה נוספת.

## מקשים

| מקש | מה הוא עושה |
|---|---|
| Up, Down, Home, End | תנועה, ובחירת הפריט שאליו עברו |
| Left, Right | העמודה הבאה, כשיש כמה |
| Space | בוחר את הפריט |
| Alt+אות, אות | בוחר את הפריט שהכיתוב שלו מסמן אותה |

לחיצה בוחרת את הפריט שמתחת לסמן העכבר.

## ראו גם

- [`RadioButtons` בתיעוד הספרייה](../../../reference/navml/widgets/dialog/radio_buttons/radio_buttons.md#radiobuttons)
- [CheckBoxes](check-boxes.md), [ChoiceField](choice-field.md), [Cluster](cluster.md)
- [תיבות דו-שיח ופקדים](../09-dialogs-and-controls.md)
