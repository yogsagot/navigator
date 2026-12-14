<!-- source: ca34f140d756 -->
# MenuBar

Ekranın yuxarısı boyunca menyular sırası: Turbo Vision-un `TMenuBar`-ı. F10 və ya Alt+hərf menyunu aşağı açır.
Onun menyuları [SubMenu-lardır](#submenu-menuitem-və-menuline); hər biri elementlər, ayırıcılar və daha başqa alt
menyular saxlayır.

![File menyusu aşağı açılmış menyu zolağı](../../en/widgets/shots/menu-bar.svg)

## Nişanlamada

Menyular ağac kimi yazılır. Sətirdaxili forma hər elementi bir sətirdə saxlayır:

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

Hər alt menyuya `id` verin: Python onu bununla tapır (`main_menu.window`).
File elementləri hələ heç bir əmr göstərmir, ona görə də boz görünür: hər birinə tətbiqinizin emal etdiyi əmrin
`command=`-ini verin, aşağıdakı Python nümunəsində olduğu kimi.

## Python-da

`MenuBar` və `SubMenu` menyuları qurmaq və dəyişmək üçün eyni metodları paylaşır. Lövbər (`before=`, `after=`)
elementdir, onun tildasız ingiliscə başlığıdır və ya əmrdir.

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

Element tətbiqdə nəsə onun əmrini icra edə bildikcə aktivdir: `commands:` bloku və ya fokuslu vidcetdə ya onun
valideynlərindən birində `on_<command>` emaledicisi.

Elementləri tətbiq işləyərkən dəyişmək olar:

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

## SubMenu, MenuItem və MenuLine

| Vidcet | Nədir | Onun sətirləri |
|---|---|---|
| `SubMenu` | Zolaqda və ya başqa menyunun içində menyu qutusu | `text`, `id`, `tooltip`, `help_topic`; pəncərə onu zolağa əlavə edəndə `after`/`before` |
| `MenuItem` | Əmr istəyən bir element | `text`, `command`, `key`, `tooltip`, `help_topic`, `ticked` |
| `MenuLine` | Ayırıcı | yoxdur |

- Əmrini hazırda heç nəyin icra edə bilmədiyi element boz olur; `command`-ı olmayan element menyu zolağında həmişə
  bozdur (əvəzində ona [PopupMenu](popup-menu.md) cavab verir).
- `key` yalnız heç bir düymə cədvəli əmri bağlamadıqda göstərilir; bağlanmış düymə təyinatdan oxunur.
- Elementin yanındakı ✓ əmrin `checks()`-idir; `ticked: True` ondan asılı olmayaraq işarə qoyur.

## Düymələr

| Düymə | Nə edir |
|---|---|
| F10 | İlk menyunu aşağı açmaq |
| Alt+hərf | Başlığında həmin hərf işarələnmiş menyunu aşağı açmaq |
| Left, Right | Qonşu menyu |
| Up, Down, Home, End | Açıq menyuda hərəkət etmək |
| Enter, hərf | Vurğulanmış və ya işarələnmiş elementi icra etmək |
| Esc | Menyunu bağlamaq |

## Həmçinin baxın

- [`MenuBar` kitabxana arayışında](../../../reference/navml/widgets/menu/menu_bar/menu_bar.md#menubar)
- [MenuBox](menu-box.md), [PopupMenu](popup-menu.md), [ContextMenu](context-menu.md)
- [Pəncərələr və menyular](../10-windows-and-menus.md)
