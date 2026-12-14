<!-- source: ca34f140d756 -->
# MenuBar

Ekranın üstü boyunca uzanan menü satırı: Turbo Vision'ın `TMenuBar`'ı. F10 ya da Alt+harf bir menüyü aşağı açar.
Menüleri [SubMenu](#submenu-menuitem-ve-menuline)'lardır; her biri öğeler, ayırıcılar ve başka alt menüler tutar.

![File menüsü aşağı açılmış bir menü çubuğu](../../en/widgets/shots/menu-bar.svg)

## İşaretleme dilinde

Menüler bir ağaç olarak yazılır. Satır içi biçim her girdiyi tek satırda tutar:

```nml
from navml.commands import CascadeWindows, CloseWindow, NextWindow, TileWindows, ZoomWindow
from navml.widgets.menu.menu_bar import MenuBar
from navml.widgets.menu.menu_item import MenuItem
from navml.widgets.menu.menu_line import MenuLine
from navml.widgets.menu.sub_menu import SubMenu

#: The application's menu.
MainMenu(MenuBar):
    SubMenu: text='~F~ile'
        id: file
        MenuItem: text='~O~pen...', key='F3'
        MenuItem: text='~S~ave', key='F2'
        MenuLine:
        MenuItem: text='E~x~it', key='Alt-X'
    SubMenu: text='~W~indow'
        id: window
        tooltip: "Arrange and switch windows"
        MenuItem: text='~Z~oom', command=ZoomWindow
        MenuItem: text='~N~ext', command=NextWindow
        MenuLine:
        MenuItem: text='~T~ile', command=TileWindows
        MenuItem: text='C~a~scade', command=CascadeWindows
        MenuLine:
        MenuItem: text='~C~lose', command=CloseWindow
```

Her alt menüye bir `id` verin: Python onu bununla bulur (`main_menu.window`).
File öğeleri henüz bir komut adlandırmaz, bu yüzden gri görünürler: her birine, aşağıdaki Python örneğinin yaptığı
gibi, uygulamanızın işlediği bir komutun `command=`'ını verin.

## Python'da

`MenuBar` ve `SubMenu` menüleri kurmak ve değiştirmek için aynı metotları paylaşır. Bir çapa (`before=`, `after=`)
bir girdi, girdinin tildesiz İngilizce başlığı ya da bir komuttur.

<!-- shot: 60x10 -->
```python
from navkit.commands import Command
from navml.commands import NextWindow, ZoomWindow
from navml.widgets.menu.menu_bar import MenuBar


class Open(Command):
    title = "Open"


class Save(Command):
    title = "Save"


class SaveAs(Command):
    title = "Save as"


class Exit(Command):
    title = "Exit"


def example() -> MenuBar:
    bar = MenuBar(width=60, height=1)
    file = bar.add_submenu("~F~ile")
    file.add_item("~O~pen...", Open, key="F3")
    file.add_item("~S~ave", Save, key="F2")
    file.add_line()
    file.add_item("E~x~it", Exit, key="Alt-X")
    file.add_item("Save ~a~s...", SaveAs, after="Save")
    window = bar.add_submenu("~W~indow")
    window.add_item("~Z~oom", ZoomWindow)
    window.add_item("~N~ext", NextWindow)
    return bar
```

Bir öğe, uygulamada bir şey onun komutunu çalıştırabildiği sürece etkindir: bir `commands:` bloğu ya da odaklanmış
widget'ta veya üst öğelerinden birinde bir `on_<command>` işleyicisi.

Girdiler uygulama çalışırken değiştirilebilir:

```python
from navml.widgets.menu.menu_bar import MenuBar

bar = MenuBar()
file = bar.add_submenu("~F~ile")
file.add_item("~O~pen", key="F3")
file.add_item("~Q~uit")
file.entry("Open").disabled = True    # greyed whatever its command says
file.entry("Quit").hidden = True      # left out of the box
file.remove_entry("Open")
```

## SubMenu, MenuItem ve MenuLine

| Widget | Nedir | Satırları |
|---|---|---|
| `SubMenu` | Çubukta ya da başka bir menünün içinde bir menü kutusu | `text`, `id`, `tooltip`, `help_topic`; bir pencere onu çubuğa eklediğinde `after`/`before` |
| `MenuItem` | Bir komut isteyen tek bir girdi | `text`, `command`, `key`, `tooltip`, `help_topic`, `ticked` |
| `MenuLine` | Bir ayırıcı | yok |

- Komutunu şu anda hiçbir şeyin çalıştıramadığı bir öğe gridir; `command`'ı olmayan bir öğe menü çubuğunda her zaman
  gridir (bir [PopupMenu](popup-menu.md) ise onu yanıt olarak verir).
- `key` yalnızca hiçbir tuş tablosu komutu bağlamıyorken gösterilir; bağlanmış bir tuş bağlamadan okunur.
- Bir öğenin yanındaki ✓ komutun `checks()`'idir; `ticked: True` onu her durumda işaretler.

## Tuşlar

| Tuş | Ne yapar |
|---|---|
| F10 | İlk menüyü aşağı açar |
| Alt+harf | Başlığı o harfi işaretleyen menüyü aşağı açar |
| Left, Right | Komşu menü |
| Up, Down, Home, End | Açık menüde hareket eder |
| Enter, harf | Vurgulanan ya da işaretli öğeyi çalıştırır |
| Esc | Menüyü kapatır |

## Ayrıca bakınız

- [`MenuBar`, kütüphane başvurusunda](../../../reference/navml/widgets/menu/menu_bar/menu_bar.md#menubar)
- [MenuBox](menu-box.md), [PopupMenu](popup-menu.md), [ContextMenu](context-menu.md)
- [Pencereler ve menüler](../10-windows-and-menus.md)
