<!-- source: 2dc25dfcc489 -->
# PopupMenu

תיבת תפריט שנפתחת לבדה, בכל מקום, ומחזירה את הפריט שנבחר: ה-`TMenuPopup` של Turbo Vision, מה ש-DOS Navigator הריץ כדי להציע את אותיות הכוננים מעל לוח. היא רצה כמו תיבת דו-שיח: `execute()` מחזיר את ה-`MenuItem` שנבחר, או None עבור Esc.

![תפריט צץ שכותרתו "Go to", ותת-התפריט Recent שלו פתוח לצדו](../../en/widgets/shots/popup-menu.svg)

הפריטים שלו לא צריכים פקודה: התפריט הצץ מחזיר את הפריט, והקורא פועל לפיו. פריט שכן נותן שם לפקודה מוצג באפור כל עוד שום דבר לא יכול להריץ אותה.

## בסימון

הפריטים הם `SubMenu`, שמוצהר כמו כל תפריט; התפריט הצץ נוצר ומורץ מ-Python:

```nml
from navml.widgets.menu.menu_item import MenuItem
from navml.widgets.menu.menu_line import MenuLine
from navml.widgets.menu.sub_menu import SubMenu

#: Where Go to can take a panel.
GoToMenu(SubMenu):
    text: "Go to"
    footer: "Ins add"
    MenuItem: text='~1~ /home/user'
    MenuItem: text='~2~ /etc'
    MenuItem: text='~3~ /var/log'
    MenuLine:
    SubMenu: text='~R~ecent'
        id: recent
        MenuItem: text='/srv/backup'
        MenuItem: text='/tmp'
```

## ב-Python

<!-- shot: 50x12 -->
```python
from navml.widgets.menu.popup_menu import PopupMenu
from navml.widgets.menu.sub_menu import SubMenu


def example() -> PopupMenu:
    menu = SubMenu()
    for key, path in enumerate(("/home/user", "/etc", "/var/log"), 1):
        menu.add_item(f"~{key}~ {path}")
    menu.add_line()
    recent = menu.add_submenu("~R~ecent")
    recent.add_item("/srv/backup")
    recent.add_item("/tmp")
    # The box's corner at 4, 1; Recent (entry 4) opened, its first entry selected.
    return PopupMenu(menu, 4, 1, title="Go to", submenu=(4, 0))
```

הריצו אותו ממשימה שהמטפל מתחיל, אף פעם לא בהמתנה (await) בתוך המטפל, וקראו את התשובה:

```python
from navml.widgets.menu.popup_menu import PopupMenu


async def go_to(app, menu, panel) -> None:
    popup = PopupMenu(menu, 4, 1, title="Go to", keys=("insert",))
    chosen = await popup.execute(app)
    if popup.pressed == "insert":
        ...                                    # Ins closed it on popup.selected
    elif chosen is not None:
        panel.path = chosen.text.split(" ", 1)[-1]
```

## מאפיינים

כולם של הבנאי: `PopupMenu(menu, x, y, *, ...)`.

| ארגומנט | ברירת מחדל | מה הוא |
|---|---|---|
| `menu` | `SubMenu` ריק | הפריטים. |
| `x`, `y` | `0`, `0` | הפינה השמאלית העליונה של התיבה על המסך; מוחזרת אל תוכו אם לא הייתה נכנסת. |
| `current` | `-1` | הפריט שנבחר כשהיא נפתחת; ‎-1 עבור הראשון שאפשר לבחור. |
| `title`, `footer` | `""` | כיתובים במסגרת העליונה והתחתונה של התיבה. |
| `behind` | `None` | הווידג'ט שנקודת המבט שלו קובעת אם הפקודה של פריט זמינה. |
| `keys` | `()` | מקשים שסוגרים את התיבה על הפריט הנבחר; `pressed` אומר איזה מהם, `selected` איפה. |
| `buttons` | `("left",)` | כפתורי העכבר שבוחרים; תפריט הקשר מוסיף `"right"`. |
| `submenu` | `None` | `(index, current)`: תת-תפריט של התיבה הראשונה שנפתח מיד, והפריט שלו שייבחר. |
| `hints` | `()` | מה ששורת המקשים אומרת כל עוד הוא פתוח, כזוגות `(label, caption)`. |
| `help_topic` | `""` | מה ש-F1 מציג כשהפריט הנבחר לא נותן שם לנושא. |

אחרי שהוא נסגר, `selected` הוא האינדקס של הפריט שהיה נבחר ו-`pressed` הוא המקש מתוך `keys` שסגר אותו, או None. תיבה גבוהה מהמסך נחתכת לגובהו ונגללת.

## מקשים

| מקש | מה הוא עושה |
|---|---|
| Up, Down, Home, End | תנועה, תוך דילוג על קווים מפרידים ומעבר מהסוף להתחלה |
| PgUp, PgDn | גובה תיבה, כשהיא נגללת |
| Enter, האות המסומנת | בחירה; תת-תפריט נפתח לצד הפריט שלו |
| Right, Left | פותח את תת-התפריט הנבחר; סוגר את התיבה העליונה |
| Esc | סוגר את התיבה העליונה; האחרונה מחזירה None |
| F1 | עזרה: ה-`help_topic` של הפריט הנבחר |

לחיצה בוחרת את מה שהכפתור משוחרר עליו; לחיצה מחוץ לכל התיבות סוגרת את התפריט הצץ.

## ראו גם

- [`PopupMenu` בתיעוד הספרייה](../../../reference/navml/widgets/menu/popup_menu/popup_menu.md#popupmenu)
- [MenuBox](menu-box.md), [ContextMenu](context-menu.md), [MenuBar](menu-bar.md)
- [חלונות ותפריטים](../10-windows-and-menus.md)
