<!-- source: ca7062c22550 -->
# MenuBox

Bir açıq menyu: elementlərdən biri seçilmiş çərçivəli element sütunu, Turbo Vision-un `TMenuBox.Draw`-unun çəkdiyi
kimi çəkilir. [MenuBar](menu-bar.md) onu öz başlığının altında açır, [PopupMenu](popup-menu.md) isə istənilən yerdə;
`MenuBox` onların çəkdiyidir və özünün düymələri yoxdur.

![Başlığı "Edit" olan menyu qutusu, ikinci element seçilmiş, biri boz](../../en/widgets/shots/menu-box.svg)

Tətbiq qutunu nadir hallarda özü yaradır: o, [SubMenu](menu-bar.md#submenu-menuitem-və-menuline)-nu yazır və onu
zolağa və ya açılan menyuya açmağa verir. Klaviaturanı almayan menyunu, məsələn önizləməni çəkmək üçün onu birbaşa
yaradın.

## Nişanlamada

Qutunun göstərdiyi `SubMenu`-nun elementləridir; qutunun özünü onu açan yaradır:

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

## Python-da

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

`MenuBox.measure(menu)` *menu* üçün qutunun tutduğu `(width, height)`-dir: ən enli element üstəgəl altı, onun düyməsi
və iki boşluq, heç vaxt ondan az deyil; hər element üçün bir sətir və çərçivə üçün iki. Bundan qısa açılan qutu
sürüşür, elementlərin gizli olduğu yerdə çərçivəsində `▲` və `▼` olur.

## Xassələr

| Ad | Standart | Nədir |
|---|---|---|
| `menu` | `None` | Göstərilən `SubMenu`; konstruktorun ilk arqumenti. |
| `current` | `-1` | Seçilmiş element, `entries()`-də indeks; heç biri üçün -1. |
| `title` | `""` | Yuxarı çərçivənin ortasında başlıq; qutu onu yerləşdirmək üçün genişlənir. |
| `footer` | `""` | Aşağı çərçivənin ortasında başlıq. |
| `behind` | `None` | Hansı elementlərin aktiv olduğunu öz nöqteyi-nəzərindən həll edən vidcet. |
| `shadow` | `True` | Turbo Vision-un kölgəsini salır. |

Element `disabled` olduqda və ya `behind`-dan heç nə onun əmrini icra edə bilmədikdə boz olur; açıq olan keçid `√`
ilə işarələnir. Üslub cədvəli üçün hissələri: `MenuBox::item` və `MenuBox::hotkey`, hər biri `:selected` və
`:disabled` ilə.

## Düymələr

Yoxdur: onu açan zolaq və ya açılan menyu `current`-i hərəkət etdirir və seçir. Onu `step(delta)`, `move(delta)` və
`page(delta)` ilə, ayırıcıları ötürərək hərəkət etdirirlər.

## Həmçinin baxın

- [`MenuBox` kitabxana arayışında](../../../reference/navml/widgets/menu/menu_box/menu_box.md#menubox)
- [MenuBar](menu-bar.md), [PopupMenu](popup-menu.md), [ContextMenu](context-menu.md)
- [Pəncərələr və menyular](../10-windows-and-menus.md)
