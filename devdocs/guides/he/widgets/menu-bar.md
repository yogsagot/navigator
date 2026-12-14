<!-- source: ca34f140d756 -->
# MenuBar

שורת התפריטים לאורך החלק העליון של המסך: ה-`TMenuBar` של Turbo Vision. F10 או Alt+אות פותחים תפריט. התפריטים שלה הם [SubMenus](#submenu-menuitem-ו-menuline); כל אחד מהם מחזיק פריטים, קווים מפרידים ותתי-תפריטים נוספים.

![שורת תפריטים שהתפריט File שלה פתוח](../../en/widgets/shots/menu-bar.svg)

## בסימון

תפריטים נכתבים כעץ. הצורה המוטבעת משאירה כל פריט בשורה אחת:

```nml
from navml.commands import CascadeWindows, CloseWindow, NextWindow, TileWindows, ZoomWindow
from navml.widgets.menu.menu_bar import MenuBar
from navml.widgets.menu.menu_item import MenuItem
from navml.widgets.menu.menu_line import MenuLine
from navml.widgets.menu.sub_menu import SubMenu

#: The application's menu.
MainMenu(MenuBar):
    SubMenu: text='~F~ile'
        id: file
        MenuItem: text='~O~pen...', key='F3'
        MenuItem: text='~S~ave', key='F2'
        MenuLine:
        MenuItem: text='E~x~it', key='Alt-X'
    SubMenu: text='~W~indow'
        id: window
        tooltip: "Arrange and switch windows"
        MenuItem: text='~Z~oom', command=ZoomWindow
        MenuItem: text='~N~ext', command=NextWindow
        MenuLine:
        MenuItem: text='~T~ile', command=TileWindows
        MenuItem: text='C~a~scade', command=CascadeWindows
        MenuLine:
        MenuItem: text='~C~lose', command=CloseWindow
```

תנו לכל תת-תפריט `id`: כך Python מוצא אותו (`main_menu.window`). הפריטים של File עדיין לא נותנים שם לפקודה, ולכן הם מוצגים באפור: תנו לכל אחד את ה-`command=` של פקודה שהיישום שלכם מטפל בה, כמו בדוגמת ה-Python שלמטה.

## ב-Python

ל-`MenuBar` ול-`SubMenu` יש אותן מתודות לבנייה ולשינוי של תפריטים. עוגן (`before=`, `after=`) הוא פריט, הכיתוב האנגלי שלו בלי טילדות, או פקודה.

<!-- shot: 60x10 -->
```python
from navkit.commands import Command
from navml.commands import NextWindow, ZoomWindow
from navml.widgets.menu.menu_bar import MenuBar


class Open(Command):
    title = "Open"


class Save(Command):
    title = "Save"


class SaveAs(Command):
    title = "Save as"


class Exit(Command):
    title = "Exit"


def example() -> MenuBar:
    bar = MenuBar(width=60, height=1)
    file = bar.add_submenu("~F~ile")
    file.add_item("~O~pen...", Open, key="F3")
    file.add_item("~S~ave", Save, key="F2")
    file.add_line()
    file.add_item("E~x~it", Exit, key="Alt-X")
    file.add_item("Save ~a~s...", SaveAs, after="Save")
    window = bar.add_submenu("~W~indow")
    window.add_item("~Z~oom", ZoomWindow)
    window.add_item("~N~ext", NextWindow)
    return bar
```

פריט זמין כל עוד משהו ביישום יכול להריץ את הפקודה שלו: בלוק `commands:`, או מטפל `on_<command>` בווידג'ט שבמיקוד או באחד מההורים שלו.

אפשר לשנות פריטים בזמן שהיישום רץ:

```python
from navml.widgets.menu.menu_bar import MenuBar

bar = MenuBar()
file = bar.add_submenu("~F~ile")
file.add_item("~O~pen", key="F3")
file.add_item("~Q~uit")
file.entry("Open").disabled = True    # greyed whatever its command says
file.entry("Quit").hidden = True      # left out of the box
file.remove_entry("Open")
```

## SubMenu, MenuItem ו-MenuLine

| ווידג'ט | מה הוא | השורות שלו |
|---|---|---|
| `SubMenu` | תיבת תפריט, בשורת התפריטים או בתוך תפריט אחר | `text`, `id`, `tooltip`, `help_topic`; `after`/`before` כשחלון מוסיף אותו לשורת התפריטים |
| `MenuItem` | פריט אחד שמבקש פקודה | `text`, `command`, `key`, `tooltip`, `help_topic`, `ticked` |
| `MenuLine` | קו מפריד | אין |

- פריט שאף אחד לא יכול להריץ את הפקודה שלו כרגע מוצג באפור; פריט בלי `command` תמיד אפור בשורת תפריטים (ב-[PopupMenu](popup-menu.md) הוא מוחזר כתשובה במקום זאת).
- `key` מוצג רק כל עוד אף טבלת מקשים לא קושרת את הפקודה; מקש קשור נקרא מתוך הקישור.
- ✓ ליד פריט הוא `checks()` של הפקודה; `ticked: True` מסמן אותו בכל מקרה.

## מקשים

| מקש | מה הוא עושה |
|---|---|
| F10 | פותח את התפריט הראשון |
| Alt+אות | פותח את התפריט שהכיתוב שלו מסמן את האות הזאת |
| Left, Right | התפריט הסמוך |
| Up, Down, Home, End | תנועה בתפריט הפתוח |
| Enter, אות | מריץ את הפריט המודגש, או את המסומן |
| Esc | סוגר את התפריט |

## ראו גם

- [`MenuBar` בתיעוד הספרייה](../../../reference/navml/widgets/menu/menu_bar/menu_bar.md#menubar)
- [MenuBox](menu-box.md), [PopupMenu](popup-menu.md), [ContextMenu](context-menu.md)
- [חלונות ותפריטים](../10-windows-and-menus.md)
