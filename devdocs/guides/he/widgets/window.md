<!-- source: 7ab097e11283 -->
# Window

חלון ממוסגר על [Desktop](desktop.md) שהמשתמש יכול לגרור, לשנות את גודלו, להגדיל ולסגור: ה-`TWindow` של Turbo Vision. חלונות חופפים זה לזה; העליון פעיל ומחזיק במקלדת.

![חלון בשם "Bookmarks" שמכיל רשימה](../../en/widgets/shots/window.svg)

## בסימון

```nml
from navml.commands import CloseWindow
from navml.widgets.dialog.list_viewer import ListViewer
from navml.widgets.window import Window

#: A list of bookmarks, in a window of its own.
BookmarkWindow(Window):
    title: "Bookmarks"
    help_topic: "bookmarks.md"
    x = 10
    y = 3
    width = 40
    height = 12
    min_width: 24
    first_focus: list

    keys:
        escape: CloseWindow

    ListViewer:
        id: list
        framed: False
        anchors:
            fill: 1
```

המלבן הוא מצב: גרירה, שינוי גודל והגדלה מציבים ערכים ב-`x`, `y`, `width` ו-`height`, ולכן תנו להם ערכי התחלה עם `=`, ואף פעם לא קישור.

## ב-Python

<!-- shot: 50x12 -->
```python
from navml.widgets.dialog.list_viewer import ListViewer
from navml.widgets.window import Window


def example() -> Window:
    window = Window(title="Bookmarks", x=5, y=1, width=40, height=10, min_width=24)
    places = ListViewer(parent=window, framed=False)
    places.pin_edges(left=1, right=1, top=1, bottom=1)   # markup's `anchors: fill: 1`
    places.items = ["/home/user", "/etc", "/var/log", "/srv/backup", "/tmp"]
    window.first_focus = places
    return window
```

חלון מוצג בפתיחה שלו על שולחן עבודה, שנותן לו מספר, שם אותו למעלה ונותן לו את המקלדת:

```python
from navml.widgets import Desktop, Window

desktop = Desktop()
notes = desktop.open(Window(title="Notes", x=2, y=1, width=30, height=10))
notes.move_to(4, 2)       # kept on the desktop
notes.resize_to(36, 12)   # kept above min_width and min_height
notes.toggle_zoom()       # fill the desktop, or go back
notes.close()             # off the desktop; the next one is activated
```

## מאפיינים

| מאפיין | ברירת מחדל | מה הוא |
|---|---|---|
| `title` | `""` | מוצגת ממורכזת על הקצה העליון. |
| `number` | `0` | המקום שלו ב-Win+1 .. Win+9 ובפס החלונות; שולחן העבודה נותן אותו. |
| `closable` | `True` | האם הסמל `[■]` מצויר וסוגר אותו. |
| `zoomable` | `True` | האם הסמל `[↑]` מצויר ולחיצה כפולה על הכותרת מגדילה. |
| `resizable` | `True` | האם הפינה הימנית התחתונה היא ידית לשינוי גודל. |
| `tileable` | `True` | האם *חלון > פרוש* ו-*מדרג* מסדרים אותו. |
| `min_width`, `min_height` | `16`, `6` | הגודל הקטן ביותר ששינוי גודל יכול לתת לו. |
| `zoomed` | `False` | ממלא את כל שולחן העבודה; מתחלף ב-`toggle_zoom()`, ואף פעם לא מקושר. |
| `first_focus` | `None` | הפקד שהמקלדת עוברת אליו בכל פעם שהחלון נעשה פעיל. |
| `local_menu` | `None` | התפריט שלחיצה ימנית או Shift+F10 פותחים מעליו; ראו [ContextMenu](context-menu.md). |
| `help_topic` | `""` | מה F1 מראה כל עוד הוא פעיל. |

חלון שיש לו מה להפסיד מחזיר `True` מ-`must_ask()` ושואל ב-`ask_to_close()`; סמל הסגירה, Ctrl+F4, *סגור הכל* והיציאה מהיישום עוברים דרכן.

## מקשים

המקשים של שולחן העבודה פועלים על החלון הפעיל:

| מקש | מה הוא עושה |
|---|---|
| Ctrl+F5 | גודל ומיקום: החצים מזיזים, Shift+חצים משנים גודל, Enter שומר, Esc מבטל |
| Alt+Z | מגדיל, או מחזיר לקודם |
| F9, Shift+F9 | החלון הבא או הקודם |
| Ctrl+F4 | סוגר |
| Alt+0 | רשימת החלונות ([WindowManagerDialog](window-manager-dialog.md)) |
| Alt+Shift+F1 .. F9 | החלון בעל המספר הזה |

גרירה של הכותרת מזיזה אותו, גרירה של הידית משנה את גודלו, לחיצה על `[■]` סוגרת אותו.

## ראו גם

- [`Window` בתיעוד הספרייה](../../../reference/navml/widgets/window/window.md#window)
- [Desktop](desktop.md), [WindowStrip](window-strip.md), [WindowManagerDialog](window-manager-dialog.md)
- [חלונות ותפריטים](../10-windows-and-menus.md)
