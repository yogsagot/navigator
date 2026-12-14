<!-- source: ca7062c22550 -->
# MenuBox

Açık tek bir menü: biri seçili, çerçeveli bir girdi sütunu; Turbo Vision'ın `TMenuBox.Draw`'unun çizdiği gibi çizilir.
Bir [MenuBar](menu-bar.md) onu başlığının altına açar, bir [PopupMenu](popup-menu.md) ise herhangi bir yerde açar;
`MenuBox` onların çizdiği şeydir ve kendine ait hiçbir tuş almaz.

![İkinci girdisi seçili ve biri gri olan, "Edit" başlıklı bir menü kutusu](../../en/widgets/shots/menu-box.svg)

Bir uygulama nadiren kutuyu kendisi oluşturur: [SubMenu](menu-bar.md#submenu-menuitem-ve-menuline)'yu yazar ve onu
bir çubuğun ya da açılır menünün açmasına bırakır. Klavyeyi almayan bir menüyü, örneğin bir önizlemeyi, çizmek için
doğrudan bir kutu oluşturun.

## İşaretleme dilinde

Bir kutunun gösterdiği, bir `SubMenu`'nun girdileridir; kutunun kendisini onu açan oluşturur:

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

## Python'da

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

`MenuBox.measure(menu)`, *menu* için bir kutunun kapladığı `(width, height)`'tir: en geniş girdi artı altı, tuşu ve iki
boşluk, hiçbir zaman ondan az değil; girdi başına bir satır ve çerçeve için iki satır. Bundan kısa açılan bir kutu
kaydırılır; gizli girdilerin bulunduğu yerde çerçevesinde `▲` ve `▼` görünür.

## Özellikler

| Ad | Varsayılan | Nedir |
|---|---|---|
| `menu` | `None` | Gösterilen `SubMenu`; kurucunun ilk argümanı. |
| `current` | `-1` | Seçili girdi, `entries()` içinde bir indeks; hiçbiri için -1. |
| `title` | `""` | Üst çerçevede ortalanmış bir başlık; kutu onu sığdırmak için genişler. |
| `footer` | `""` | Alt çerçevede ortalanmış bir başlık. |
| `behind` | `None` | Hangi girdilerin etkin olduğuna bakış açısıyla karar veren widget. |
| `shadow` | `True` | Turbo Vision'ın gölgesini düşürür. |

Bir girdi `disabled` olduğunda ya da `behind`'dan hiçbir şey komutunu çalıştıramadığında gridir; açık olan bir anahtar
`√` ile işaretlenir. Bir stil sayfası için parçaları: `MenuBox::item` ve `MenuBox::hotkey`, her biri `:selected` ve
`:disabled` ile.

## Tuşlar

Yok: onu açan çubuk ya da açılır menü `current`'ı taşır ve seçer. Onu hareket ettirmek için `step(delta)`,
`move(delta)` ve `page(delta)` kullanılır; ayırıcılar atlanır.

## Ayrıca bakınız

- [`MenuBox`, kütüphane başvurusunda](../../../reference/navml/widgets/menu/menu_box/menu_box.md#menubox)
- [MenuBar](menu-bar.md), [PopupMenu](popup-menu.md), [ContextMenu](context-menu.md)
- [Pencereler ve menüler](../10-windows-and-menus.md)
