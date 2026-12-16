<!-- source: ca7062c22550 -->
# MenuBox

Адно адкрытае меню: слупок пунктаў у рамцы, адзін з якіх вылучаны, намаляваны так, як яго малюе `TMenuBox.Draw` з Turbo Vision. [MenuBar](menu-bar.md) расчыняе такую скрынку пад сваім подпісам, а [PopupMenu](popup-menu.md) адкрывае яе дзе заўгодна; `MenuBox` — гэта тое, што яны малююць, і ўласных клавіш ён не прымае.

![Скрынка меню з загалоўкам «Edit», другі пункт вылучаны, адзін шэры](../../en/widgets/shots/menu-box.svg)

Праграма рэдка стварае скрынку сама: яна піша [SubMenu](menu-bar.md#submenu-menuitem-і-menuline) і дазваляе радку меню або ўсплывальнаму меню адкрыць яго. Стварыце яе напрамую, каб намаляваць меню, якое не прымае клавіятуру, напрыклад для папярэдняга прагляду.

## У разметцы

Тое, што паказвае скрынка, — гэта пункты `SubMenu`; саму скрынку стварае той, хто яе адкрывае:

```nml
from navml.widgets.dialog.commands import ClipboardCopy, ClipboardCut, ClipboardPaste
from navml.widgets.menu.menu_item import MenuItem
from navml.widgets.menu.menu_line import MenuLine
from navml.widgets.menu.sub_menu import SubMenu

#: The entries an Edit box shows.
EditMenu(SubMenu):
    text: "~E~dit"
    MenuItem: text='Cu~t~', command=ClipboardCut
    MenuItem: text='~C~opy', command=ClipboardCopy
    MenuItem: text='~P~aste', command=ClipboardPaste
```

## У Python

<!-- shot: 32x10 -->
```python
from navml.widgets.dialog.commands import ClipboardCopy, ClipboardCut, ClipboardPaste, SelectAll
from navml.widgets.menu.menu_box import MenuBox
from navml.widgets.menu.sub_menu import SubMenu


def example() -> MenuBox:
    menu = SubMenu(text="~E~dit")
    menu.add_item("Cu~t~", ClipboardCut, key="Shift-Del")
    menu.add_item("~C~opy", ClipboardCopy, key="Ctrl-Ins")
    menu.add_item("~P~aste", ClipboardPaste, key="Shift-Ins").disabled = True
    menu.add_line()
    menu.add_item("Select ~a~ll", SelectAll)
    box = MenuBox(menu, title="Edit")
    width, height = MenuBox.measure(menu, title="Edit")
    box.pin_rect(2, 1, width, height)    # a box keeps the size it is opened with
    box.current = 1
    return box
```

`MenuBox.measure(menu)` — гэта `(width, height)`, якія займае скрынка для *menu*: самы шырокі пункт плюс шэсць, яго клавіша і два прабелы, ніколі не менш за дзесяць; па радку на пункт і два на рамку. Скрынка, адкрытая ніжэйшай за гэта, пракручваецца, з `▲` і `▼` на рамцы там, дзе пункты схаваныя.

## Уласцівасці

| Імя | Па змаўчанні | Што гэта |
|---|---|---|
| `menu` | `None` | Паказаны `SubMenu`; першы аргумент канструктара. |
| `current` | `-1` | Вылучаны пункт, індэкс у `entries()`; -1, калі ніводнага. |
| `title` | `""` | Подпіс па цэнтры верхняй рамкі; скрынка пашыраецца, каб яго ўмясціць. |
| `footer` | `""` | Подпіс па цэнтры ніжняй рамкі. |
| `behind` | `None` | Віджэт, з пункту гледжання якога вырашаецца, якія пункты актыўныя. |
| `shadow` | `True` | Скрынка кідае цень Turbo Vision. |

Пункт шэры, калі ён `disabled` або калі з `behind` нішто не можа выканаць яго каманду; уключаны пераключальны пункт пазначаецца `√`. Яго часткі для табліцы стыляў: `MenuBox::item` і `MenuBox::hotkey`, кожная з `:selected` і `:disabled`.

## Клавішы

Няма: радок меню або ўсплывальнае меню, якое яе адкрыла, перамяшчае `current` і робіць выбар. `step(delta)`, `move(delta)` і `page(delta)` — гэта тое, чым яны яго перамяшчаюць, прапускаючы раздзяляльнікі.

## Глядзіце таксама

- [`MenuBox` у даведніку па бібліятэцы](../../../reference/navml/widgets/menu/menu_box/menu_box.md#menubox)
- [MenuBar](menu-bar.md), [PopupMenu](popup-menu.md), [ContextMenu](context-menu.md)
- [Вокны і меню](../10-windows-and-menus.md)
