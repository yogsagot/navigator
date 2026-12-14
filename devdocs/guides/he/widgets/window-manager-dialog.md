<!-- source: 52603f794f43 -->
# WindowManagerDialog

*חלון > רשימה* (Alt+0): ה-*מנהל חלונות* של DOS Navigator. היא מציגה את החלונות של [Desktop](desktop.md), העליון ראשון, ב-[WindowList](window-list.md); אישור מחזיר את החלון שמתחת לסמן, סגור סוגר את החלון הזה ונשאר פתוח כל עוד נשארו חלונות.

![ה-Windows Manager מציג שלושה חלונות](../../en/widgets/shots/window-manager-dialog.svg)

שולחן העבודה פותח אותה בעצמו עבור הפקודה `WindowManager` (Alt+0, Win+0) ומביא לחזית את החלון שנבחר, כך שיישום בדרך כלל לא צריך יותר מהמקש.

## בסימון

מסמך נגזר ממנה כדי לשנות את מה שהיא אומרת או את דף העזרה שכפתור העזרה שלה מבקש; בחצי הכתוב ביד הרשימה היא `windows` והכפתורים הם `pick`, `shut`, `abandon` ו-`helper`:

```nml
from navml.widgets.window_manager import WindowManagerDialog

#: The Windows Manager, pointing F1 at the application's own page.
AppWindowManager(WindowManagerDialog):
    title: "Windows"
    help_topic: "windows.md"
```

## ב-Python

<!-- shot: 74x17 -->
```python
from navml.widgets import Desktop, Window
from navml.widgets.window_manager import WindowManagerDialog


def example() -> WindowManagerDialog:
    desktop = Desktop(width=80, height=23)
    for title in ("Notes", "Log", "Bookmarks"):
        desktop.open(Window(title=title, width=30, height=8))
    return WindowManagerDialog(desktop)
```

הריצו אותה כמו כל תיבת דו-שיח, ממשימה שהמטפל מתחיל, אף פעם לא בהמתנה (await) בתוך המטפל:

```python
from navml.widgets.window_manager import WindowManagerDialog


async def pick_window(app, desktop) -> None:
    chosen = await WindowManagerDialog(desktop).execute(app)
    if chosen is not None:
        desktop.activate(chosen)
```

## מאפיינים

| שם | מה הוא |
|---|---|
| `desktop` | שולחן העבודה שהחלונות שלו מוצגים; הארגומנט של הבנאי. |
| `windows` | ה-[WindowList](window-list.md). |
| `refresh()` | מציג שוב את החלונות הגלויים של שולחן העבודה, העליון ראשון. |
| `accept()` | החלון שמתחת לסמן: התשובה של התיבה. |
| `close_selected()` | סוגר את החלון שמתחת לסמן, ושואל קודם אם הוא חייב. |

זו [Dialog](dialog.md) בגודל 70 על 14, וכל מלבן בה כמו במקור. סגור מוצג באפור כל עוד החלון שמתחת לסמן אינו `closable`, והתיבה נסגרת כשהחלון האחרון נסגר.

## מקשים

| מקש | מה הוא עושה |
|---|---|
| Enter, Alt+K | מחזיר את החלון שמתחת לסמן |
| Alt+L | סוגר את החלון הזה |
| 1 .. 9 | מחזיר את החלון בעל המספר הזה |
| Esc | ביטול |
| Alt+H | עזרה: הפקודה `Help` של היישום |

## ראו גם

- [`WindowManagerDialog` בתיעוד הספרייה](../../../reference/navml/widgets/window_manager/window_manager.md#windowmanagerdialog)
- [WindowList](window-list.md), [Window](window.md), [Desktop](desktop.md), [Dialog](dialog.md)
- [חלונות ותפריטים](../10-windows-and-menus.md)
