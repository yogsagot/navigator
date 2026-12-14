<!-- source: 1c0cf3dcafd1 -->
# Desktop

השכבה שהחלונות חיים עליה: `TDeskTop` של Turbo Vision, בלי הרקע שלו. הוא שומר על סדר החלונות (העליון מקבל את המקלדת), ממספר אותם מ-1 עד 9, ומריץ את פקודות החלונות: הגדלה, הבא, סגירה, פריסה, דירוג, הרשימה. שולחן עבודה אינו מצייר דבר בעצמו, כך שמה שמאחוריו נראה בין החלונות; כאן זו תבנית שולחן העבודה של DOS Navigator.

![שני חלונות חופפים על שולחן עבודה, השני מעל ופעיל](../../en/widgets/shots/desktop.svg)

## בסימון

חלונות שהוכרזו כילדים של שולחן עבודה נמצאים עליו מההתחלה, ממוספרים לפי הסדר; האחרון הוא העליון. המלבנים שלהם הם מצב שהמשתמש משנה, ולכן הם ניתנים עם `=`, אף פעם לא בקישור.

```nml
from navml.widgets.desktop import Desktop
from navml.widgets.dialog.list_viewer import ListViewer
from navml.widgets.window import Window

#: Two windows to start with.
Workspace(Desktop):
    Window:
        id: folders
        title: "Folders"
        x = 2
        y = 1
        width = 26
        height = 9

        ListViewer:
            items: ["bin", "docs", "src", "tests"]
            framed: False
            anchors:
                fill: 1

    Window:
        id: notes
        title: "Notes"
        x = 18
        y = 4
        width = 34
        height = 10

        ListViewer:
            items: ["Release on Friday", "Answer the mail", "Back up /srv"]
            framed: False
            anchors:
                fill: 1
```

מקמו את שולחן העבודה במקום שבו החלונות רשאים להיות, בדרך כלל כך שימלא את הרצועה שבין שורת תפריטים לשורת המקשים; גודלו מקושר על ידי מי שממקם אותו, וכל חלון נמשך בחזרה אל תוכו כשהוא מתכווץ.

## ב-Python

`open()` מוסיף חלון למעלה, ממספר אותו ונותן לו את המקלדת:

<!-- shot: 56x16 -->
```python
from navml.widgets.desktop import Desktop
from navml.widgets.dialog.list_viewer import ListViewer
from navml.widgets.window import Window


def example() -> Desktop:
    desktop = Desktop(width=56, height=16)
    for title, x, y, items in (("Folders", 2, 1, ["bin", "docs", "src", "tests"]),
                               ("Notes", 18, 4, ["Release on Friday", "Answer the mail", "Back up /srv"])):
        window = Window(title=title, x=x, y=y, width=34 if title == "Notes" else 26, height=10)
        lines = ListViewer(parent=window, items=items, framed=False)
        lines.pin_edges(left=1, top=1, right=1, bottom=1)
        desktop.open(window)
    return desktop
```

אחר כך, כשהיישום רץ:

```python
from navml.widgets.desktop import Desktop
from navml.widgets.window import Window

desktop = Desktop()
notes = desktop.open(Window(title="Notes", x=2, y=1, width=30, height=10))
log = desktop.open(Window(title="Log", x=10, y=4, width=30, height=10))
desktop.active_window          # log: the last opened is on top
desktop.activate(notes)        # bring it forward, with the control that had its keyboard
desktop.window_numbered(1)     # notes: Win+1, or Alt+Shift+F1
desktop.tile()                 # Window > Tile; also cascade() and close_all()
```

## מאפיינים ומתודות

| שם | מה הוא |
|---|---|
| `active_window` | החלון העליון, שמקבל את המקלדת; `None` על שולחן עבודה ריק. ריאקטיבי. |
| `open_windows` | החלונות לפי סדר הגעתם, tuple שמוחלף כשחלון נפתח או נסגר. ריאקטיבי: קשרו אליו כדי להציג אותם ברשימה. |
| `open(window)` | מניח חלון למעלה, ממספר אותו ונותן לו את המקלדת. |
| `activate(window)` | מעלה חלון ומחזיר לו את הפקד שהמקלדת הייתה אצלו לאחרונה. |
| `close_window(window)` | מוריד חלון; החלון הבא נעשה פעיל והמספרים מצטופפים. |
| `windows()` | החלונות, מלמטה למעלה. |
| `window_numbered(n)` | החלון שמספרו *n*, אם יש כזה. |
| `next_window()`, `previous_window()` | הופך את החלון הבא או הקודם לפעיל. |
| `tile()`, `cascade()`, `close_all()` | *חלון > פרוש*, *מדרג* ו*סגור הכל* של DOS Navigator. |

## אירועים ומקשים

| אירוע | מתי |
|---|---|
| `OpenedEvent` | חלון נפתח בזמן שהיישום רץ. |
| `EmptiedEvent` | החלון האחרון נסגר. |

| מקש | מה הוא עושה |
|---|---|
| Ctrl+F5 | שינוי גודל או הזזה של החלון הפעיל |
| Alt+Z | הגדלת החלון הפעיל |
| F9, Shift+F9 | החלון הבא או הקודם |
| Ctrl+F4 | סגירת החלון הפעיל |
| Alt+0, Win+0 | רשימת החלונות |
| Win+1 .. Win+9, Alt+Shift+F1 .. F9 | החלון בעל המספר הזה |

המקשים מגיעים לשולחן העבודה אחרי הילדים של החלון הפעיל עצמו, כך שחלון יכול לקחת מקש לעצמו.

## ראו גם

- [`Desktop` בתיעוד הספרייה](../../../reference/navml/widgets/desktop/desktop.md#desktop)
- [Window](window.md), [WindowList](window-list.md), [WindowStrip](window-strip.md), [WindowManagerDialog](window-manager-dialog.md)
- [חלונות ותפריטים](../10-windows-and-menus.md)
