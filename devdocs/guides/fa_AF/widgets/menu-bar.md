<!-- source: ca34f140d756 -->
# MenuBar

ردیف منوها در بالای صفحه: `TMenuBar` در Turbo Vision. F10 یا Alt+حرف یک منو را باز می‌کند. منوهایش [SubMenu](#submenu-menuitem-و-menuline) هستند؛ هر کدام گزینه‌ها، جداکننده‌ها و زیرمنوهای دیگری را نگه می‌دارد.

![یک نوار منو که منوی File آن باز شده است](../../en/widgets/shots/menu-bar.svg)

## در نشانه‌گذاری

منوها به‌صورت یک درخت نوشته می‌شوند. شکل درون‌خطی هر مدخل را در یک سطر نگه می‌دارد:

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

به هر زیرمنو یک `id` بدهید: Python آن را از همین راه پیدا می‌کند (`main_menu.window`). گزینه‌های File هنوز هیچ فرمانی را نام نمی‌برند، پس خاکستری نشان داده می‌شوند: به هر کدام `command=` فرمانی را بدهید که برنامهٔ شما می‌گرداند، همان‌گونه که نمونهٔ Python پایین می‌کند.

## در Python

`MenuBar` و `SubMenu` متدهای یکسانی برای ساختن و تغییر دادن منوها دارند. یک لنگر (`before=`، `after=`) یک مدخل است، یا عنوان انگلیسی آن بدون نشانه‌های تیلدا (`~`)، یا یک فرمان.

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

یک گزینه تا وقتی فعال است که چیزی در برنامه بتواند فرمانش را اجرا کند: یک بلوک `commands:`، یا یک گردانندهٔ `on_<command>` روی ویجت فوکوس‌دار یا یکی از والدهایش.

مدخل‌ها را می‌توان هنگام اجرای برنامه تغییر داد:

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

## SubMenu، MenuItem و MenuLine

| ویجت | چیست | سطرهای آن |
|---|---|---|
| `SubMenu` | یک جعبهٔ منو، روی نوار یا درون منویی دیگر | `text`، `id`، `tooltip`، `help_topic`؛ و `after`/`before` وقتی یک پنجره آن را به نوار می‌افزاید |
| `MenuItem` | یک مدخل که فرمانی را درخواست می‌کند | `text`، `command`، `key`، `tooltip`، `help_topic`، `ticked` |
| `MenuLine` | یک جداکننده | هیچ |

- گزینه‌ای که اکنون هیچ چیز نمی‌تواند فرمانش را اجرا کند خاکستری است؛ گزینه‌ای بدون `command` در نوار منو همیشه خاکستری است (به جای آن، یک [PopupMenu](popup-menu.md) به آن پاسخ می‌دهد).
- `key` تنها تا وقتی نشان داده می‌شود که هیچ جدول کلیدها فرمان را به کلیدی پیوند نداده باشد؛ کلید پیوندشده از خود پیوند خوانده می‌شود.
- علامت ✓ کنار یک گزینه همان `checks()` فرمان است؛ `ticked: True` آن را در هر حال تیک می‌زند.

## کلیدها

| کلید | کار آن |
|---|---|
| F10 | باز کردن نخستین منو |
| Alt+حرف | باز کردن منویی که عنوانش آن حرف را برجسته کرده است |
| Left، Right | منوی همسایه |
| Up، Down، Home، End | حرکت در منوی باز |
| Enter، حرف | اجرای گزینهٔ برجسته‌شده، یا گزینهٔ دارای آن حرف |
| Esc | بستن منو |

## همچنین ببینید

- [`MenuBar` در مرجع کتابخانه](../../../reference/navml/widgets/menu/menu_bar/menu_bar.md#menubar)
- [MenuBox](menu-box.md)، [PopupMenu](popup-menu.md)، [ContextMenu](context-menu.md)
- [پنجره‌ها و منوها](../10-windows-and-menus.md)
