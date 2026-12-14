<!-- source: 2dc25dfcc489 -->
# PopupMenu

Öz-özünə, istənilən yerdə açılan və seçilmiş elementlə cavab verən menyu qutusu: Turbo Vision-un `TMenuPopup`-u,
DOS Navigator-un panelin üzərində sürücü hərflərini təklif etmək üçün işə saldığı. Dialoq kimi işləyir: `execute()`
seçilmiş `MenuItem`-i, Esc üçün isə None qaytarır.

![Başlığı "Go to" olan açılan menyu, yanında Recent alt menyusu açıq](../../en/widgets/shots/popup-menu.svg)

Onun elementlərinə əmr lazım deyil: açılan menyu elementlə cavab verir, çağıran isə ona görə hərəkət edir. Əmr
göstərən element isə heç nə onu icra edə bilmədikcə boz olur.

## Nişanlamada

Elementlər `SubMenu`-dur və istənilən menyu kimi elan olunur; açılan menyu Python-dan yaradılır və işə salınır:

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

## Python-da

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

Onu emaledicinin başlatdığı tapşırıqdan işə salın, heç vaxt emaledicinin içində gözləməyin (await), və cavabı oxuyun:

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

## Xassələr

Hamısı konstruktorundur: `PopupMenu(menu, x, y, *, ...)`.

| Arqument | Standart | Nədir |
|---|---|---|
| `menu` | boş `SubMenu` | Elementlər. |
| `x`, `y` | `0`, `0` | Qutunun ekranda sol yuxarı küncü; sığmasa, ekrana geri çəkilir. |
| `current` | `-1` | Açılanda seçilən element; -1 seçilə bilən ilki üçün. |
| `title`, `footer` | `""` | Qutunun yuxarı və aşağı çərçivəsindəki başlıqlar. |
| `behind` | `None` | Elementin əmrinin aktiv olub-olmadığını öz nöqteyi-nəzərindən həll edən vidcet. |
| `keys` | `()` | Qutunu seçilmiş elementdə bağlayan düymələr; hansı olduğunu `pressed`, harada olduğunu `selected` deyir. |
| `buttons` | `("left",)` | Seçən siçan düymələri; kontekst menyusu `"right"` əlavə edir. |
| `submenu` | `None` | `(index, current)`: ilk qutunun dərhal açılacaq alt menyusu və onda seçiləcək element. |
| `hints` | `()` | Açıq olduğu müddətdə düymə zolağının dediyi, `(label, caption)` cütləri kimi. |
| `help_topic` | `""` | Seçilmiş element heç bir mövzu göstərmədikdə F1-in göstərdiyi. |

Bağlandıqdan sonra `selected` seçilmiş elementin indeksi, `pressed` isə onu bağlayan `keys` düyməsi və ya None-dur.
Ekrandan hündür qutu ekran ölçüsünə kəsilir və sürüşür.

## Düymələr

| Düymə | Nə edir |
|---|---|
| Up, Down, Home, End | Ayırıcıları ötürərək və dövrə vuraraq hərəkət etmək |
| PgUp, PgDn | Qutu sürüşəndə onun hündürlüyü qədər |
| Enter, işarələnmiş hərf | Seçmək; alt menyu öz elementinin yanında açılır |
| Right, Left | Seçilmiş alt menyunu açmaq; yuxarıdakı qutunu bağlamaq |
| Esc | Yuxarıdakı qutunu bağlamaq; sonuncu None cavab verir |
| F1 | Kömək: seçilmiş elementin `help_topic`-i |

Klik buraxıldığı yerdəkini seçir; bütün qutulardan kənarda basış açılan menyunu bağlayır.

## Həmçinin baxın

- [`PopupMenu` kitabxana arayışında](../../../reference/navml/widgets/menu/popup_menu/popup_menu.md#popupmenu)
- [MenuBox](menu-box.md), [ContextMenu](context-menu.md), [MenuBar](menu-bar.md)
- [Pəncərələr və menyular](../10-windows-and-menus.md)
