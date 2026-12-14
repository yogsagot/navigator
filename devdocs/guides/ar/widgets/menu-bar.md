<!-- source: ca34f140d756 -->
# MenuBar

صف القوائم على امتداد أعلى الشاشة: `TMenuBar` في Turbo Vision. يُسدل F10 أو Alt+حرف قائمة. قوائمه [SubMenus](#submenu-وmenuitem-وmenuline)، وكل واحدة منها تحمل عناصر وفواصل وقوائم فرعية أخرى.

![شريط قوائم وقائمة File منسدلة منه](../../en/widgets/shots/menu-bar.svg)

## في الترميز

تُكتب القوائم شجرةً. والصيغة المضمّنة تُبقي كل مدخل على سطر واحد:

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

أعطِ كل قائمة فرعية `id`: به تجدها Python (`main_menu.window`). عناصر File لا تسمّي أمرا بعد، فتظهر رمادية: أعطِ كل واحد منها `command=` لأمر يعالجه تطبيقك، كما يفعل مثال Python أدناه.

## في Python

يشترك `MenuBar` و`SubMenu` في التوابع نفسها لبناء القوائم وتغييرها. المرساة (`before=`، `after=`) هي مدخل، أو تسميته الإنجليزية بلا علامات التلدة، أو أمر.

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

يكون العنصر مفعَّلا ما دام في التطبيق شيء يستطيع تشغيل أمره: كتلة `commands:`، أو معالج `on_<command>` في الويدجت الذي عليه التركيز أو في أحد آبائه.

يمكن تغيير المداخل أثناء عمل التطبيق:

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

## SubMenu وMenuItem وMenuLine

| الويدجت | ما هو | أسطره |
|---|---|---|
| `SubMenu` | مربع قائمة، على الشريط أو داخل قائمة أخرى | `text`، `id`، `tooltip`، `help_topic`؛ و`after`/`before` حين تضيفه نافذة إلى الشريط |
| `MenuItem` | مدخل واحد يطلب أمرا | `text`، `command`، `key`، `tooltip`، `help_topic`، `ticked` |
| `MenuLine` | فاصل | لا شيء |

- العنصر الذي لا يستطيع شيء تشغيل أمره الآن يكون رماديا؛ والعنصر الذي ليس له `command` رمادي دائما في شريط القوائم (أما [PopupMenu](popup-menu.md) فتُجيب به بدلا من ذلك).
- لا يُعرض `key` إلا ما دام لا يوجد جدول مفاتيح يربط الأمر؛ والمفتاح المربوط يُقرأ من الربط.
- علامة ✓ بجانب العنصر هي `checks()` الخاصة بالأمر؛ و`ticked: True` تضع العلامة في كل الأحوال.

## المفاتيح

| المفتاح | ما يفعله |
|---|---|
| F10 | إسدال القائمة الأولى |
| Alt+حرف | إسدال القائمة التي تُبرز تسميتها ذلك الحرف |
| Left، Right | القائمة المجاورة |
| Up، Down، Home، End | التحرك في القائمة المفتوحة |
| Enter، حرف | تشغيل العنصر المحدَّد، أو العنصر الذي يحمل الحرف |
| Esc | إغلاق القائمة |

## انظر أيضا

- [`MenuBar` في مرجع المكتبة](../../../reference/navml/widgets/menu/menu_bar/menu_bar.md#menubar)
- [MenuBox](menu-box.md)، [PopupMenu](popup-menu.md)، [ContextMenu](context-menu.md)
- [النوافذ والقوائم](../10-windows-and-menus.md)
