<!-- source: ca34f140d756 -->
# MenuBar

Rêza menuyan li jorê ekranê: `TMenuBar`-a Turbo Vision-ê. F10 an Alt+tîp menuyekê dadixe. Menuyên wê
[SubMenu](#submenu-menuitem-û-menuline) ne; her yek tomar, xetên veqetandinê û submenuyên din digire.

![Rêza menuyê bi menuya File ya daxistî](../../en/widgets/shots/menu-bar.svg)

## Di nîşankirinê de

Menu wekî darekê tên nivîsandin. Şikla di rêzê de her tomarê di rêzekê de dihêle:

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

`id`-ekê bide her submenuyê: Python bi wê wê dibîne (`main_menu.window`). Tomarên File hîn tu fermanê bi nav nakin,
ji ber vê yekê gewr xuya dibin: `command=`-a fermaneke ku sepana te bi rê ve dibe bide her yekê, wekî mînaka Python-ê
ya li jêr dike.

## Di Python-ê de

`MenuBar` û `SubMenu` ji bo avakirin û guhertina menuyan heman metodan parve dikin. Lengerek (`before=`, `after=`)
tomarek e, sernavê wê yê îngilîzî bê tildeyan, an fermanek e.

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

Tomarek çalak e dema ku tiştek di sepanê de dikare fermana wê bixebitîne: blokeke `commands:`, an handler-eke
`on_<command>` li ser widgeta di fokusê de an yek ji dêûbavên wê.

Dema sepan dixebite tomar dikarin werin guhertin:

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

## SubMenu, MenuItem û MenuLine

| Widget | Çi ye | Rêzên wê |
|---|---|---|
| `SubMenu` | Qutiyeke menuyê, li ser rêzê an di hundirê menuyeke din de | `text`, `id`, `tooltip`, `help_topic`; `after`/`before` dema pacek wê li rêzê zêde dike |
| `MenuItem` | Tomarek ku fermanekê dixwaze | `text`, `command`, `key`, `tooltip`, `help_topic`, `ticked` |
| `MenuLine` | Xeta veqetandinê | tune |

- Tomarek ku niha tiştek nikare fermana wê bixebitîne gewr e; tomarek bê `command` di rêza menuyê de her dem gewr e
  (li şûna wê [PopupMenu](popup-menu.md) bi wê bersiv dide).
- `key` tenê dema ku tu tabloya bişkojkan fermanê girê nede tê nîşandan; bişkojkeke girêdayî ji girêdanê tê xwendin.
- ✓-a li kêleka tomarekê `checks()`-a fermanê ye; `ticked: True` bi her awayî nîşanê datîne.

## Bişkojk

| Bişkojk | Çi dike |
|---|---|
| F10 | Menuya yekem dadixe |
| Alt+tîp | Menuya ku sernavê wê wê tîpê nîşan dike dadixe |
| Left, Right | Menuya cîran |
| Up, Down, Home, End | Di menuya vekirî de diçe |
| Enter, tîp | Tomara ronîkirî, an ya nîşankirî, dixebitîne |
| Esc | Menuyê digire |

## Binêre jî

- [`MenuBar` di referansa pirtûkxaneyê de](../../../reference/navml/widgets/menu/menu_bar/menu_bar.md#menubar)
- [MenuBox](menu-box.md), [PopupMenu](popup-menu.md), [ContextMenu](context-menu.md)
- [Pace û menu](../10-windows-and-menus.md)
