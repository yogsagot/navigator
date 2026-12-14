<!-- source: cb0792a55b81 -->
# ContextMenu

Власне меню віджета, що відкривається там, куди користувач на нього вказує: клацанням правою кнопкою, клавішею Menu або Shift+F10. Відступ від оригіналу: у DOS Navigator і Turbo Vision такого не було. Дві частини: `ContextMenu`, [SubMenu](menu-bar.md#submenu-menuitem-і-menuline), оголошене як дочірній віджет того віджета, якому воно належить, і яке ніколи не потрапляє до рядка меню; та `ContextMenuHost`, домішка, що відкриває його в [PopupMenu](popup-menu.md) і виконує вибрану команду від імені власника.

![Список у вікні з контекстним меню, відкритим над рядком](../../en/widgets/shots/context-menu.svg)

## У розмітці

[Window](window.md) не потребує домішки: його `local_menu` — це меню, яке воно відкриває. Назвіть там дочірній `ContextMenu` або `SubMenu`, яке показує й рядок меню, щоб це був один список:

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

[InputLine](input-line.md) має власні *Вирізати*, *Копіювати*, *Вставити*, *Очистити* і *Виділити все*.

## У Python

Будь-який інший віджет додає домішку `ContextMenuHost` і містить дочірній `ContextMenu`:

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

Вибрана команда виконується від імені власника, а не того, що мало клавіатуру, тож відповідають на неї обробники `on_*` і `commands:` власника.

## Хуки

Власник може перевизначити їх; кожен має типову поведінку.

| Метод | Типово | Що це |
|---|---|---|
| `context_menu()` | перший видимий дочірній `ContextMenu` | Меню, яке слід показати зараз, або None, якщо жодного. Перевизначте, щоб будувати меню, яке залежить від того, що під вказівником. |
| `prepare_context(x, y)` | нічого | Перемістити власний курсор власника до місця клацання, перш ніж відкриється вікно меню. |
| `context_point()` | під курсором введення, інакше `(1, 1)` | Де вікно меню відкриває клавіатура. |
| `context_focus` | `True` | Чи віддає відкриття меню клавіатуру власникові. |

Власник, який надає правій кнопці інше значення, повертає None з `context_menu()` для клацання.

Інший код додає пункти до кожного власника певного класу через `contribute(HostClass, add)`, де `add(host, menu)` їх додає; вони вилучаються знову, коли вікно меню закривається, а `withdraw()` скасовує цей внесок.

## Клавіші

| Клавіша | Що робить |
|---|---|
| Клацання правою кнопкою | Підготувати в місці вказівника, потім відкрити там меню |
| Menu, Shift+F10 | Команда `ShowContextMenu`: відкрити меню в `context_point()` |

У вікні меню діють клавіші [PopupMenu](popup-menu.md), і права кнопка теж вибирає.

## Див. також

- [`ContextMenu` у довіднику бібліотеки](../../../reference/navml/widgets/menu/context_menu/context_menu.md#contextmenu), [`ContextMenuHost`](../../../reference/navml/widgets/menu/context_menu/context_menu.md#contextmenuhost)
- [PopupMenu](popup-menu.md), [MenuBox](menu-box.md), [Window](window.md)
- [Вікна та меню](../10-windows-and-menus.md)
