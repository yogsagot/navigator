<!-- source: cb0792a55b81 -->
# ContextMenu

Виджеттің өз мәзірі, пайдаланушы оны нұсқаған жерде ашылады: оң жақ шерту, Menu пернесі немесе Shift+F10. Бұл
ауытқу: DOS Navigator мен Turbo Vision-да мұндай болмаған. Екі бөлік: `ContextMenu` -- өзі тиесілі виджеттің
еншілес виджеті ретінде жарияланатын, мәзір жолағына ешқашан қосылмайтын [SubMenu](menu-bar.md#submenu-menuitem-және-menuline);
және `ContextMenuHost` -- оны [PopupMenu](popup-menu.md) ішінде ашып, таңдалған пәрменді иесінен орындайтын қоспа
(mixin).

![Терезедегі тізім, оның бір жолының үстінде контекстік мәзірі ашық](../../en/widgets/shots/context-menu.svg)

## Белгілеуде

[Window](window.md)-ға қоспа керек емес: оның `local_menu`-і -- ол ашатын мәзір. Онда `ContextMenu` еншілес
виджетін немесе мәзір жолағы да көрсететін `SubMenu`-ді атаңыз, сонда екеуі бір тізім болады:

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

[InputLine](input-line.md)-ның өзінің Қиып алу, Көшіру, Қою, Тазалау және Барлығын таңдау тармақтары бар.

## Python-да

Кез келген басқа виджет `ContextMenuHost`-ты қосып алып, `ContextMenu` еншілес виджетін ұстайды:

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

Таңдалған пәрмен пернетақта кімде болса, одан емес, иесінен орындалады, сондықтан оған иесінің `on_*`
өңдеуіштері мен `commands:` жауап береді.

## Хуктар

Иесі бұларды қайта анықтай алады; әрқайсысының әдепкі мәні бар.

| Әдіс | Әдепкі | Бұл не |
|---|---|---|
| `context_menu()` | алғашқы көрінетін `ContextMenu` еншілес виджеті | Қазір көрсетілетін мәзір, немесе ешқайсысы болмаса None. Тінтуір меңзерінің астындағыға тәуелді мәзір құру үшін қайта анықтаңыз. |
| `prepare_context(x, y)` | ештеңе | Терезе ашылмас бұрын иесінің өз меңзерін шерткен жерге жылжытады. |
| `context_point()` | мәтін меңзерінің астында, әйтпесе `(1, 1)` | Пернетақта терезені қай жерде ашады. |
| `context_focus` | `True` | Мәзірді ашу пернетақтаны иесіне бере ме. |

Оң жақ батырмаға басқа мағына беретін иесі шерту үшін `context_menu()`-ден None қайтарады.

Басқа код бір класстың әр иесіне `contribute(HostClass, add)` арқылы тармақтар қосады, мұнда `add(host, menu)`
оларды қосады; терезе жабылғанда олар қайта алынады, ал `withdraw()` бұл үлесті кері қайтарады.

## Пернелер

| Перне | Не істейді |
|---|---|
| Оң жақ шерту | Тінтуір меңзері тұрған жерде дайындайды, сосын мәзірді сонда ашады |
| Menu, Shift+F10 | `ShowContextMenu` пәрмені: мәзірді `context_point()` нүктесінде ашады |

Терезенің ішінде пернелер [PopupMenu](popup-menu.md)-дікі, оң жақ батырма да таңдайды.

## Сондай-ақ қараңыз

- [`ContextMenu` кітапхана анықтамалығында](../../../reference/navml/widgets/menu/context_menu/context_menu.md#contextmenu),
  [`ContextMenuHost`](../../../reference/navml/widgets/menu/context_menu/context_menu.md#contextmenuhost)
- [PopupMenu](popup-menu.md), [MenuBox](menu-box.md), [Window](window.md)
- [Терезелер мен мәзірлер](../10-windows-and-menus.md)
