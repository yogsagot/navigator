<!-- source: cb0792a55b81 -->
# ContextMenu

התפריט של ווידג'ט עצמו, שנפתח במקום שבו המשתמש מצביע עליו: לחיצה ימנית, מקש Menu או Shift+F10. סטייה מהמקור: ל-DOS Navigator ול-Turbo Vision לא היה כזה. שני חלקים: `ContextMenu`, [SubMenu](menu-bar.md#submenu-menuitem-ו-menuline) שמוצהר כילד של הווידג'ט שהוא שייך לו ואף פעם לא מצטרף לשורת התפריט; ו-`ContextMenuHost`, ה-mixin שפותח אותו ב-[PopupMenu](popup-menu.md) ומריץ מהמארח את הפקודה שנבחרה.

![רשימה בחלון ותפריט ההקשר שלה פתוח מעל שורה](../../en/widgets/shots/context-menu.svg)

## בסימון

[Window](window.md) לא צריך mixin: ה-`local_menu` שלו הוא התפריט שהוא פותח. ציינו שם ילד `ContextMenu`, או `SubMenu` ששורת התפריט מראה גם היא, כך ששתיהן יהיו רשימה אחת:

```nml
from navml.commands import CloseWindow, NextWindow, ZoomWindow
from navml.widgets.menu.context_menu import ContextMenu
from navml.widgets.menu.menu_item import MenuItem
from navml.widgets.menu.menu_line import MenuLine
from navml.widgets.window import Window

#: A window whose right click offers its own commands.
NotesWindow(Window):
    title: "Notes"
    local_menu: notes_menu

    ContextMenu:
        id: notes_menu
        MenuItem: text='~Z~oom', command=ZoomWindow
        MenuItem: text='~N~ext', command=NextWindow
        MenuLine:
        MenuItem: text='~C~lose', command=CloseWindow
```

ל-[InputLine](input-line.md) יש משלו *גזור*, *העתק*, *הדבק*, *נקה* ו-*בחר הכל*.

## ב-Python

כל ווידג'ט אחר משלב את `ContextMenuHost` ומחזיק ילד `ContextMenu`:

<!-- shot: 46x12 -->
```python
from navml.widgets import ContextMenu, ContextMenuHost, ListViewer, Window
from navml.widgets.dialog.commands import ClipboardCopy, SelectAll


class FileList(ContextMenuHost, ListViewer):
    def __init__(self, **kwargs) -> None:
        super().__init__(**kwargs)
        menu = ContextMenu(parent=self)
        menu.add_item("~C~opy", ClipboardCopy, "Ctrl-Ins")
        menu.add_line()
        menu.add_item("Select ~a~ll", SelectAll)

    def prepare_context(self, x: int, y: int) -> None:
        index = self.index_at(x, y)          # move to the row clicked first
        if index is not None:
            self.cursor = index


def example() -> Window:
    window = Window(title="Files", x=2, y=1, width=36, height=10)
    files = FileList(parent=window, framed=False)
    files.pin_edges(left=1, right=1, top=1, bottom=1)
    files.items = ["notes.txt", "report.pdf", "photo.jpg", "backup.tar"]
    window.first_focus = files
    return window
```

הפקודה שנבחרה רצה מהמארח, לא ממה שהחזיק במקלדת, כך שהמטפלים `on_*` של המארח וה-`commands:` שלו הם שעונים לה.

## ה-hooks

מארח יכול לדרוס את אלה; לכל אחד יש ברירת מחדל.

| מתודה | ברירת מחדל | מה היא |
|---|---|---|
| `context_menu()` | הילד `ContextMenu` הגלוי הראשון | התפריט להראות עכשיו, או None כשאין. דרסו אותה כדי לבנות תפריט שתלוי במה שמתחת למצביע. |
| `prepare_context(x, y)` | כלום | מזיזה את הסמן של המארח עצמו אל מקום הלחיצה, לפני שהתיבה נפתחת. |
| `context_point()` | מתחת לסמן הטקסט, אחרת `(1, 1)` | איפה המקלדת פותחת את התיבה. |
| `context_focus` | `True` | האם פתיחת התפריט נותנת למארח את המקלדת. |

מארח שנותן ללחצן הימני משמעות אחרת מחזיר None מ-`context_menu()` עבור לחיצה.

קוד אחר מוסיף פריטים לכל מארח של מחלקה בעזרת `contribute(HostClass, add)`, כש-`add(host, menu)` מוסיף אותם; הם מוסרים שוב כשהתיבה נסגרת, ו-`withdraw()` מבטל את התרומה.

## מקשים

| מקש | מה הוא עושה |
|---|---|
| לחיצה ימנית | מכין במקום המצביע, ואז פותח שם את התפריט |
| Menu, Shift+F10 | הפקודה `ShowContextMenu`: פותחת אותו ב-`context_point()` |

בתוך התיבה המקשים הם של [PopupMenu](popup-menu.md), וגם הלחצן הימני בוחר.

## ראו גם

- [`ContextMenu` בתיעוד הספרייה](../../../reference/navml/widgets/menu/context_menu/context_menu.md#contextmenu), [`ContextMenuHost`](../../../reference/navml/widgets/menu/context_menu/context_menu.md#contextmenuhost)
- [PopupMenu](popup-menu.md), [MenuBox](menu-box.md), [Window](window.md)
- [חלונות ותפריטים](../10-windows-and-menus.md)
