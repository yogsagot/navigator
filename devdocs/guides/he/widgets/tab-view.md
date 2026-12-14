<!-- source: 3fe14bd186e9 -->
# TabView

עמודים מאחורי שורה של לשוניות, עמוד אחד מוצג בכל פעם: תיבת דו-שיח שמחזיקה כמה קבוצות של הגדרות. כל ילד הוא עמוד, והכיתוב של הלשונית שלו הוא ה-`title` של העמוד. `TabPage` הוא העמוד שאינו יותר מזה: מכל עם כותרת שהפקדים שלו שומרים על המזהים של התיבה.

![תיבת דו-שיח עם שלוש לשוניות, והעמוד General שלה מוצג](../../en/widgets/shots/tab-view.svg)

## בסימון

```nml
from navml.widgets.dialog.check_boxes import CheckBoxes
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.field import Field
from navml.widgets.dialog.tab_page import TabPage
from navml.widgets.dialog.tab_view import TabView

#: Options, a page to a group.
OptionsDialog(Dialog):
    modal_width: 50
    modal_height: 13
    title: "Options"

    TabView:
        id: tabs
        y: 1
        height: 8
        anchors:
            left: 0
            right: 0
        tooltips: ["How it starts", "What it shows", "Where files go"]

        TabPage:
            id: general
            title: "General"

            CheckBoxes:
                id: startup
                x: 2
                y: 2
                height: 2
                anchors:
                    right: 2
                items: ["~R~estore the desktop", "~S~how the clock"]

        TabPage:
            id: display
            title: "Display"

        TabPage:
            id: paths
            title: "Paths"

            Field:
                id: temp
                x: 2
                y: 2
                anchors:
                    right: 2
                label_text: "~T~emporary"
                label_width: 11
```

השורה הראשונה של עמוד היא קו הבסיס של הלשוניות: פרסו את הפקדים שלו מ-`y: 1` ומטה, כמו בתיבת דו-שיח שהשורה הראשונה שלה היא המסגרת. כל מזהה שייך לתיבה, בכל עמוד שהוא נמצא (`dialog.temp.value`).

## ב-Python

<!-- shot: 56x16 -->
```python
from navml.widgets.dialog.check_boxes import CheckBoxes
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.tab_page import TabPage
from navml.widgets.dialog.tab_view import TabView


def example() -> Dialog:
    dialog = Dialog(title="Options", modal_width=50, modal_height=13)
    tabs = TabView(parent=dialog, x=0, y=1, width=50, height=8)
    general = TabPage(parent=tabs, title="General")
    CheckBoxes(parent=general, x=2, y=2, width=44, height=2,
               items=["~R~estore the desktop", "~S~how the clock"], value=0b10)
    TabPage(parent=tabs, title="Display")
    TabPage(parent=tabs, title="Paths")
    return dialog
```

כל ווידג'ט יכול להיות עמוד: רכיב משלו עם מאפיין `title` עובד בדיוק כמו `TabPage`. החליפו עמודים עם `tabs.select(index)`, אף פעם לא בהצבה ל-`current`: `select` גם מסתיר את האחרים ומעביר את המקלדת.

## מאפיינים

| מאפיין | ברירת מחדל | מה הוא |
|---|---|---|
| `current` | `0` | האינדקס של העמוד המוצג. שנו אותו עם `select()`. |
| `side` | `"top"` | `top`: לשוניות ממוסגרות מעל העמוד; `left`: עמודת לשוניות לצדו; `simple`: כיתובים חשופים מעל קו. |
| `tooltips` | `[]` | הרמז של כל לשונית, בהתאמה לעמודים. |
| `joins_frame` | `False` | האם הקצוות של הרצועה מונחים על המסגרת של ההורה ופוגשים אותה בצורת T. |
| `TabPage.title` | `""` | הכיתוב על הלשונית של העמוד. |

מאפייני סגנון: `border` (`single`) ללשוניות ולקו הבסיס; החלקים `::tab`, `::selected`, `::arrow` ו-`::current`.

| מתודה | מה היא עושה |
|---|---|
| `select(index)` | מציגה רק את העמוד *index* ומעבירה אליו את המקלדת |
| `pages` | העמודים, לפי סדר הלשוניות |
| `page_of(widget)` | העמוד שווידג'ט נמצא בו |

## מקשים

| מקש | מה הוא עושה |
|---|---|
| Ctrl+PgDn, Ctrl+PgUp | העמוד הבא או הקודם, מכל מקום בעמוד (גם Ctrl+Tab, Ctrl+Shift+Tab) |
| PgDn, PgUp | אותו דבר, אלא אם הפקד שהמקלדת אצלו מקבל אותם |
| Left, Right, Home, End | כשהמקלדת על הרצועה: לשונית אחרת |
| Tab | מהרצועה אל תוך העמוד, למקום שבו המקלדת הייתה בו לאחרונה |

הרצועה אחרונה בסדר המעבר ב-Tab של התיבה, אחרי הכפתורים שלה. לחיצה על לשונית בוחרת אותה; לשוניות שלא נכנסות נגללות בין `←` ל-`→`.

## ראו גם

- [`TabView` בתיעוד הספרייה](../../../reference/navml/widgets/dialog/tab_view/tab_view.md#tabview)
- [`TabPage` בתיעוד הספרייה](../../../reference/navml/widgets/dialog/tab_page/tab_page.md#tabpage)
- [TabStrip](tab-strip.md), [Dialog](dialog.md), [StackLayout](stack-layout.md)
