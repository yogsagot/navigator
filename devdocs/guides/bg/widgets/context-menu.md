<!-- source: cb0792a55b81 -->
# ContextMenu

Собственото меню на уиджет, отворено там, където потребителят посочва към него: щракване с десния бутон, клавишът Menu
или Shift+F10. Отклонение: DOS Navigator и Turbo Vision нямаха такова. Две части: `ContextMenu`,
[SubMenu](menu-bar.md#submenu-menuitem-и-menuline), декларирано като дъщерен уиджет на уиджета, на който принадлежи,
и което никога не се присъединява към лентата с менюта; и `ContextMenuHost`, миксинът, който го отваря в
[PopupMenu](popup-menu.md) и изпълнява избраната команда от името на хоста.

![Списък в прозорец с контекстното му меню, отворено над ред](../../en/widgets/shots/context-menu.svg)

## В маркирането

[Window](window.md) не се нуждае от миксин: неговото `local_menu` е менюто, което отваря. Посочете там дъщерен
`ContextMenu` или `SubMenu`, което показва и лентата, така че двете да са един списък:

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

[InputLine](input-line.md) има свои *Изрязване*, *Копиране*, *Поставяне*, *Чистене* и *Избор на всичко*.

## В Python

Всеки друг уиджет примесва `ContextMenuHost` и има дъщерен `ContextMenu`:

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

Избраната команда се изпълнява от хоста, а не от онова, което е имало клавиатурата, така че отговарят обработчиците
`on_*` и `commands:` на хоста.

## Куките

Хостът може да предефинира тези; всяка има стойност по подразбиране.

| Метод | По подразбиране | Какво е |
|---|---|---|
| `context_menu()` | първият видим дъщерен `ContextMenu` | Менюто, което да се покаже сега, или None за никакво. Предефинирайте го, за да изградите меню, зависещо от онова под показалеца на мишката. |
| `prepare_context(x, y)` | нищо | Премества собствения курсор на хоста към щракването, преди кутията да се отвори. |
| `context_point()` | под текстовия курсор, иначе `(1, 1)` | Къде клавиатурата отваря кутията. |
| `context_focus` | `True` | Дали отварянето на менюто дава клавиатурата на хоста. |

Хост, който дава друго значение на десния бутон, връща None от `context_menu()` при щракване.

Друг код добавя елементи към всеки хост от даден клас с `contribute(HostClass, add)`, където `add(host, menu)` ги
добавя; те се махат отново, когато кутията се затвори, а `withdraw()` оттегля приноса.

## Клавиши

| Клавиш | Какво прави |
|---|---|
| Щракване с десния бутон | Подготвя при показалеца, след това отваря менюто там |
| Menu, Shift+F10 | Командата `ShowContextMenu`: отваря го при `context_point()` |

В кутията клавишите са тези на [PopupMenu](popup-menu.md), а десният бутон също избира.

## Вижте също

- [`ContextMenu` в справочника на библиотеката](../../../reference/navml/widgets/menu/context_menu/context_menu.md#contextmenu),
  [`ContextMenuHost`](../../../reference/navml/widgets/menu/context_menu/context_menu.md#contextmenuhost)
- [PopupMenu](popup-menu.md), [MenuBox](menu-box.md), [Window](window.md)
- [Прозорци и менюта](../10-windows-and-menus.md)
