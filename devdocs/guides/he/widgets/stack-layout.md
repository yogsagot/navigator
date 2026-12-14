<!-- source: 420e7b47ef62 -->
# StackLayout

כל ילד על פני כל השטח, אחד מעל השני. סדר הילדים הוא סדר הערימה: הראשון מצויר ראשון. הפריסה עצמה לא מציירת כלום. כדי להראות שכבה אחת בכל פעם, קשרו את ה-`visible` של האחרות; כאן כפתורי הרדיו בוחרים איזו רשימה הערימה מראה.

![תיבת דו-שיח עם שני כפתורי רדיו מעל רשימה: הערימה מראה את הרשימה שהכפתור הראשון בוחר](../../en/widgets/shots/stack-layout.svg)

## בסימון

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.list_viewer import ListViewer
from navml.widgets.dialog.radio_buttons import RadioButtons
from navml.widgets.layout.stack_layout import StackLayout

#: One list or the other, in the same place.
ViewDialog(Dialog):
    modal_width: 40
    modal_height: 14
    title: "View"
    buttons: "ok"

    RadioButtons:
        id: view
        x: 2
        y: 2
        width: 36
        height: 1
        items: ["~F~olders", "F~i~les"]

    StackLayout:
        x: 2
        y: 4
        width: 36
        height: 5

        ListViewer:
            items: ["bin", "docs", "src"]
            visible: view.value == 0

        ListViewer:
            items: ["LICENSE", "Makefile", "README.md"]
            visible: view.value == 1
```

## ב-Python

`bind` הוא מה ששורת סימון כמו `visible: view.value == 0` מתקמפלת אליו:

<!-- shot: 46x16 -->
```python
from navkit.reactive import bind
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.list_viewer import ListViewer
from navml.widgets.dialog.radio_buttons import RadioButtons
from navml.widgets.layout.stack_layout import StackLayout


def example() -> Dialog:
    dialog = Dialog(title="View", buttons="ok", modal_width=40, modal_height=14)
    view = RadioButtons(parent=dialog, x=2, y=2, width=36, height=1, items=["~F~olders", "F~i~les"])
    stack = StackLayout(parent=dialog, x=2, y=4, width=36, height=5)
    folders = ListViewer(parent=stack, items=["bin", "docs", "src"])
    files = ListViewer(parent=stack, items=["LICENSE", "Makefile", "README.md"])
    folders.visible = bind(lambda w: view.value == 0)
    files.visible = bind(lambda w: view.value == 1)
    return dialog
```

שכבה מוסתרת יוצאת מהציור ומסדר ה-Tab, כך שהמקלדת מגיעה תמיד רק לזו שמוצגת.

## מאפיינים

לפריסה אין מאפיינים משלה, והרמזים `basis` ו-`grow` של הילדים שלה מתעלמים מהם: לשכבה אין חלק לבקש. כל ילד גלוי מקבל את כל המלבן של הפריסה.

## ראו גם

- [`StackLayout` בתיעוד הספרייה](../../../reference/navml/widgets/layout/stack_layout/stack_layout.md#stacklayout)
- [TabView](tab-view.md), שמראה עמוד אחד בכל פעם מאחורי לשוניות
- [DockLayout](dock-layout.md), [GridLayout](grid-layout.md), [HorizontalLayout](horizontal-layout.md)
- [ערכים ריאקטיביים](../04-reactive.md)
