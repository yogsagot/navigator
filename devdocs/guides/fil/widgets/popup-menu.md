<!-- source: 2dc25dfcc489 -->
# PopupMenu

Isang kahon ng menu na binubuksan nang mag-isa, kahit saan, na sumasagot ng napiling entry: ang `TMenuPopup` ng
Turbo Vision, ang pinapatakbo ng DOS Navigator para ialok ang mga titik ng drive sa ibabaw ng isang panel. Tumatakbo
ito gaya ng dialog box: ibinabalik ng `execute()` ang napiling `MenuItem`, o None para sa Esc.

![Isang popup na may pamagat na "Go to" na bukas sa tabi nito ang submenu nitong Recent](../../en/widgets/shots/popup-menu.svg)

Hindi kailangan ng utos ang mga entry nito: sumasagot ang popup ng item, at ang tumawag ang kumikilos ayon dito.
Kulay-abo ang item na nagpapangalan ng utos habang walang makapagpapatakbo nito.

## Sa markup

Ang mga entry ay isang `SubMenu`, idinedeklara gaya ng anumang menu; ginagawa at pinapatakbo ang popup mula sa
Python:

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

## Sa Python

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

Patakbuhin ito mula sa isang task na sinisimulan ng handler, hindi kailanman ina-await sa loob ng handler, at basahin
ang sagot:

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

## Mga property

Lahat ay sa constructor: `PopupMenu(menu, x, y, *, ...)`.

| Argument | Default | Ano ito |
|---|---|---|
| `menu` | walang lamang `SubMenu` | Ang mga entry. |
| `x`, `y` | `0`, `0` | Ang kaliwang itaas na sulok ng kahon sa screen; ibinabalik dito kung hindi ito kakasya. |
| `current` | `-1` | Ang entry na napili pagbukas nito; -1 para sa unang mapipili. |
| `title`, `footer` | `""` | Mga caption sa itaas at ibabang frame ng kahon. |
| `behind` | `None` | Ang widget na ang pananaw ang nagpapasya kung naka-enable ang utos ng isang entry. |
| `keys` | `()` | Mga key na nagsasara ng kahon sa napiling entry; sinasabi ng `pressed` kung alin, ng `selected` kung saan. |
| `buttons` | `("left",)` | Ang mga button ng mouse na pumipili; idinadagdag ng context menu ang `"right"`. |
| `submenu` | `None` | `(index, current)`: isang submenu ng unang kahon na bubuksan agad, at ang entry nitong pipiliin. |
| `hints` | `()` | Ang sinasabi ng key bar habang bukas ito, bilang mga pares na `(label, caption)`. |
| `help_topic` | `""` | Ang ipinapakita ng F1 kapag walang topic na pinapangalanan ang napiling entry. |

Pagkasara nito, ang `selected` ay ang index ng entry na napili at ang `pressed` ay ang key mula sa `keys` na nagsara
nito, o None. Ang kahong mas mataas kaysa sa screen ay pinuputol ayon dito at nag-i-scroll.

## Mga key

| Key | Ginagawa nito |
|---|---|
| Up, Down, Home, End | Gumalaw, nilalaktawan ang mga linya at umiikot pabalik |
| PgUp, PgDn | Ang taas ng isang kahon, kapag nag-i-scroll ito |
| Enter, ang minarkahang titik | Pumili; bumubukas ang submenu sa tabi ng entry nito |
| Right, Left | Buksan ang napiling submenu; isara ang pinakaitaas na kahon |
| Esc | Isara ang pinakaitaas na kahon; sumasagot ng None ang huli |
| F1 | Tulong: ang `help_topic` ng napiling entry |

Pumipili ang pag-click ng kung saan ito binitawan; isinasara ng pagpindot sa labas ng lahat ng kahon ang popup.

## Tingnan din

- [`PopupMenu` sa sanggunian ng library](../../../reference/navml/widgets/menu/popup_menu/popup_menu.md#popupmenu)
- [MenuBox](menu-box.md), [ContextMenu](context-menu.md), [MenuBar](menu-bar.md)
- [Mga window at menu](../10-windows-and-menus.md)
