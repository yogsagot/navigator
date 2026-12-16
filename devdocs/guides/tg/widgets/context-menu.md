<!-- source: cb0792a55b81 -->
# ContextMenu

Менюи худи виҷет, ки дар ҷое кушода мешавад, ки корбар ба он ишора мекунад: бо тугмаи рости муш зер кардан, тугмаи
Menu ё Shift+F10. Ин аз асл фарқ мекунад: DOS Navigator ва Turbo Vision чунин меню надоштанд. Ду қисм:
`ContextMenu`, як [SubMenu](menu-bar.md#submenu-menuitem-ва-menuline), ки ҳамчун фарзанди виҷете, ки ба он тааллуқ
дорад, эълон мешавад ва ҳеҷ гоҳ ба навори меню ҳамроҳ намешавад; ва `ContextMenuHost`, омехтае (mixin), ки онро дар
[PopupMenu](popup-menu.md) мекушояд ва фармони интихобшударо аз мизбон (host) иҷро мекунад.

![Рӯйхат дар тиреза бо менюи контекстии кушода болои як сатр](../../en/widgets/shots/context-menu.svg)

## Дар нишонагузорӣ

[Window](window.md) ба омехта ниёз надорад: `local_menu`-и он менюест, ки мекушояд. Дар он ҷо фарзанди `ContextMenu`
ё `SubMenu`-еро, ки навор низ нишон медиҳад, ном баред, то ҳарду як рӯйхат бошанд:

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

[InputLine](input-line.md) бандҳои худ *Буридан*, *Нусха*, *Гузоштан*, *Тоза кардан* ва *Ҳамаро интихоб*-ро дорад.

## Дар Python

Ҳар виҷети дигар `ContextMenuHost`-ро омехта мекунад ва фарзанди `ContextMenu` дорад:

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

Фармони интихобшуда аз мизбон иҷро мешавад, на аз он чи клавиатураро дошт, бинобар ин ба он коркардкунандаҳои `on_*`
ва `commands:`-и мизбон ҷавоб медиҳанд.

## Хукҳо

Мизбон метавонад инҳоро аз нав муайян кунад; ҳар кадом қимати пешфарз дорад.

| Метод | Пешфарз | Чист |
|---|---|---|
| `context_menu()` | аввалин фарзанди намоёни `ContextMenu` | Менюе, ки ҳозир нишон дода мешавад, ё None, агар набошад. Барои сохтани менюе, ки ба чизи зери нишондиҳанда вобаста аст, аз нав муайян кунед. |
| `prepare_context(x, y)` | ҳеҷ чиз | Пеш аз кушода шудани қуттӣ курсори худи мизбонро ба ҷои зер кардан мебарад. |
| `context_point()` | зери курсори матн, вагарна `(1, 1)` | Ҷое, ки клавиатура қуттиро мекушояд. |
| `context_focus` | `True` | Оё кушодани меню клавиатураро ба мизбон медиҳад. |

Мизбоне, ки ба тугмаи рости муш маънои дигар медиҳад, барои зер кардан аз `context_menu()` None бармегардонад.

Коди дигар ба ҳар мизбони як синф бо `contribute(HostClass, add)` бандҳо илова мекунад, ки дар он `add(host, menu)`
онҳоро илова мекунад; ҳангоми пӯшида шудани қуттӣ онҳо боз бароварда мешаванд, ва `withdraw()` саҳмро бозпас мегирад.

## Тугмаҳо

| Тугма | Чӣ мекунад |
|---|---|
| Бо тугмаи рости муш зер кардан | Дар ҷои нишондиҳанда омода мекунад, баъд менюро дар ҳамон ҷо мекушояд |
| Menu, Shift+F10 | Фармони `ShowContextMenu`: онро дар `context_point()` мекушояд |

Дар қуттӣ тугмаҳо мисли тугмаҳои [PopupMenu](popup-menu.md) мебошанд, ва тугмаи рости муш низ интихоб мекунад.

## Инчунин нигаред

- [`ContextMenu` дар маълумотномаи китобхона](../../../reference/navml/widgets/menu/context_menu/context_menu.md#contextmenu),
  [`ContextMenuHost`](../../../reference/navml/widgets/menu/context_menu/context_menu.md#contextmenuhost)
- [PopupMenu](popup-menu.md), [MenuBox](menu-box.md), [Window](window.md)
- [Тирезаҳо ва менюҳо](../10-windows-and-menus.md)
