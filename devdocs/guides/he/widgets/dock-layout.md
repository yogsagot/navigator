<!-- source: c47ab470ac06 -->
# DockLayout

ילדים שמעוגנים אל הקצוות, ומה שנשאר באמצע מתמלא. כל ילד אומר היכן בעזרת רמז הסגנון `dock` שלו, ובאיזה עובי בעזרת ה-`basis` שלו. הפריסה עצמה אינה מציירת דבר; כאן היא מחזיקה שתי רשימות ושתי שורות טקסט בתוך תיבת דו-שיח.

![תיבת דו-שיח עם שורה מעוגנת למעלה, שורה למטה, רשימה משמאל ורשימה שממלאת את השאר](../../en/widgets/shots/dock-layout.svg)

## בסימון

הרמזים נכתבים בבלוק ה-`style:` של הילד. ילדי הקצוות חותכים את הרצועות שלהם ממה שנשאר, לפי סדר הופעתם, כך שה-`top` הראשון הוא העליון ביותר, ו-`left` שבא אחריו מתחיל מתחתיו.

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.list_viewer import ListViewer
from navml.widgets.dialog.static_text import StaticText
from navml.widgets.layout.dock_layout import DockLayout

#: A browser: folders on the left, their files filling the rest.
BrowseDialog(Dialog):
    modal_width: 50
    modal_height: 15
    title: "Browse"
    buttons: "ok"

    DockLayout:
        x: 2
        y: 2
        width: 46
        height: 8

        StaticText:
            text: "/home/user"
            style:
                dock: top
                basis: 1

        StaticText:
            text: "3 folders, 4 files"
            style:
                dock: bottom
                basis: 1

        ListViewer:
            id: folders
            items: ["bin", "docs", "src"]
            style:
                dock: left
                basis: 14

        ListViewer:
            id: files
            items: ["LICENSE", "Makefile", "README.md", "setup.cfg"]
```

## ב-Python

אותם רמזים ניתנים ב-`merge_style`, כמיפוי או כמחרוזת הצהרות:

<!-- shot: 56x17 -->
```python
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.list_viewer import ListViewer
from navml.widgets.dialog.static_text import StaticText
from navml.widgets.layout.dock_layout import DockLayout


def example() -> Dialog:
    dialog = Dialog(title="Browse", buttons="ok", modal_width=50, modal_height=15)
    dock = DockLayout(parent=dialog, x=2, y=2, width=46, height=8)
    path = StaticText(parent=dock, text="/home/user")
    path.merge_style({"dock": "top", "basis": 1})
    count = StaticText(parent=dock, text="3 folders, 4 files")
    count.merge_style("dock: bottom; basis: 1")
    folders = ListViewer(parent=dock, items=["bin", "docs", "src"])
    folders.merge_style({"dock": "left", "basis": 14})
    ListViewer(parent=dock, items=["LICENSE", "Makefile", "README.md", "setup.cfg"])  # fills the rest
    return dialog
```

## רמזים, שנקראים מכל ילד

| רמז | ברירת מחדל | מה הוא |
|---|---|---|
| `dock` | `fill` | `top`, `bottom`, `left`, `right`, `fill` או `none`. |
| `basis` | `0` | עובי הילד לאורך הקצה שלו: שורות עבור `top` ו-`bottom`, עמודות עבור `left` ו-`right`. |

- כל ילד `fill` מקבל **אותו** מלבן שנשאר, כך שכמה כאלה הם שכבות, המאוחר מצויר מעל המוקדם; הם ממוקמים אחרי כל הקצוות, בלי קשר למקום שבו הם מופיעים בין הילדים.
- `none` משאיר את הגאומטריה של הילד כמו שהיא: לדבר שצף מעל השאר.
- ילד מוסתר אינו מקבל רצועה, והאחרים תופסים את מקומו.

לפריסה אין מאפיינים משלה.

## ראו גם

- [`DockLayout` בתיעוד הספרייה](../../../reference/navml/widgets/layout/dock_layout/dock_layout.md#docklayout)
- [StackLayout](stack-layout.md), [HorizontalLayout](horizontal-layout.md), [VerticalLayout](vertical-layout.md), [GridLayout](grid-layout.md)
- [תיבות דו-שיח ופקדים](../09-dialogs-and-controls.md#פריסות)
