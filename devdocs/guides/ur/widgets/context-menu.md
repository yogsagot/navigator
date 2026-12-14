<!-- source: cb0792a55b81 -->
# ContextMenu

کسی ویجٹ کا اپنا مینو، جو وہیں کھلتا ہے جہاں صارف اس کی طرف اشارہ کرے: دائیں کلک، Menu کلید یا Shift+F10۔ یہ اصل سے انحراف ہے: DOS Navigator اور Turbo Vision میں ایسا کچھ نہیں تھا۔ اس کے دو حصے ہیں: `ContextMenu`، ایک [SubMenu](menu-bar.md#submenu-menuitem-اور-menuline) جو اس ویجٹ کے چائلڈ کے طور پر لکھا جاتا ہے جس کا یہ ہے، اور جو کبھی مینو بار میں شامل نہیں ہوتا؛ اور `ContextMenuHost`، وہ مکسن (mixin) جو اسے ایک [PopupMenu](popup-menu.md) میں کھولتا ہے اور چنی گئی کمانڈ ہوسٹ سے چلاتا ہے۔

![ایک ونڈو میں ایک فہرست، جس کا سیاقی مینو ایک قطار کے اوپر کھلا ہے](../../en/widgets/shots/context-menu.svg)

## مارک اپ میں

[Window](window.md) کو کسی مکسن کی ضرورت نہیں: اس کا `local_menu` وہی مینو ہے جو یہ کھولتی ہے۔ وہاں کسی `ContextMenu` چائلڈ کا نام دیں، یا کسی ایسے `SubMenu` کا جو مینو بار بھی دکھاتا ہے، تاکہ دونوں ایک ہی فہرست ہوں:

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

[InputLine](input-line.md) کے پاس اپنے کاٹیں، نقل، چسپاں، صاف اور سب منتخب ہیں۔

## Python میں

کوئی بھی دوسرا ویجٹ `ContextMenuHost` کو مکس اِن کرتا ہے اور ایک `ContextMenu` چائلڈ رکھتا ہے:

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

چنی گئی کمانڈ ہوسٹ سے چلتی ہے، اس سے نہیں جس کے پاس کی بورڈ تھا، اس لیے ہوسٹ کے `on_*` ہینڈلرز اور `commands:` اس کا جواب دیتے ہیں۔

## ہُکس

ہوسٹ انہیں اوور رائیڈ کر سکتا ہے؛ ہر ایک کا ایک ڈیفالٹ ہے۔

| میتھڈ | ڈیفالٹ | یہ کیا ہے |
|---|---|---|
| `context_menu()` | پہلا نظر آنے والا `ContextMenu` چائلڈ | اس وقت دکھانے والا مینو، یا کوئی نہ ہو تو None۔ پوائنٹر کے نیچے موجود چیز کے مطابق مینو بنانے کے لیے اسے اوور رائیڈ کریں۔ |
| `prepare_context(x, y)` | کچھ نہیں | باکس کھلنے سے پہلے ہوسٹ کا اپنا کرسر کلک کی جگہ پر لے جائیں۔ |
| `context_point()` | کیریٹ کے نیچے، ورنہ `(1, 1)` | کی بورڈ باکس کہاں کھولتا ہے۔ |
| `context_focus` | `True` | آیا مینو کھولنے سے کی بورڈ ہوسٹ کو مل جاتا ہے۔ |

جو ہوسٹ دائیں بٹن کو کوئی اور مطلب دیتا ہے، وہ کلک کے لیے `context_menu()` سے None لوٹاتا ہے۔

دوسرا کوڈ `contribute(HostClass, add)` کے ذریعے کسی کلاس کے ہر ہوسٹ میں آئٹمز شامل کرتا ہے، جہاں `add(host, menu)` انہیں شامل کرتا ہے؛ باکس بند ہونے پر وہ پھر نکال دیے جاتے ہیں، اور `withdraw()` یہ اضافہ واپس لے لیتا ہے۔

## کلیدیں

| کلید | یہ کیا کرتی ہے |
|---|---|
| دائیں کلک | پوائنٹر پر تیاری کرتا ہے، پھر وہیں مینو کھولتا ہے |
| Menu, Shift+F10 | `ShowContextMenu` کمانڈ: اسے `context_point()` پر کھولتی ہے |

باکس میں کلیدیں [PopupMenu](popup-menu.md) والی ہیں، اور دایاں بٹن بھی چنتا ہے۔

## یہ بھی دیکھیں

- [لائبریری حوالہ میں `ContextMenu`](../../../reference/navml/widgets/menu/context_menu/context_menu.md#contextmenu)،
  [`ContextMenuHost`](../../../reference/navml/widgets/menu/context_menu/context_menu.md#contextmenuhost)
- [PopupMenu](popup-menu.md)، [MenuBox](menu-box.md)، [Window](window.md)
- [ونڈوز اور مینو](../10-windows-and-menus.md)
