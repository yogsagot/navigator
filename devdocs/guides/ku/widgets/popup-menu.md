<!-- source: 2dc25dfcc489 -->
# PopupMenu

Qutiyeke menuyê ku bi serê xwe, li her derê, vedibe û bi tomara hilbijartî bersiv dide: `TMenuPopup`-a Turbo
Vision-ê, ya ku DOS Navigator dixebitand da ku tîpên dîskan li ser panelekê pêşkêş bike. Ew wekî diyalogekê dixebite:
`execute()` `MenuItem`-a hilbijartî vedigerîne, an ji bo Esc None.

![Popupek bi sernavê "Go to" ku submenuya wê ya Recent li kêleka wê vekirî ye](../../en/widgets/shots/popup-menu.svg)

Tomarên wê hewceyî fermanê nînin: popup bi tomarê bersiv dide, û yê ku bang kiriye li ser wê tevdigere. Tomarek ku
fermanekê bi nav dike gewr e dema ku tiştek nikare wê bixebitîne.

## Di nîşankirinê de

Tomar `SubMenu`-yek in, wekî her menuyê tên danezandin; popup ji Python-ê tê çêkirin û xebitandin:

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

## Di Python-ê de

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

Wê ji erkekê (task) ku handler dide destpêkirin bixebitîne, qet di hundirê handler-ê de await neke, û bersivê bixwîne:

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

## Taybetmendî

Hemû yên constructor-ê ne: `PopupMenu(menu, x, y, *, ...)`.

| Argûman | Pêşdanasîn | Çi ye |
|---|---|---|
| `menu` | `SubMenu`-yeke vala | Tomar. |
| `x`, `y` | `0`, `0` | Goşeya jor-çepê ya qutiyê li ser ekranê; ger cih nebe, dîsa tê xistin ser ekranê. |
| `current` | `-1` | Tomara ku dema vedibe hilbijartî ye; -1 ji bo ya yekem a ku dikare be. |
| `title`, `footer` | `""` | Sernav di çarçoveya jorîn û jêrîn a qutiyê de. |
| `behind` | `None` | Widgeta ku ji nêrîna wê tê biryardan ka fermana tomarekê çalak e an na. |
| `keys` | `()` | Bişkojkên ku qutiyê li ser tomara hilbijartî digirin; `pressed` dibêje kîjan, `selected` li ku. |
| `buttons` | `("left",)` | Bişkojkên mişkê yên ku hildibijêrin; menuya naverokê `"right"` lê zêde dike. |
| `submenu` | `None` | `(index, current)`: submenuyeke qutiya yekem ku yekser vebe, û tomara wê ya ku were hilbijartin. |
| `hints` | `()` | Dema ku vekirî ye rêza bişkojkan çi dibêje, wekî cotên `(label, caption)`. |
| `help_topic` | `""` | Dema tomara hilbijartî tu mijarê bi nav nake, F1 çi nîşan dide. |

Piştî ku digire, `selected` îndeksa tomara ku hilbijartî bû ye û `pressed` bişkojka ji `keys` ya ku ew girt, an
None. Qutiyeke ji ekranê bilindtir li gorî wê tê birîn û digere.

## Bişkojk

| Bişkojk | Çi dike |
|---|---|
| Up, Down, Home, End | Diçe, xetan derbas dike û li dawiyê dizivire serî |
| PgUp, PgDn | Bi qasî bilindahiya qutiyê, dema digere |
| Enter, tîpa nîşankirî | Hildibijêre; submenuyek li kêleka tomara xwe vedibe |
| Right, Left | Submenuya hilbijartî vedike; qutiya jorîn digire |
| Esc | Qutiya jorîn digire; ya dawî bi None bersiv dide |
| F1 | Alîkarî: `help_topic`-a tomara hilbijartî |

Tikandinek ya ku li ser tê berdan hildibijêre; pêlkirinek li derveyî hemû qutiyan popupê digire.

## Binêre jî

- [`PopupMenu` di referansa pirtûkxaneyê de](../../../reference/navml/widgets/menu/popup_menu/popup_menu.md#popupmenu)
- [MenuBox](menu-box.md), [ContextMenu](context-menu.md), [MenuBar](menu-bar.md)
- [Pace û menu](../10-windows-and-menus.md)
