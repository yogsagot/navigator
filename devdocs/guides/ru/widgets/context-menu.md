<!-- source: cb0792a55b81 -->
# ContextMenu

Собственное меню виджета, открываемое там, куда указывает пользователь: правым щелчком, клавишей Menu или Shift+F10.
Отступление от оригинала: в DOS Navigator и Turbo Vision его не было. Две части: `ContextMenu` —
[SubMenu](menu-bar.md#submenu-menuitem-и-menuline), объявленное дочерним элементом виджета, которому оно
принадлежит, и никогда не попадающее в строку меню; и `ContextMenuHost` — примесь (mixin), которая открывает его в
[PopupMenu](popup-menu.md) и выполняет выбранную команду от имени хозяина.

![Список в окне с открытым над строкой контекстным меню](../../en/widgets/shots/context-menu.svg)

## В разметке

Окну [Window](window.md) примесь не нужна: меню, которое оно открывает, — это его `local_menu`. Назовите там дочерний
`ContextMenu` или `SubMenu`, которое показывает и строка меню, чтобы это был один список:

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

У [InputLine](input-line.md) есть собственные *Вырезать*, *Копировать*, *Вставить*, *Очистить* и *Выделить всё*.

## На Python

Любой другой виджет подмешивает `ContextMenuHost` и держит дочерний `ContextMenu`:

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

Выбранная команда выполняется от имени хозяина, а не того, что владело клавиатурой, так что отвечают на неё
обработчики `on_*` хозяина и его `commands:`.

## Хуки

Хозяин может переопределить их; у каждого есть поведение по умолчанию.

| Метод | По умолчанию | Что это |
|---|---|---|
| `context_menu()` | первый видимый дочерний `ContextMenu` | Меню, которое нужно показать сейчас, или None, если никакого. Переопределите, чтобы строить меню в зависимости от того, что под указателем. |
| `prepare_context(x, y)` | ничего | Переместить собственный курсор хозяина к месту щелчка, до того как откроется окно меню. |
| `context_point()` | под кареткой, иначе `(1, 1)` | Где окно меню открывается с клавиатуры. |
| `context_focus` | `True` | Отдаёт ли открытие меню клавиатуру хозяину. |

Хозяин, у которого правая кнопка значит что-то другое, возвращает None из `context_menu()` для щелчка.

Другой код добавляет пункты во все хозяева некоторого класса через `contribute(HostClass, add)`, где `add(host, menu)`
их добавляет; они убираются снова, когда окно меню закрывается, а `withdraw()` забирает добавленное обратно.

## Клавиши

| Клавиша | Что делает |
|---|---|
| Правый щелчок | Подготовить по месту указателя, затем открыть там меню |
| Menu, Shift+F10 | Команда `ShowContextMenu`: открыть меню в `context_point()` |

В окне меню клавиши те же, что у [PopupMenu](popup-menu.md), и правая кнопка тоже выбирает.

## См. также

- [`ContextMenu` в справочнике по библиотеке](../../../reference/navml/widgets/menu/context_menu/context_menu.md#contextmenu),
  [`ContextMenuHost`](../../../reference/navml/widgets/menu/context_menu/context_menu.md#contextmenuhost)
- [PopupMenu](popup-menu.md), [MenuBox](menu-box.md), [Window](window.md)
- [Окна и меню](../10-windows-and-menus.md)
