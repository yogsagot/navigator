<!-- source: 2dc25dfcc489 -->
# PopupMenu

Tek başına, herhangi bir yerde açılan ve seçilen girdiyle yanıt veren bir menü kutusu: Turbo Vision'ın `TMenuPopup`'ı,
DOS Navigator'ın bir panelin üzerinde sürücü harflerini sunmak için çalıştırdığı şey. Bir iletişim kutusu gibi
çalışır: `execute()` seçilen `MenuItem`'ı ya da Esc için None döndürür.

![Yanında Recent alt menüsü açık, "Go to" başlıklı bir açılır menü](../../en/widgets/shots/popup-menu.svg)

Girdilerinin bir komuta ihtiyacı yoktur: açılır menü öğeyle yanıt verir ve çağıran onun üzerine işlem yapar. Bir
komut adlandıran öğe ise hiçbir şey o komutu çalıştıramadığı sürece gridir.

## İşaretleme dilinde

Girdiler, her menü gibi bildirilen bir `SubMenu`'dur; açılır menü Python'dan oluşturulur ve çalıştırılır:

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

## Python'da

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

Onu işleyicinin başlattığı bir görevden çalıştırın, hiçbir zaman işleyicinin içinde beklemeyin, ve yanıtı okuyun:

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

## Özellikler

Hepsi kurucunundur: `PopupMenu(menu, x, y, *, ...)`.

| Argüman | Varsayılan | Nedir |
|---|---|---|
| `menu` | boş bir `SubMenu` | Girdiler. |
| `x`, `y` | `0`, `0` | Kutunun ekrandaki sol üst köşesi; sığmayacaksa ekrana geri çekilir. |
| `current` | `-1` | Açıldığında seçili girdi; seçilebilen ilk girdi için -1. |
| `title`, `footer` | `""` | Kutunun üst ve alt çerçevesindeki başlıklar. |
| `behind` | `None` | Bir girdinin komutunun etkin olup olmadığına bakış açısıyla karar veren widget. |
| `keys` | `()` | Kutuyu seçili girdi üzerinde kapatan tuşlar; hangisi olduğunu `pressed`, nerede olduğunu `selected` söyler. |
| `buttons` | `("left",)` | Seçim yapan fare düğmeleri; bir bağlam menüsü `"right"` ekler. |
| `submenu` | `None` | `(index, current)`: ilk kutunun hemen açılacak bir alt menüsü ve onda seçilecek girdi. |
| `hints` | `()` | Açıkken tuş çubuğunun söyledikleri, `(label, caption)` çiftleri olarak. |
| `help_topic` | `""` | Seçili girdi bir konu adlandırmadığında F1'in gösterdiği. |

Kapandıktan sonra `selected` seçili olan girdinin indeksi, `pressed` ise onu kapatan `keys` tuşu ya da None'dır.
Ekrandan yüksek bir kutu ekrana göre kesilir ve kaydırılır.

## Tuşlar

| Tuş | Ne yapar |
|---|---|
| Up, Down, Home, End | Hareket eder; ayırıcıları atlar ve başa sarar |
| PgUp, PgDn | Kaydırıldığında bir kutu yüksekliği |
| Enter, işaretli harf | Seçer; bir alt menü girdisinin yanında açılır |
| Right, Left | Seçili alt menüyü açar; en üstteki kutuyu kapatır |
| Esc | En üstteki kutuyu kapatır; sonuncusu None yanıtını verir |
| F1 | Yardım: seçili girdinin `help_topic`'i |

Bir tıklama, bırakıldığı yerdeki şeyi seçer; tüm kutuların dışına bir basış açılır menüyü kapatır.

## Ayrıca bakınız

- [`PopupMenu`, kütüphane başvurusunda](../../../reference/navml/widgets/menu/popup_menu/popup_menu.md#popupmenu)
- [MenuBox](menu-box.md), [ContextMenu](context-menu.md), [MenuBar](menu-bar.md)
- [Pencereler ve menüler](../10-windows-and-menus.md)
