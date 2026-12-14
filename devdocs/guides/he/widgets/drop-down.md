<!-- source: ea6e78e6edaf -->
# DropDown

התיבה שכפתור מפיל מעל שורה של תיבת דו-שיח: ממוסגרת, מטילה צל, מונחת מעל התיבה כמודאלית, ומוסרת שוב ב-Esc, בבחירה או בלחיצה מחוץ לה. זה לא ווידג'ט שמציבים, אלא הבסיס המשותף לשלוש התיבות הנפתחות של הספרייה -- [HistoryList](history-list.md) (רשימה), ה-`Calendar` של [DateButton](date-button.md) (חודש) וה-`TimePicker` של [TimeButton](time-button.md) (לוח שעון) -- והבסיס של תיבה נפתחת משלכם.

![שדה בחירה שרשימת המשתמשים שלו נפתחה מעל התיבה](../../en/widgets/shots/drop-down.svg)

## בסימון

תיבה נפתחת אף פעם לא מוצהרת: מוצהר הכפתור שמפיל אותה. כאן ה-`▐↓▌` של [ChoiceField](choice-field.md) מפיל `HistoryList` של ה-`choices` שלו:

```nml
from navml.widgets.dialog.choice_field import ChoiceField
from navml.widgets.dialog.dialog import Dialog

#: Give a file to another user.
OwnerDialog(Dialog):
    modal_width: 40
    modal_height: 11
    title: "Owner"

    ChoiceField:
        id: owner
        y: 2
        anchors:
            left: 2
            right: 2
        label_text: "~O~wner"
        label_width: 8
        choices: ["root", "daemon", "www-data", "nobody", "backup"]
```

## ב-Python

<!-- shot: 46x13 -->
```python
from navml.widgets.dialog.choice_field import ChoiceField
from navml.widgets.dialog.dialog import Dialog


def example() -> Dialog:
    dialog = Dialog(title="Owner", modal_width=40, modal_height=11)
    owner = ChoiceField(parent=dialog, x=2, y=2, width=36, label_text="~O~wner", label_width=8)
    owner.choices = ["root", "daemon", "www-data", "nobody", "backup"]
    owner.value = "www-data"
    dialog.owner = owner
    return dialog
```

`dialog.owner.entry.drop()` מפיל אותה מהקוד, כמו שעושים מקש או לחיצה על השורה.

## תיבה נפתחת משלכם

ערבבו את `DropDown` אחרי ה-view שהיא, מקמו אותה עם `pin_rect` בקואורדינטות של המסך והעבירו אותה ל-`overlay` של היישום. `close()` מסיר אותה:

```python
from navkit.widget import Widget
from navml.widgets.dialog.drop_down import DropDown
from navml.widgets.dialog.list_viewer import ListViewer


class ColourList(ListViewer, DropDown):
    """The sixteen colour names, dropped under a line; Enter puts one in it."""

    def __init__(self, line: Widget, **kwargs) -> None:
        super().__init__(**kwargs)
        self.line = line

    async def choose(self) -> bool:
        if self.selected is not None:
            self.line.value = self.selected
        self.close()
        return True


def drop_colours(line: Widget) -> None:
    box = ColourList(line, items=["black", "blue", "green", "cyan"])
    x, y = line.offset()
    box.pin_rect(x + line.x - 1, y + line.y + 1, line.width + 2, 6)
    line.application.overlay(box)
```

## מאפיינים

| מאפיין | ברירת מחדל | מה הוא |
|---|---|---|
| `close_on_outside_click` | `True` | האם לחיצה מחוץ לה סוגרת אותה, כמו Esc. |
| `shadow` | `True` | מטילה צל של חלון (תכונת מחלקה). |

היא מודאלית מההתחלה: המקלדת נשארת בה עד שהיא נסגרת.

## מקשים

| מקש | מה הוא עושה |
|---|---|
| Esc | סוגר אותה בלי לבחור דבר |
| Enter, לחיצה כפולה | בחירה (ה-`choose()` של ה-view עצמו) |

המקשים של ה-view עצמו קודמים: `HistoryList` זז בחיצים ומחפש תוך כדי הקלדה.

## ראו גם

- [`DropDown` בתיעוד הספרייה](../../../reference/navml/widgets/dialog/drop_down/drop_down.md#dropdown)
- [HistoryList](history-list.md), [ChoiceField](choice-field.md), [DateButton](date-button.md), [TimeButton](time-button.md)
- [תיבות דו-שיח ופקדים](../09-dialogs-and-controls.md)
