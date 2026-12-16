<!-- source: 2dc25dfcc489 -->
# PopupMenu

Хаана ч, бие даан нээгдэж, сонгосон бичлэгээр хариулдаг цэсний хайрцаг: Turbo Vision-ийн `TMenuPopup`, DOS
Navigator самбар дээгүүр дискний үсгүүдийг санал болгохдоо ажиллуулдаг байсан зүйл. Харилцах цонхтой адил ажиллана:
`execute()` нь сонгосон `MenuItem`-ийг, Esc дарвал None-г буцаана.

![«Go to» гарчигтай гарч ирэх цэс, хажууд нь Recent дэд цэс нээлттэй](../../en/widgets/shots/popup-menu.svg)

Түүний бичлэгүүдэд тушаал хэрэггүй: гарч ирэх цэс зүйлээр хариулж, дуудагч түүний дагуу үйлдэл хийнэ. Тушаал нэрлэсэн
зүйл нь түүнийг юу ч ажиллуулж чадахгүй үед саарал байна.

## Тэмдэглэгээнд

Бичлэгүүд нь бусад цэстэй адил зарласан `SubMenu`; гарч ирэх цэсийг Python-оос үүсгэж ажиллуулна:

```nml
from navml.widgets.menu.menu_item import MenuItem
from navml.widgets.menu.menu_line import MenuLine
from navml.widgets.menu.sub_menu import SubMenu

#: Where Go to can take a panel.
GoToMenu(SubMenu):
    text: "Go to"
    footer: "Ins add"
    MenuItem: text='~1~ /home/user'
    MenuItem: text='~2~ /etc'
    MenuItem: text='~3~ /var/log'
    MenuLine:
    SubMenu: text='~R~ecent'
        id: recent
        MenuItem: text='/srv/backup'
        MenuItem: text='/tmp'
```

## Python-д

<!-- shot: 50x12 -->
```python
from navml.widgets.menu.popup_menu import PopupMenu
from navml.widgets.menu.sub_menu import SubMenu


def example() -> PopupMenu:
    menu = SubMenu()
    for key, path in enumerate(("/home/user", "/etc", "/var/log"), 1):
        menu.add_item(f"~{key}~ {path}")
    menu.add_line()
    recent = menu.add_submenu("~R~ecent")
    recent.add_item("/srv/backup")
    recent.add_item("/tmp")
    # The box's corner at 4, 1; Recent (entry 4) opened, its first entry selected.
    return PopupMenu(menu, 4, 1, title="Go to", submenu=(4, 0))
```

Боловсруулагчийн эхлүүлсэн даалгавраас ажиллуулж, хэзээ ч боловсруулагч дотор хүлээлгүйгээр (await), хариуг нь
уншина уу:

```python
from navml.widgets.menu.popup_menu import PopupMenu


async def go_to(app, menu, panel) -> None:
    popup = PopupMenu(menu, 4, 1, title="Go to", keys=("insert",))
    chosen = await popup.execute(app)
    if popup.pressed == "insert":
        ...                                    # Ins closed it on popup.selected
    elif chosen is not None:
        panel.path = chosen.text.split(" ", 1)[-1]
```

## Шинж чанарууд

Бүгд байгуулагчийнх: `PopupMenu(menu, x, y, *, ...)`.

| Аргумент | Анхдагч утга | Юу вэ |
|---|---|---|
| `menu` | хоосон `SubMenu` | Бичлэгүүд. |
| `x`, `y` | `0`, `0` | Дэлгэц дээрх хайрцгийн зүүн дээд булан; багтахгүй бол дэлгэц рүү буцааж шилжүүлнэ. |
| `current` | `-1` | Нээгдэх үед сонгогдох бичлэг; -1 бол сонгож болох эхнийх. |
| `title`, `footer` | `""` | Хайрцгийн дээд ба доод хүрээн дэх бичвэрүүд. |
| `behind` | `None` | Бичлэгийн тушаал идэвхтэй эсэхийг өөрийн байр сууринаас шийддэг виджет. |
| `keys` | `()` | Сонгосон бичлэг дээр хайрцгийг хаадаг товчнууд; аль нь болохыг `pressed`, хаана болохыг `selected` хэлнэ. |
| `buttons` | `("left",)` | Сонгодог хулганы товчнууд; контекст цэс `"right"`-ийг нэмнэ. |
| `submenu` | `None` | `(index, current)`: эхний хайрцгийн шууд нээх дэд цэс ба түүнд сонгох бичлэг. |
| `hints` | `()` | Нээлттэй байх үед товчны мөр юу хэлэх, `(label, caption)` хосуудаар. |
| `help_topic` | `""` | Сонгосон бичлэг сэдэв нэрлээгүй үед F1 юу харуулах. |

Хаагдсаны дараа `selected` нь сонгогдсон байсан бичлэгийн индекс, `pressed` нь түүнийг хаасан `keys`-ийн товч, эсвэл
None. Дэлгэцээс өндөр хайрцгийг дэлгэцэд тааруулж тайрах бөгөөд гүйлгэгдэнэ.

## Товчнууд

| Товч | Юу хийдэг |
|---|---|
| Up, Down, Home, End | Тусгаарлагчийг алгасан, тойрон эргэж шилжих |
| PgUp, PgDn | Хайрцаг гүйлгэгдэх үед түүний өндрөөр |
| Enter, тэмдэглэсэн үсэг | Сонгох; дэд цэс бичлэгийнхээ хажууд нээгдэнэ |
| Right, Left | Сонгосон дэд цэсийг нээх; дээд хайрцгийг хаах |
| Esc | Дээд хайрцгийг хаах; сүүлийнх нь None-оор хариулна |
| F1 | Тусламж: сонгосон бичлэгийн `help_topic` |

Хулганаар дарахад товчийг тавьсан зүйл сонгогдоно; бүх хайрцгаас гадуур дарах нь гарч ирэх цэсийг хаана.

## Мөн үзнэ үү

- [Сангийн лавлах дахь `PopupMenu`](../../../reference/navml/widgets/menu/popup_menu/popup_menu.md#popupmenu)
- [MenuBox](menu-box.md), [ContextMenu](context-menu.md), [MenuBar](menu-bar.md)
- [Цонх ба цэс](../10-windows-and-menus.md)
