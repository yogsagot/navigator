<!-- source: cb0792a55b81 -->
# ContextMenu

Колдонуучу виджетти көрсөткөн жерде ачылуучу анын өз менюсу: оң баскыч менен чыкылдатуу, Menu баскычы же Shift+F10. Бул түп нускадан четтөө: DOS Navigator'до жана Turbo Vision'до мындай болгон эмес. Эки бөлүктөн турат: `ContextMenu` — ал таандык виджеттин баласы катары жарыяланган жана меню тилкесине эч качан кошулбаган [SubMenu](menu-bar.md#submenu-menuitem-жана-menuline); жана `ContextMenuHost` — аны [PopupMenu](popup-menu.md) ичинде ачып, тандалган буйрукту ээсинен аткарган аралашма (mixin).

![Терезедеги тизме, анын бир сабынын үстүндө контексттик менюсу ачык](../../en/widgets/shots/context-menu.svg)

## Белгилөөдө

[Window](window.md) аралашманы талап кылбайт: анын `local_menu` касиети ал ача турган меню. Ал жерде `ContextMenu` баласын же тилке да көрсөткөн `SubMenu` менюсун атаңыз, ошондо экөө бир тизме болот:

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

[InputLine](input-line.md) өзүнүн Кесүү, Көчүрүү, Коюу, Тазалоо жана Баарын тандоо пункттарына ээ.

## Python'до

Башка ар кандай виджет `ContextMenuHost` аралашмасын кошот жана `ContextMenu` баласын кармайт:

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

Тандалган буйрук клавиатурасы бар виджеттен эмес, ээсинен аткарылат, ошондуктан ага ээсинин `on_*` иштеткичтери жана `commands:` жооп берет.

## Хуктар

Ээси буларды кайра аныктай алат; ар биринин демейкиси бар.

| Метод | Демейки | Эмне |
|---|---|---|
| `context_menu()` | биринчи көрүнгөн `ContextMenu` баласы | Азыр көрсөтүлүүчү меню, же жок болсо None. Көрсөткүчтүн астындагы нерседен көз каранды менюну куруу үчүн кайра аныктаңыз. |
| `prepare_context(x, y)` | эч нерсе | Кутуча ачылганга чейин ээсинин өз курсорун чыкылдатылган жерге жылдырат. |
| `context_point()` | каретканын астында, болбосо `(1, 1)` | Клавиатура кутучаны кайда ачат. |
| `context_focus` | `True` | Менюну ачуу ээсине клавиатураны береби. |

Оң баскычка башка маани берген ээ чыкылдатуу үчүн `context_menu()` ичинен None кайтарат.

Башка код класстын ар бир ээсине `contribute(HostClass, add)` аркылуу пункттарды кошот, мында аларды `add(host, menu)` кошот; кутуча жабылганда алар кайра алынат, ал эми `withdraw()` салымды кайтарып алат.

## Баскычтар

| Баскыч | Эмне кылат |
|---|---|
| Оң баскыч менен чыкылдатуу | Көрсөткүчтүн жеринде даярдайт, анан менюну ошол жерде ачат |
| Menu, Shift+F10 | `ShowContextMenu` буйругу: аны `context_point()` жеринде ачат |

Кутучанын ичинде баскычтар [PopupMenu](popup-menu.md) баскычтары сыяктуу, оң баскыч да тандайт.

## Ошондой эле караңыз

- [`ContextMenu` китепкананын маалымдамасында](../../../reference/navml/widgets/menu/context_menu/context_menu.md#contextmenu),
  [`ContextMenuHost`](../../../reference/navml/widgets/menu/context_menu/context_menu.md#contextmenuhost)
- [PopupMenu](popup-menu.md), [MenuBox](menu-box.md), [Window](window.md)
- [Терезелер жана менюлар](../10-windows-and-menus.md)
