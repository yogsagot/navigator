<!-- source: ca34f140d756 -->
# MenuBar

اسکرین کے اوپر مینو کی قطار: Turbo Vision کا `TMenuBar`۔ F10 یا Alt+حرف ایک مینو نیچے کھولتا ہے۔ اس کے مینو [SubMenus](#submenu-menuitem-اور-menuline) ہیں؛ ہر ایک میں آئٹمز، الگ کرنے والی لائنیں اور مزید ذیلی مینو ہوتے ہیں۔

![ایک مینو بار جس کا File مینو نیچے کھلا ہے](../../en/widgets/shots/menu-bar.svg)

## مارک اپ میں

مینو ایک درخت کی صورت لکھے جاتے ہیں۔ ان لائن صورت ہر آئٹم کو ایک لائن پر رکھتی ہے:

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

ہر ذیلی مینو کو ایک `id` دیں: Python اسی سے اسے ڈھونڈتا ہے (`main_menu.window`)۔ File کے آئٹمز ابھی کسی کمانڈ کا نام نہیں لیتے، اس لیے وہ مدھم دکھائی دیتے ہیں: ہر ایک کو کسی ایسی کمانڈ کا `command=` دیں جسے آپ کی ایپلیکیشن سنبھالتی ہو، جیسے نیچے Python کی مثال کرتی ہے۔

## Python میں

`MenuBar` اور `SubMenu` مینو بنانے اور بدلنے کے لیے ایک جیسے میتھڈز رکھتے ہیں۔ اینکر (`before=`، `after=`) ایک آئٹم ہے، ٹلڈز کے بغیر اس کا انگریزی کیپشن، یا ایک کمانڈ۔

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

آئٹم تب تک فعال رہتا ہے جب تک ایپلیکیشن میں کوئی چیز اس کی کمانڈ چلا سکے: ایک `commands:` بلاک، یا فوکس والے ویجٹ یا اس کے کسی پیرنٹ پر `on_<command>` ہینڈلر۔

ایپلیکیشن چلنے کے دوران آئٹمز بدلے جا سکتے ہیں:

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

## SubMenu، MenuItem اور MenuLine

| ویجٹ | یہ کیا ہے | اس کی لائنیں |
|---|---|---|
| `SubMenu` | ایک مینو باکس، بار پر یا کسی دوسرے مینو کے اندر | `text`، `id`، `tooltip`، `help_topic`؛ `after`/`before` جب کوئی ونڈو اسے بار میں شامل کرے |
| `MenuItem` | ایک آئٹم جو کسی کمانڈ کا تقاضا کرتا ہے | `text`، `command`، `key`، `tooltip`، `help_topic`، `ticked` |
| `MenuLine` | الگ کرنے والی لائن | کوئی نہیں |

- جس آئٹم کی کمانڈ اس وقت کوئی نہ چلا سکے وہ مدھم ہوتا ہے؛ مینو بار میں بغیر `command` والا آئٹم ہمیشہ مدھم ہوتا ہے (اس کے بجائے [PopupMenu](popup-menu.md) اسے جواب میں لوٹاتا ہے)۔
- `key` صرف تب تک دکھائی جاتی ہے جب تک کوئی کلیدی جدول اس کمانڈ کو بائنڈ نہ کرے؛ بائنڈ کی گئی کلید کلیدی بندش سے پڑھی جاتی ہے۔
- آئٹم کے ساتھ ✓ اس کمانڈ کا `checks()` ہے؛ `ticked: True` اسے ہر حال میں نشان زد کر دیتا ہے۔

## کلیدیں

| کلید | یہ کیا کرتی ہے |
|---|---|
| F10 | پہلا مینو نیچے کھولنا |
| Alt+حرف | وہ مینو نیچے کھولنا جس کا کیپشن اس حرف کو نمایاں کرتا ہے |
| Left، Right | ساتھ والا مینو |
| Up، Down، Home، End | کھلے مینو میں حرکت |
| Enter، حرف | نمایاں کیا گیا، یا نشان زد حرف والا، آئٹم چلانا |
| Esc | مینو بند کرنا |

## یہ بھی دیکھیں

- [لائبریری حوالہ میں `MenuBar`](../../../reference/navml/widgets/menu/menu_bar/menu_bar.md#menubar)
- [MenuBox](menu-box.md)، [PopupMenu](popup-menu.md)، [ContextMenu](context-menu.md)
- [ونڈوز اور مینو](../10-windows-and-menus.md)
