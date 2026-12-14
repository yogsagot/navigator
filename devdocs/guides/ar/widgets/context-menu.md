<!-- source: cb0792a55b81 -->
# ContextMenu

قائمة الويدجت الخاصة به، تُفتح حيث يشير إليه المستخدم: نقرة يمنى، أو مفتاح Menu، أو Shift+F10. هذا خروج عن الأصل: لم يكن لـ DOS Navigator ولا Turbo Vision شيء منها. جزآن: `ContextMenu`، وهو [SubMenu](menu-bar.md#submenu-وmenuitem-وmenuline) يُصرَّح عنه ابنا للويدجت الذي ينتمي إليه، ولا ينضم أبدا إلى شريط القوائم؛ و`ContextMenuHost`، صنف الخلط (mixin) الذي يفتحها في [PopupMenu](popup-menu.md) ويشغّل الأمر المختار من المضيف.

![قائمة في نافذة وقائمتها السياقية مفتوحة فوق أحد الصفوف](../../en/widgets/shots/context-menu.svg)

## في الترميز

لا تحتاج [Window](window.md) إلى صنف خلط: قائمتها `local_menu` هي القائمة التي تفتحها. سمِّ هناك ابنا من نوع `ContextMenu`، أو `SubMenu` يُظهره الشريط أيضا، فتكون القائمتان قائمة واحدة:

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

لـ [InputLine](input-line.md) عناصرها الخاصة: قص ونسخ ولصق ومسح وتحديد الكل.

## في Python

أي ويدجت آخر يخلط `ContextMenuHost` ويحمل ابنا من نوع `ContextMenu`:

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

يعمل الأمر المختار من المضيف، لا من أي شيء كانت عليه لوحة المفاتيح، فتجيبه معالجات `on_*` الخاصة بالمضيف و`commands:` الخاص به.

## الخطافات

يجوز للمضيف أن يعيد تعريف هذه؛ لكل منها قيمة افتراضية.

| التابع | القيمة الافتراضية | ما هو |
|---|---|---|
| `context_menu()` | أول ابن ظاهر من نوع `ContextMenu` | القائمة التي تُعرض الآن، أو None لعدم عرض شيء. أعد تعريفه لبناء قائمة تتوقف على ما تحت المؤشر. |
| `prepare_context(x, y)` | لا شيء | ينقل مؤشر المضيف الخاص إلى موضع النقرة، قبل أن يُفتح المربع. |
| `context_point()` | تحت مؤشر الكتابة، وإلا `(1, 1)` | حيث تفتح لوحة المفاتيح المربع. |
| `context_focus` | `True` | هل يعطي فتح القائمة المضيفَ لوحة المفاتيح. |

المضيف الذي يعطي الزر الأيمن معنى آخر يعيد None من `context_menu()` عند النقرة.

تضيف شيفرة أخرى عناصر إلى كل مضيف من صنف ما بـ `contribute(HostClass, add)`، حيث `add(host, menu)` يضيفها؛ وتُزال مرة أخرى عند إغلاق المربع، و`withdraw()` يسحب الإسهام.

## المفاتيح

| المفتاح | ما يفعله |
|---|---|
| النقرة اليمنى | يحضّر عند المؤشر، ثم يفتح القائمة هناك |
| Menu، Shift+F10 | الأمر `ShowContextMenu`: يفتحها عند `context_point()` |

داخل المربع، المفاتيح هي مفاتيح [PopupMenu](popup-menu.md)، والزر الأيمن يختار أيضا.

## انظر أيضا

- [`ContextMenu` في مرجع المكتبة](../../../reference/navml/widgets/menu/context_menu/context_menu.md#contextmenu)،
  [`ContextMenuHost`](../../../reference/navml/widgets/menu/context_menu/context_menu.md#contextmenuhost)
- [PopupMenu](popup-menu.md)، [MenuBox](menu-box.md)، [Window](window.md)
- [النوافذ والقوائم](../10-windows-and-menus.md)
