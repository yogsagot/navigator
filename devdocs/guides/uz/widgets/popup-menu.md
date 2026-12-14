<!-- source: 2dc25dfcc489 -->
# PopupMenu

Oʻzi alohida, istalgan joyda ochiladigan va tanlangan yozuv bilan javob beradigan menyu qutisi: Turbo Vision ning
`TMenuPopup` i, DOS Navigator panel ustida disk harflarini taklif qilish uchun ishga tushirgan narsa. U muloqot
oynasi kabi ishlaydi: `execute()` tanlangan `MenuItem` ni yoki Esc bosilganda None ni qaytaradi.

![Sarlavhasi "Go to" boʻlgan qalqib chiquvchi menyu, yonida uning Recent ichki menyusi ochiq](../../en/widgets/shots/popup-menu.svg)

Uning yozuvlariga buyruq kerak emas: qalqib chiquvchi menyu band bilan javob beradi, chaqiruvchi esa shunga qarab
ish tutadi. Buyruqni nomlagan band esa uni hech narsa bajara olmagan paytda kulrang boʻladi.

## Belgilashda

Yozuvlar -- har qanday menyu kabi eʼlon qilinadigan `SubMenu`; qalqib chiquvchi menyu Python dan yaratiladi va ishga
tushiriladi:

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

## Python da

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

Uni ishlovchi boshlaydigan vazifadan ishga tushiring, hech qachon ishlovchi ichida kutmang (await), va javobni
oʻqing:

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

## Xususiyatlar

Hammasi konstruktorniki: `PopupMenu(menu, x, y, *, ...)`.

| Argument | Standart | Nima u |
|---|---|---|
| `menu` | boʻsh `SubMenu` | Yozuvlar. |
| `x`, `y` | `0`, `0` | Qutining ekrandagi yuqori chap burchagi; sigʻmasa, ekranga qaytarib suriladi. |
| `current` | `-1` | Ochilganda tanlangan yozuv; -1 boʻlsa, tanlanishi mumkin boʻlgan birinchisi. |
| `title`, `footer` | `""` | Qutining yuqori va pastki ramkasidagi sarlavhalar. |
| `behind` | `None` | Yozuv buyrugʻi yoqilganmi -- shu vidjet nuqtai nazari hal qiladi. |
| `keys` | `()` | Qutini tanlangan yozuvda yopadigan tugmalar; qaysi biri ekanini `pressed`, qaysi yozuvda ekanini `selected` aytadi. |
| `buttons` | `("left",)` | Tanlaydigan sichqoncha tugmalari; kontekst menyusi `"right"` ni qoʻshadi. |
| `submenu` | `None` | `(index, current)`: birinchi qutining darhol ochiladigan ichki menyusi va unda tanlanadigan yozuv. |
| `hints` | `()` | U ochiq turganda tugmalar satri nima deyishi, `(label, caption)` juftlari sifatida. |
| `help_topic` | `""` | Tanlangan yozuv mavzu nomlamaganda F1 nima koʻrsatishi. |

Yopilgandan keyin `selected` -- tanlangan boʻlgan yozuvning indeksi, `pressed` esa uni yopgan `keys` tugmasi yoki
None. Ekrandan balandroq quti ekranga moslab qirqiladi va aylantiriladi.

## Tugmalar

| Tugma | Nima qiladi |
|---|---|
| Up, Down, Home, End | Harakatlanish, ajratgichlarni oʻtkazib yuborib va boshiga qaytib |
| PgUp, PgDn | Quti balandligicha, u aylantirilganda |
| Enter, belgilangan harf | Tanlash; ichki menyu oʻz yozuvi yonida ochiladi |
| Right, Left | Tanlangan ichki menyuni ochish; yuqoridagi qutini yopish |
| Esc | Yuqoridagi qutini yopish; oxirgisi None bilan javob beradi |
| F1 | Yordam: tanlangan yozuvning `help_topic` i |

Bosish tugma qaysi yozuv ustida qoʻyib yuborilsa, oʻshani tanlaydi; barcha qutilardan tashqarida bosish qalqib
chiquvchi menyuni yopadi.

## Shuningdek qarang

- [`PopupMenu` kutubxona maʼlumotnomasida](../../../reference/navml/widgets/menu/popup_menu/popup_menu.md#popupmenu)
- [MenuBox](menu-box.md), [ContextMenu](context-menu.md), [MenuBar](menu-bar.md)
- [Oynalar va menyular](../10-windows-and-menus.md)
