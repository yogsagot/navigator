<!-- source: ca7062c22550 -->
# MenuBox

Bitta ochiq menyu: ramkali yozuvlar ustuni, ulardan biri tanlangan, Turbo Vision ning `TMenuBox.Draw` i chizgandek
chiziladi. [MenuBar](menu-bar.md) uni oʻz sarlavhasi ostida ochadi, [PopupMenu](popup-menu.md) esa istalgan joyda
ochadi; `MenuBox` -- ular chizadigan narsa, uning oʻz tugmalari yoʻq.

![Sarlavhasi "Edit" boʻlgan menyu qutisi, ikkinchi yozuv tanlangan, bittasi kulrang](../../en/widgets/shots/menu-box.svg)

Ilova qutini kamdan-kam hollarda oʻzi yaratadi: u [SubMenu](menu-bar.md#submenu-menuitem-va-menuline) ni yozadi va
uni menyu satri yoki qalqib chiquvchi menyu ochishiga qoʻyib beradi. Klaviaturani olmaydigan menyuni, masalan,
oldindan koʻrishni chizish uchun uni bevosita yarating.

## Belgilashda

Quti nimani koʻrsatishi -- `SubMenu` ning yozuvlari; qutining oʻzini uni ochadigan tomon yaratadi:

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

## Python da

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

`MenuBox.measure(menu)` -- *menu* uchun quti egallaydigan `(width, height)`: eng keng yozuv plyus olti, uning tugmasi
va ikki boʻsh joy, lekin hech qachon oʻndan kam emas; balandligi har bir yozuvga bitta qator va ramka uchun ikkita.
Bundan pastroq ochilgan quti aylantiriladi, yozuvlar yashiringan joyda uning ramkasida `▲` va `▼` koʻrinadi.

## Xususiyatlar

| Nom | Standart | Nima u |
|---|---|---|
| `menu` | `None` | Koʻrsatiladigan `SubMenu`; konstruktorning birinchi argumenti. |
| `current` | `-1` | Tanlangan yozuv, `entries()` dagi indeks; hech biri tanlanmagan boʻlsa -1. |
| `title` | `""` | Yuqori ramka markazidagi sarlavha; quti uni sigʻdirish uchun kengayadi. |
| `footer` | `""` | Pastki ramka markazidagi sarlavha. |
| `behind` | `None` | Qaysi yozuvlar yoqilganini shu vidjet nuqtai nazari hal qiladi. |
| `shadow` | `True` | U Turbo Vision soyasini tashlaydi. |

Yozuv `disabled` boʻlsa yoki `behind` dan uning buyrugʻini hech narsa bajara olmasa, u kulrang boʻladi; yoqilgan
almashtirgich `√` bilan belgilanadi. Uslublar jadvali uchun uning qismlari: `MenuBox::item` va `MenuBox::hotkey`, har
biri `:selected` va `:disabled` bilan.

## Tugmalar

Yoʻq: uni ochgan menyu satri yoki qalqib chiquvchi menyu `current` ni siljitadi va tanlaydi. Ular uni
`step(delta)`, `move(delta)` va `page(delta)` bilan siljitadi, ajratgichlarni oʻtkazib yuboradi.

## Shuningdek qarang

- [`MenuBox` kutubxona maʼlumotnomasida](../../../reference/navml/widgets/menu/menu_box/menu_box.md#menubox)
- [MenuBar](menu-bar.md), [PopupMenu](popup-menu.md), [ContextMenu](context-menu.md)
- [Oynalar va menyular](../10-windows-and-menus.md)
