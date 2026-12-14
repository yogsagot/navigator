<!-- source: cb0792a55b81 -->
# ContextMenu

Сопствени мени виџета, отворен тамо где корисник на њега показује: десним кликом, тастером Menu или Shift+F10.
Одступање: DOS Navigator и Turbo Vision га нису имали. Два дела: `ContextMenu`,
[SubMenu](menu-bar.md#submenu-menuitem-и-menuline) декларисан као дете виџета коме припада, који се никад не
придружује траци менија; и `ContextMenuHost`, миксин који га отвара у [PopupMenu](popup-menu.md) и покреће наредбу
изабрану са домаћина.

![Списак у прозору са контекстним менијем отвореним изнад једног реда](../../en/widgets/shots/context-menu.svg)

## У означавању

[Window](window.md) нема потребе за миксином: његов `local_menu` је мени који отвара. Ту наведите дете
`ContextMenu`, или `SubMenu` који приказује и трака менија, па су то један исти списак:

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

[InputLine](input-line.md) има сопствене ставке *Исеци*, *Копирај*, *Налепи*, *Очисти* и *Изабери све*.

## У Python-у

Сваки други виџет умешава `ContextMenuHost` и држи дете `ContextMenu`:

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

Изабрана наредба се покреће са домаћина, а не са онога што је имало тастатуру, па на њу одговарају руковаоци `on_*`
и `commands:` домаћина.

## Куке

Домаћин може да преклопи ове; свака има подразумевану вредност.

| Метода | Подразумевано | Шта је |
|---|---|---|
| `context_menu()` | прво видљиво дете `ContextMenu` | Мени који се сада приказује, или None ако га нема. Преклопите да бисте направили мени који зависи од онога што је испод показивача. |
| `prepare_context(x, y)` | ништа | Помера сопствени курсор домаћина на место клика, пре него што се оквир отвори. |
| `context_point()` | испод текстуалног курсора, иначе `(1, 1)` | Где тастатура отвара оквир. |
| `context_focus` | `True` | Да ли отварање менија даје домаћину тастатуру. |

Домаћин који десном тастеру миша даје друго значење враћа None из `context_menu()` за клик.

Други код додаје ставке сваком домаћину неке класе са `contribute(HostClass, add)`, где их `add(host, menu)`
додаје; поново се уклањају када се оквир затвори, а `withdraw()` повлачи тај допринос.

## Тастери

| Тастер | Шта ради |
|---|---|
| Десни клик | Припрема на месту показивача, па тамо отвара мени |
| Menu, Shift+F10 | Наредба `ShowContextMenu`: отвара га на `context_point()` |

У оквиру су тастери као код [PopupMenu](popup-menu.md), а и десни тастер миша бира.

## Видети такође

- [`ContextMenu` у референтном приручнику библиотеке](../../../reference/navml/widgets/menu/context_menu/context_menu.md#contextmenu),
  [`ContextMenuHost`](../../../reference/navml/widgets/menu/context_menu/context_menu.md#contextmenuhost)
- [PopupMenu](popup-menu.md), [MenuBox](menu-box.md), [Window](window.md)
- [Прозори и менији](../10-windows-and-menus.md)
