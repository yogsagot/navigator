<!-- source: 4d80a046ef86 -->
# WindowList

רשימה שהשורות שלה הן חלונות: ה-`TWindowList` של DOS Navigator, הרשימה שבתוך [מנהל חלונות](window-manager-dialog.md). כל שורה היא מספר החלון וה-`list_name()` שלו; הסמן נמצא על החלון שעליו פועלים, כך שלא צריך לשמור רשימה מקבילה מסונכרנת.

![רשימה של שלושה חלונות בתיבת דו-שיח, כל אחד עם המספר שלו](../../en/widgets/shots/window-list.svg)

## בסימון

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.window_list import WindowList

#: Pick one of the open windows.
PickWindowDialog(Dialog):
    modal_width: 40
    modal_height: 12
    title: "Go to window"

    WindowList:
        id: windows
        x: 2
        y: 2
        height: 5
        anchors:
            right: 2
        on_chosen: root.close(event.node)
```

הרשימה מתמלאת מ-Python: `dialog.windows.show(desktop.windows())`.

## ב-Python

<!-- shot: 46x14 -->
```python
from navml.widgets import Desktop, Window
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.window_list import WindowList


def example() -> Dialog:
    desktop = Desktop(width=80, height=23)
    for title in ("Notes", "Log", "Bookmarks"):
        desktop.open(Window(title=title, width=30, height=8))
    dialog = Dialog(title="Go to window", modal_width=40, modal_height=12)
    windows = WindowList(parent=dialog, x=2, y=2, width=36, height=5)
    windows.show(list(reversed(desktop.windows())))   # top first
    return dialog
```

`show(windows)` מציג אותם ברשימה, ושואל כל חלון חדש פעם אחת על ה-`list_name()` שלו; חלון שהשם שלו ריק נשאר בחוץ. `selected` הוא החלון שתחת הסמן.

## מאפיינים

`WindowList` הוא [ListViewer](list-viewer.md); ה-`items` שלו הם החלונות.

| מאפיין | ברירת מחדל | מה הוא |
|---|---|---|
| `items` | `[]` | החלונות ברשימה; נקבעים דרך `show()`. |
| `cursor` | `0` | השורה שהסמן נמצא עליה. |
| `selected` | | החלון שתחת הסמן, או None. |

## אירועים ומקשים

| מקש | מה הוא עושה |
|---|---|
| Up, Down, PgUp, PgDn, Home, End | מזיזים את הסמן |
| Enter, לחיצה כפולה | שולחים `ChosenEvent`, וה-`node` שלו הוא החלון |
| 1 .. 9 | בוחרים מיד את החלון בעל המספר הזה |

## ראו גם

- [`WindowList` בתיעוד הספרייה](../../../reference/navml/widgets/window_list/window_list.md#windowlist)
- [WindowManagerDialog](window-manager-dialog.md), [ListViewer](list-viewer.md), [Window](window.md)
- [חלונות ותפריטים](../10-windows-and-menus.md)
