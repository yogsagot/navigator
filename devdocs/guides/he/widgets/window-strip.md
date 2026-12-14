<!-- source: f217fd9d443a -->
# WindowStrip

החלונות של [Desktop](desktop.md) בשורה אחת, לפי מספר, כשהעליון מסומן; לחיצה על אחד מביאה אותו לחזית, וגלגלת העכבר עוברת ביניהם. Navigator מציב אותה בקצה הימני של שורת התפריטים שלו. היא אינה מציירת דבר כל עוד יש פחות משני חלונות, כי חלון יחיד לעולם אינו מוסתר מהעין.

![שורת תפריטים עם רצועת החלונות בקצה הימני שלה, מעל שלושה חלונות](../../en/widgets/shots/window-strip.svg)

## בסימון

```nml
from navml.widgets.desktop import Desktop
from navml.widgets.menu.menu_bar import MenuBar
from navml.widgets.window_strip import WindowStrip

#: A menu bar over a desktop, the windows listed at the bar's right end.
Screen:
    Desktop:
        id: desktop
        y: 1
        anchors:
            left: 0
            right: 0
            bottom: 0

    MenuBar:
        id: menu
        y: 0
        height: 1
        anchors:
            left: 0
            right: 0

    WindowStrip:
        desktop: desktop
        labels: True
        align: "right"
        y: 0
        height: 1
        anchors:
            left: 10
            right: 1
```

הרצועה באה אחרי השורה כדי שתצויר מעליה.

## ב-Python

<!-- shot: 60x12 -->
```python
from navkit.widget import Widget
from navml.widgets import Desktop, Window
from navml.widgets.menu.menu_bar import MenuBar
from navml.widgets.window_strip import WindowStrip


def example() -> Widget:
    screen = Widget()
    desktop = Desktop(parent=screen)
    desktop.pin_rect(0, 1, 60, 11)
    for k, title in enumerate(("Notes", "Log", "Bookmarks")):
        desktop.open(Window(title=title, x=2 + 6 * k, y=1 + 2 * k, width=30, height=6))
    bar = MenuBar(parent=screen)
    bar.pin_rect(0, 0, 60, 1)
    bar.add_submenu("~F~ile")
    # Bound, not assigned: a plain parent lays an assigned rectangle out to its own size.
    strip = WindowStrip(parent=screen)
    strip.pin_rect(10, 0, 49, 1)
    strip.desktop = desktop
    strip.labels = True
    strip.align = "right"
    return screen
```

## מאפיינים

| מאפיין | ברירת מחדל | מה הוא |
|---|---|---|
| `desktop` | `None` | שולחן העבודה שחלונותיו מוצגים. |
| `labels` | `False` | האם שבב נושא את ה-`short_name()` של החלון אחרי המספר שלו. |
| `align` | `"left"` | לאיזה קצה של הרוחב שלה השבבים נצמדים: `"left"` או `"right"`. |

שמות ארוכים מדי לרוחב נחתכים באופן שווה, עד למספרים בלבד; מה שעדיין לא נכנס נספר בסוף בתור `+3`. הרמז (tooltip) של שבב הוא השם המלא של החלון שלו והמקש שמביא אותו לחזית.

החלקים שלה לגיליון סגנונות: `WindowStrip::chip` ו-`WindowStrip::number`, כל אחד עם `:selected` לחלון העליון.

## אירועים ומקשים

היא אינה מקבלת מקשים. לחיצה על שבב הופכת את החלון שלו לפעיל; גלגלת העכבר מעל הרצועה מביאה לחזית את המספר הבא או הקודם, במעגל מהאחרון לראשון.

## ראו גם

- [`WindowStrip` בתיעוד הספרייה](../../../reference/navml/widgets/window_strip/window_strip.md#windowstrip)
- [Desktop](desktop.md), [Window](window.md), [WindowList](window-list.md)
- [חלונות ותפריטים](../10-windows-and-menus.md)
