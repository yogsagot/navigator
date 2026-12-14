<!-- source: ca7062c22550 -->
# MenuBox

תפריט פתוח אחד: עמודה ממוסגרת של פריטים שאחד מהם נבחר, מצוירת כפי ש-`TMenuBox.Draw` של Turbo Vision מצייר אותה. [MenuBar](menu-bar.md) מפיל תיבה כזאת מתחת לכיתוב שלו ו-[PopupMenu](popup-menu.md) פותח אחת בכל מקום; `MenuBox` הוא מה שהם מציירים, ואין לו מקשים משלו.

![תיבת תפריט שכותרתה "Edit", הפריט השני נבחר ואחד אפור](../../en/widgets/shots/menu-box.svg)

יישום יוצר תיבה בעצמו לעתים רחוקות: הוא כותב את ה-[SubMenu](menu-bar.md#submenu-menuitem-ו-menuline) ומניח לשורת תפריטים או לתפריט צץ לפתוח אותו. צרו אחת ישירות כדי לצייר תפריט שלא מקבל את המקלדת, למשל תצוגה מקדימה.

## בסימון

מה שתיבה מציגה הם הפריטים של `SubMenu`; את התיבה עצמה יוצר מי שפותח אותה:

```nml
from navml.widgets.dialog.commands import ClipboardCopy, ClipboardCut, ClipboardPaste
from navml.widgets.menu.menu_item import MenuItem
from navml.widgets.menu.menu_line import MenuLine
from navml.widgets.menu.sub_menu import SubMenu

#: The entries an Edit box shows.
EditMenu(SubMenu):
    text: "~E~dit"
    MenuItem: text='Cu~t~', command=ClipboardCut
    MenuItem: text='~C~opy', command=ClipboardCopy
    MenuItem: text='~P~aste', command=ClipboardPaste
```

## ב-Python

<!-- shot: 32x10 -->
```python
from navml.widgets.dialog.commands import ClipboardCopy, ClipboardCut, ClipboardPaste, SelectAll
from navml.widgets.menu.menu_box import MenuBox
from navml.widgets.menu.sub_menu import SubMenu


def example() -> MenuBox:
    menu = SubMenu(text="~E~dit")
    menu.add_item("Cu~t~", ClipboardCut, key="Shift-Del")
    menu.add_item("~C~opy", ClipboardCopy, key="Ctrl-Ins")
    menu.add_item("~P~aste", ClipboardPaste, key="Shift-Ins").disabled = True
    menu.add_line()
    menu.add_item("Select ~a~ll", SelectAll)
    box = MenuBox(menu, title="Edit")
    width, height = MenuBox.measure(menu, title="Edit")
    box.pin_rect(2, 1, width, height)    # a box keeps the size it is opened with
    box.current = 1
    return box
```

`MenuBox.measure(menu)` הוא ה-`(width, height)` שתיבה עבור *menu* תופסת: הפריט הרחב ביותר ועוד שש, המקש שלו ושני רווחים, אף פעם לא פחות מעשר; שורה לכל פריט ושתיים למסגרת. תיבה שנפתחת נמוכה מזה נגללת, עם `▲` ו-`▼` על המסגרת שלה במקום שפריטים מוסתרים.

## מאפיינים

| שם | ברירת מחדל | מה הוא |
|---|---|---|
| `menu` | `None` | ה-`SubMenu` המוצג; הארגומנט הראשון של הבנאי. |
| `current` | `-1` | הפריט הנבחר, אינדקס לתוך `entries()`; ‎-1 אם אין. |
| `title` | `""` | כיתוב ממורכז במסגרת העליונה; התיבה מתרחבת כדי להכיל אותו. |
| `footer` | `""` | כיתוב ממורכז במסגרת התחתונה. |
| `behind` | `None` | הווידג'ט שנקודת המבט שלו קובעת אילו פריטים זמינים. |
| `shadow` | `True` | היא מטילה את הצל של Turbo Vision. |

פריט מוצג באפור כשהוא `disabled` או כששום דבר לא יכול להריץ את הפקודה שלו מ-`behind`; מתג במצב פעיל מסומן `√`. החלקים שלה לגיליון סגנונות: `MenuBox::item` ו-`MenuBox::hotkey`, כל אחד עם `:selected` ו-`:disabled`.

## מקשים

אין: שורת התפריטים או התפריט הצץ שפתחו אותה מזיזים את `current` ובוחרים. `step(delta)`, `move(delta)` ו-`page(delta)` הם האופן שבו הם מזיזים אותו, תוך דילוג על קווים מפרידים.

## ראו גם

- [`MenuBox` בתיעוד הספרייה](../../../reference/navml/widgets/menu/menu_box/menu_box.md#menubox)
- [MenuBar](menu-bar.md), [PopupMenu](popup-menu.md), [ContextMenu](context-menu.md)
- [חלונות ותפריטים](../10-windows-and-menus.md)
