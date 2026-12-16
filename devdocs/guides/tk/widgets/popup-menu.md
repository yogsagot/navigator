<!-- source: 2dc25dfcc489 -->
# PopupMenu

Islendik ýerde, özbaşdak açylýan we saýlanan element bilen jogap berýän menýu gutusy: Turbo Vision-yň `TMenuPopup`-y,
DOS Navigator-yň panelyň üstünde disk harplaryny hödürlemek üçin işledeni. Ol dialog penjiresi ýaly işleýär:
`execute()` saýlanan `MenuItem`-i, Esc üçin bolsa None gaýtarýar.

![Sözbaşysy "Go to" bolan açylýan menýu, onuň ýanynda Recent kiçi menýusy açyk](../../en/widgets/shots/popup-menu.svg)

Onuň elementlerine buýruk gerek däl: açylýan menýu element bilen jogap berýär, çagyryjy bolsa şoňa görä hereket edýär.
Buýrugy görkezýän element hiç zat ony işledip bilmeýän wagty çal bolýar.

## Belgilemede

Elementler islendik menýu ýaly yglan edilýän `SubMenu`-dyr; açylýan menýu Python-dan döredilýär we işledilýär:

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

Ony işleýjiniň içinde garaşman, işleýjiniň başladýan ýumşundan (task) işlediň we jogaby okaň:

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

## Häsiýetler

Hemmesi konstruktoryňky: `PopupMenu(menu, x, y, *, ...)`.

| Argument | Adaty baha | Näme |
|---|---|---|
| `menu` | boş `SubMenu` | Elementler. |
| `x`, `y` | `0`, `0` | Gutynyň ekrandaky ýokarky çep burçy; sygmajak bolsa ekrana yzyna süýşürilýär. |
| `current` | `-1` | Açylanda saýlanan element; mümkin bolan birinjisi üçin -1. |
| `title`, `footer` | `""` | Gutynyň ýokarky we aşaky çarçuwasyndaky ýazgylar. |
| `behind` | `None` | Nukdaýnazary elementiň buýrugynyň açykdygyny çözýän widjet. |
| `keys` | `()` | Gutyny saýlanan elementde ýapýan düwmeler; haýsydygyny `pressed`, nirededigini `selected` aýdýar. |
| `buttons` | `("left",)` | Saýlaýan syçan düwmeleri; kontekst menýusy `"right"`-y goşýar. |
| `submenu` | `None` | `(index, current)`: birinji gutynyň derrew açyljak kiçi menýusy we onda saýlanjak element. |
| `hints` | `()` | Ol açyk wagty düwme zolagynyň aýdýan zady, `(label, caption)` jübütleri hökmünde. |
| `help_topic` | `""` | Saýlanan element hiç bir mowzuk görkezmeýän bolsa, F1-iň görkezýän zady. |

Ol ýapylandan soň `selected` saýlanyp duran elementiň indeksi, `pressed` bolsa ony ýapan `keys` düwmesi ýa-da None.
Ekrandan beýik guty ekrana görä kesilýär we aýlanýar.

## Düwmeler

| Düwme | Näme edýär |
|---|---|
| Up, Down, Home, End | Aýyryjy çyzyklary geçip we aýlanyp hereket etmek |
| PgUp, PgDn | Guty aýlanýan bolsa, onuň beýikligi |
| Enter, bellenen harp | Saýlamak; kiçi menýu öz elementiniň ýanynda açylýar |
| Right, Left | Saýlanan kiçi menýuny açmak; ýokarky gutyny ýapmak |
| Esc | Ýokarky gutyny ýapmak; soňkusy None jogap berýär |
| F1 | Kömek: saýlanan elementiň `help_topic`-i |

Basmak, düwmäniň goýberilen ýerindäki zady saýlaýar; ähli gutularyň daşynda basmak açylýan menýuny ýapýar.

## Şeýle hem serediň

- [`PopupMenu` kitaphana salgylanmasynda](../../../reference/navml/widgets/menu/popup_menu/popup_menu.md#popupmenu)
- [MenuBox](menu-box.md), [ContextMenu](context-menu.md), [MenuBar](menu-bar.md)
- [Penjireler we menýular](../10-windows-and-menus.md)
