<!-- source: 2dc25dfcc489 -->
# PopupMenu

Een menuvak dat op zichzelf wordt geopend, op een willekeurige plek, en antwoordt met het gekozen item: de
`TMenuPopup` van Turbo Vision, wat DOS Navigator uitvoerde om de stationsletters boven een paneel aan te bieden. Het
draait zoals een dialoogvenster: `execute()` geeft het gekozen `MenuItem` terug, of None bij Esc.

![Een popup met de titel "Go to" en zijn submenu Recent ernaast geopend](../../en/widgets/shots/popup-menu.svg)

Zijn items hebben geen opdracht nodig: de popup antwoordt met het item, en de aanroeper handelt ernaar. Een item dat
wel een opdracht noemt is grijs zolang niets die kan uitvoeren.

## In opmaak

De items zijn een `SubMenu`, gedeclareerd zoals elk menu; de popup wordt vanuit Python gemaakt en uitgevoerd:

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

## In Python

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

Voer het uit vanuit een taak die de handler start, nooit afgewacht binnen de handler, en lees het antwoord:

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

## Eigenschappen

Ze zijn allemaal van de constructor: `PopupMenu(menu, x, y, *, ...)`.

| Argument | Standaard | Wat het is |
|---|---|---|
| `menu` | een leeg `SubMenu` | De items. |
| `x`, `y` | `0`, `0` | De linkerbovenhoek van het vak op het scherm; teruggeschoven als het niet zou passen. |
| `current` | `-1` | Het item dat geselecteerd is bij het openen; -1 voor het eerste dat dat kan zijn. |
| `title`, `footer` | `""` | Opschriften in het bovenste en onderste kader van het vak. |
| `behind` | `None` | De widget vanuit wiens standpunt wordt bepaald of de opdracht van een item ingeschakeld is. |
| `keys` | `()` | Toetsen die het vak sluiten op het geselecteerde item; `pressed` zegt welke, `selected` waar. |
| `buttons` | `("left",)` | De muisknoppen die kiezen; een contextmenu voegt `"right"` toe. |
| `submenu` | `None` | `(index, current)`: een submenu van het eerste vak dat meteen opengaat, en het item ervan dat geselecteerd wordt. |
| `hints` | `()` | Wat de toetsenbalk zegt zolang het open is, als paren `(label, caption)`. |
| `help_topic` | `""` | Wat F1 toont wanneer het geselecteerde item geen onderwerp noemt. |

Na het sluiten is `selected` de index van het item dat geselecteerd was en `pressed` de toets uit `keys` die het
sloot, of None. Een vak dat hoger is dan het scherm wordt erop afgesneden en scrolt.

## Toetsen

| Toets | Wat het doet |
|---|---|
| Up, Down, Home, End | Bewegen, scheidingslijnen overslaand en rondgaand |
| PgUp, PgDn | De hoogte van een vak, wanneer het scrolt |
| Enter, de gemarkeerde letter | Kiezen; een submenu opent naast zijn item |
| Right, Left | Het geselecteerde submenu openen; het bovenste vak sluiten |
| Esc | Sluit het bovenste vak; het laatste antwoordt None |
| F1 | Help: de `help_topic` van het geselecteerde item |

Een klik kiest datgene waarop hij wordt losgelaten; een druk buiten elk vak sluit de popup.

## Zie ook

- [`PopupMenu` in de bibliotheekreferentie](../../../reference/navml/widgets/menu/popup_menu/popup_menu.md#popupmenu)
- [MenuBox](menu-box.md), [ContextMenu](context-menu.md), [MenuBar](menu-bar.md)
- [Vensters en menu's](../10-windows-and-menus.md)
