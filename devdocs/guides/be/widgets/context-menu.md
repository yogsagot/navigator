<!-- source: cb0792a55b81 -->
# ContextMenu

Уласнае меню віджэта, якое адкрываецца там, дзе карыстальнік на яго паказвае: правай пстрычкай, клавішай Menu або
Shift+F10. Адступленне ад арыгінала: у DOS Navigator і Turbo Vision такога не было. Дзве часткі: `ContextMenu` —
[SubMenu](menu-bar.md#submenu-menuitem-і-menuline), абвешчанае даччыным віджэтам таго віджэта, якому яно належыць,
і ніколі не далучаецца да радка меню; і `ContextMenuHost` — дамешак (mixin), які адкрывае яго ў
[PopupMenu](popup-menu.md) і выконвае выбраную каманду ад імя гаспадара.

![Спіс у акне з кантэкстным меню, адкрытым над радком](../../en/widgets/shots/context-menu.svg)

## У разметцы

[Window](window.md) дамешак не патрэбны: яго `local_menu` — гэта меню, якое яно адкрывае. Назавіце там даччынае
`ContextMenu` або `SubMenu`, якое паказвае і радок меню, каб абодва былі адным спісам:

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

[InputLine](input-line.md) мае ўласныя *Выразаць*, *Капіяваць*, *Уставіць*, *Ачысціць* і *Вылучыць усё*.

## У Python

Любы іншы віджэт дадае дамешак `ContextMenuHost` і мае даччынае `ContextMenu`:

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

Выбраная каманда выконваецца ад імя гаспадара, а не таго віджэта, які меў клавіятуру, таму на яе адказваюць
апрацоўшчыкі `on_*` і `commands:` гаспадара.

## Хукі

Гаспадар можа перавызначыць іх; кожны мае паводзіны па змаўчанні.

| Метад | Па змаўчанні | Што гэта |
|---|---|---|
| `context_menu()` | першае бачнае даччынае `ContextMenu` | Меню, якое трэба паказаць зараз, або None, калі ніякага. Перавызначце, каб будаваць меню, якое залежыць ад таго, што пад паказальнікам. |
| `prepare_context(x, y)` | нічога | Перамясціць уласны курсор гаспадара да месца пстрычкі, перш чым скрынка адкрыецца. |
| `context_point()` | пад тэкставым курсорам, інакш `(1, 1)` | Дзе скрынку адкрывае клавіятура. |
| `context_focus` | `True` | Ці дае адкрыццё меню клавіятуру гаспадару. |

Гаспадар, у якога правая кнопка мае іншы сэнс, вяртае None з `context_menu()` для пстрычкі.

Іншы код дадае пункты кожнаму гаспадару пэўнага класа праз `contribute(HostClass, add)`, дзе `add(host, menu)` іх
дадае; калі скрынка закрываецца, яны зноў прыбіраюцца, а `withdraw()` забірае гэты ўнёсак назад.

## Клавішы

| Клавіша | Што яна робіць |
|---|---|
| Правая пстрычка | Падрыхтаваць пад паказальнікам, потым адкрыць там меню |
| Menu, Shift+F10 | Каманда `ShowContextMenu`: адкрыць яго ў `context_point()` |

У скрынцы клавішы — як у [PopupMenu](popup-menu.md), і правая кнопка таксама выбірае.

## Глядзіце таксама

- [`ContextMenu` у даведніку па бібліятэцы](../../../reference/navml/widgets/menu/context_menu/context_menu.md#contextmenu),
  [`ContextMenuHost`](../../../reference/navml/widgets/menu/context_menu/context_menu.md#contextmenuhost)
- [PopupMenu](popup-menu.md), [MenuBox](menu-box.md), [Window](window.md)
- [Вокны і меню](../10-windows-and-menus.md)
