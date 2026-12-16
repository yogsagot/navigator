<!-- source: cb0792a55b81 -->
# ContextMenu

منوی خود یک ویجت، که همان‌جا باز می‌شود که کاربر به آن اشاره می‌کند: با کلیک راست، کلید Menu یا Shift+F10. یک انحراف
از اصل: DOS Navigator و Turbo Vision چنین چیزی نداشتند. دو بخش دارد: `ContextMenu`، یک
[SubMenu](menu-bar.md#submenu-menuitem-و-menuline) که به‌عنوان فرزند ویجتی که به آن تعلق دارد اعلام می‌شود و هرگز به
نوار منو نمی‌پیوندد؛ و `ContextMenuHost`، میکسینی (mixin) که آن را در یک [PopupMenu](popup-menu.md) باز می‌کند و فرمان
انتخاب‌شده را از میزبان اجرا می‌کند.

![فهرستی در یک پنجره با منوی زمینهٔ آن باز روی یک ردیف](../../en/widgets/shots/context-menu.svg)

## در نشانه‌گذاری

یک [Window](window.md) به میکسین نیازی ندارد: `local_menu` آن همان منویی است که باز می‌کند. یک فرزند `ContextMenu` را
آن‌جا نام ببرید، یا یک `SubMenu` که نوار منو هم نشانش می‌دهد، تا هر دو یک فهرست باشند:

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

یک [InputLine](input-line.md) گزینه‌های *برش*، *کپی*، *چسباندن*، *پاک کردن* و *انتخاب همه* را از خودش دارد.

## در Python

هر ویجت دیگری `ContextMenuHost` را به خود می‌افزاید و یک فرزند `ContextMenu` نگه می‌دارد:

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

فرمان انتخاب‌شده از میزبان اجرا می‌شود، نه از هر چیزی که صفحه‌کلید را داشت، پس گرداننده‌های `on_*` میزبان و
`commands:` آن به آن پاسخ می‌دهند.

## هوک‌ها

میزبان می‌تواند این‌ها را بازنویسی کند؛ هر کدام پیش‌فرضی دارد.

| متد | پیش‌فرض | چیست |
|---|---|---|
| `context_menu()` | نخستین فرزند `ContextMenu` نمایان | منویی که اکنون نشان داده می‌شود، یا None برای هیچ. آن را بازنویسی کنید تا منویی بسازد که به آنچه زیر اشاره‌گر است بستگی دارد. |
| `prepare_context(x, y)` | هیچ | مکان‌نمای خود میزبان را پیش از باز شدن جعبه به جای کلیک می‌برد. |
| `context_point()` | زیر مکان‌نمای متن، وگرنه `(1, 1)` | جایی که صفحه‌کلید جعبه را باز می‌کند. |
| `context_focus` | `True` | آیا باز کردن منو صفحه‌کلید را به میزبان می‌دهد. |

میزبانی که به دکمهٔ راست معنای دیگری می‌دهد، برای کلیک از `context_menu()` مقدار None برمی‌گرداند.

کد دیگر با `contribute(HostClass, add)` به همهٔ میزبان‌های یک کلاس گزینه می‌افزاید، که در آن `add(host, menu)`
گزینه‌ها را می‌افزاید؛ وقتی جعبه بسته شود دوباره برداشته می‌شوند، و `withdraw()` این افزوده را پس می‌گیرد.

## کلیدها

| کلید | کار آن |
|---|---|
| کلیک راست | در جای اشاره‌گر آماده می‌کند، سپس منو را همان‌جا باز می‌کند |
| Menu، Shift+F10 | فرمان `ShowContextMenu`: آن را در `context_point()` باز می‌کند |

در جعبه، کلیدها همان کلیدهای یک [PopupMenu](popup-menu.md) هستند، و دکمهٔ راست هم انتخاب می‌کند.

## همچنین ببینید

- [`ContextMenu` در مرجع کتابخانه](../../../reference/navml/widgets/menu/context_menu/context_menu.md#contextmenu)،
  [`ContextMenuHost`](../../../reference/navml/widgets/menu/context_menu/context_menu.md#contextmenuhost)
- [PopupMenu](popup-menu.md)، [MenuBox](menu-box.md)، [Window](window.md)
- [پنجره‌ها و منوها](../10-windows-and-menus.md)
