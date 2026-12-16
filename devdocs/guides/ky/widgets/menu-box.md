<!-- source: ca7062c22550 -->
# MenuBox

Бир ачык меню: пункттардын рамкалуу мамычасы, алардын бирөө тандалган, Turbo Vision'дун `TMenuBox.Draw` тарткандай
тартылат. [MenuBar](menu-bar.md) аны өз аталышынын астына ачат, [PopupMenu](popup-menu.md) каалаган жерде ачат;
`MenuBox` — алар тарткан нерсе, өзүнүн баскычтары жок.

![«Edit» деп аталган меню кутучасы, экинчи пункт тандалган, бири боз](../../en/widgets/shots/menu-box.svg)

Тиркеме кутучаны өзү сейрек түзөт: ал [SubMenu](menu-bar.md#submenu-menuitem-жана-menuline) жазат да, аны тилкеге же
калкып чыгуучу менюга ачтырат. Клавиатураны албаган менюну, мисалы алдын ала көрүнүштү тартуу үчүн кутучаны түздөн-түз
түзүңүз.

## Белгилөөдө

Кутуча көрсөткөн нерсе — `SubMenu` пункттары; кутучанын өзүн аны ачкан түзөт:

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

## Python'до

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

`MenuBox.measure(menu)` — *menu* үчүн кутуча ээлеген `(width, height)`: эң кенен пункт плюс алты, анын баскычы жана
эки боштук, бирок ондон кем эмес; ар бир пунктка бир катар жана рамка үчүн эки. Андан кыскараак ачылган кутуча
жылдырылат, пункттар жашырылган жерде рамкасында `▲` жана `▼` көрүнөт.

## Касиеттер

| Аты | Демейки | Эмне |
|---|---|---|
| `menu` | `None` | Көрсөтүлгөн `SubMenu`; конструктордун биринчи аргументи. |
| `current` | `-1` | Тандалган пункт, `entries()` ичиндеги индекс; эч бири тандалбаса -1. |
| `title` | `""` | Жогорку рамканын ортосундагы аталыш; кутуча аны батыруу үчүн кеңейет. |
| `footer` | `""` | Төмөнкү рамканын ортосундагы аталыш. |
| `behind` | `None` | Кайсы пункттар иштетилгенин анын көз карашы чечкен виджет. |
| `shadow` | `True` | Turbo Vision'дун көлөкөсүн түшүрөт. |

Пункт `disabled` болгондо же анын буйругун `behind` тараптан эч нерсе аткара албаганда боз болот; күйүк которгучтун
жанында `√` белгиси турат. Стилдер таблицасы үчүн анын бөлүктөрү: `MenuBox::item` жана `MenuBox::hotkey`, ар бири
`:selected` жана `:disabled` менен.

## Баскычтар

Жок: аны ачкан тилке же калкып чыгуучу меню `current` маанисин жылдырат жана тандайт. `step(delta)`, `move(delta)`
жана `page(delta)` — алар аны бөлгүчтөрдү өткөрүп жылдырган методдор.

## Ошондой эле караңыз

- [`MenuBox` китепкананын маалымдамасында](../../../reference/navml/widgets/menu/menu_box/menu_box.md#menubox)
- [MenuBar](menu-bar.md), [PopupMenu](popup-menu.md), [ContextMenu](context-menu.md)
- [Терезелер жана менюлар](../10-windows-and-menus.md)
