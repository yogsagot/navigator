<!-- source: ca7062c22550 -->
# MenuBox

Нэг нээлттэй цэс: нэг нь сонгогдсон бичлэгүүдийн хүрээтэй багана, Turbo Vision-ийн `TMenuBox.Draw`-ийн зурдгаар
зурагдана. [MenuBar](menu-bar.md) үүнийг өөрийн бичвэрийн доор унжуулж, [PopupMenu](popup-menu.md) хаана ч нээнэ;
`MenuBox` бол тэдний зурдаг зүйл бөгөөд өөрөө ямар ч товч авахгүй.

![«Edit» гарчигтай цэсний хайрцаг, хоёр дахь бичлэг сонгогдсон, нэг нь саарал](../../en/widgets/shots/menu-box.svg)

Програм хайрцгийг өөрөө ховор үүсгэдэг: [SubMenu](menu-bar.md#submenu-menuitem-ба-menuline)-г бичээд, мөр эсвэл гарч
ирэх цэсээр нээлгэдэг. Урьдчилан харах зэрэг гарыг авахгүй цэсийг зурахын тулд шууд үүсгэнэ үү.

## Тэмдэглэгээнд

Хайрцгийн харуулдаг зүйл бол `SubMenu`-ийн бичлэгүүд; хайрцгийг өөрийг нь нээж буй нь үүсгэнэ:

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

## Python-д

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

`MenuBox.measure(menu)` нь *menu*-д зориулсан хайрцгийн авах `(width, height)`: хамгийн өргөн бичлэг дээр зургаа,
түүний товч ба хоёр хоосон зай нэмсэн, хэзээ ч араваас бага биш өргөн; бичлэг бүрд нэг мөр, хүрээнд хоёр мөр.
Үүнээс намхан нээгдсэн хайрцаг гүйлгэгдэх бөгөөд бичлэгүүд нуугдсан газарт хүрээн дээр нь `▲` ба `▼` гарна.

## Шинж чанарууд

| Нэр | Анхдагч утга | Юу вэ |
|---|---|---|
| `menu` | `None` | Харуулах `SubMenu`; байгуулагчийн эхний аргумент. |
| `current` | `-1` | Сонгосон бичлэг, `entries()` доторх индекс; байхгүй бол -1. |
| `title` | `""` | Дээд хүрээний голд байрлах бичвэр; хайрцаг түүнийг багтаахаар өргөснө. |
| `footer` | `""` | Доод хүрээний голд байрлах бичвэр. |
| `behind` | `None` | Аль бичлэгүүд идэвхтэй болохыг өөрийн байр сууринаас шийддэг виджет. |
| `shadow` | `True` | Turbo Vision-ийн сүүдрийг тусгана. |

Бичлэг `disabled` байх эсвэл `behind`-аас түүний тушаалыг юу ч ажиллуулж чадахгүй бол саарал болно; асаалттай
сэлгүүр `√` тэмдэгтэй. Загварын хүснэгтэд зориулсан хэсгүүд нь: `MenuBox::item` ба `MenuBox::hotkey`, тус бүр
`:selected` ба `:disabled`-тэй.

## Товчнууд

Байхгүй: үүнийг нээсэн мөр эсвэл гарч ирэх цэс `current`-ийг хөдөлгөж, сонголт хийнэ. Тэд үүнийг `step(delta)`,
`move(delta)` ба `page(delta)`-аар тусгаарлагчийг алгасан хөдөлгөнө.

## Мөн үзнэ үү

- [Сангийн лавлах дахь `MenuBox`](../../../reference/navml/widgets/menu/menu_box/menu_box.md#menubox)
- [MenuBar](menu-bar.md), [PopupMenu](popup-menu.md), [ContextMenu](context-menu.md)
- [Цонх ба цэс](../10-windows-and-menus.md)
