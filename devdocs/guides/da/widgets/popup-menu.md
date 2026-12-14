<!-- source: 2dc25dfcc489 -->
# PopupMenu

En menuboks, der åbnes for sig selv, hvor som helst, og svarer med den valgte post: Turbo Visions `TMenuPopup`, som
DOS Navigator kørte for at tilbyde drevbogstaverne over et panel. Den kører, som en dialogboks gør: `execute()`
returnerer den valgte `MenuItem` eller None ved Esc.

![En popup med titlen "Go to" og sin undermenu Recent åben ved siden af](../../en/widgets/shots/popup-menu.svg)

Dens poster behøver ingen kommando: popuppen svarer med punktet, og den, der kalder, handler på det. Et punkt, der
angiver en kommando, er gråt, så længe intet kan køre den.

## I markup

Posterne er en `SubMenu`, erklæret som enhver menu; popuppen laves og køres fra Python:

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

## I Python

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

Kør den fra en opgave, som handleren starter, aldrig afventet inde i handleren, og læs svaret:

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

## Egenskaber

Alle er konstruktørens: `PopupMenu(menu, x, y, *, ...)`.

| Argument | Standard | Hvad det er |
|---|---|---|
| `menu` | en tom `SubMenu` | Posterne. |
| `x`, `y` | `0`, `0` | Boksens øverste venstre hjørne på skærmen; flyttes tilbage på den, hvis den ikke ville passe. |
| `current` | `-1` | Den post, der er valgt, når den åbner; -1 for den første, der kan være det. |
| `title`, `footer` | `""` | Tekster i boksens øverste og nederste ramme. |
| `behind` | `None` | Den widget, hvis synspunkt afgør, om en posts kommando er aktiveret. |
| `keys` | `()` | Taster, der lukker boksen på den valgte post; `pressed` siger hvilken, `selected` hvor. |
| `buttons` | `("left",)` | De museknapper, der vælger; en kontekstmenu tilføjer `"right"`. |
| `submenu` | `None` | `(index, current)`: en undermenu i den første boks, der åbnes med det samme, og dens post, der skal vælges. |
| `hints` | `()` | Hvad tastelinjen siger, mens den er oppe, som par af `(label, caption)`. |
| `help_topic` | `""` | Hvad F1 viser, når den valgte post ikke angiver noget emne. |

Når den er lukket, er `selected` indekset for den post, der var valgt, og `pressed` den tast fra `keys`, der lukkede
den, eller None. En boks, der er højere end skærmen, skæres til den og ruller.

## Taster

| Tast | Hvad den gør |
|---|---|
| Up, Down, Home, End | Flyt, spring skillelinjer over og fortsæt rundt |
| PgUp, PgDn | En boks' højde, når den ruller |
| Enter, det markerede bogstav | Vælg; en undermenu åbner ved siden af sin post |
| Right, Left | Åbn den valgte undermenu; luk den øverste boks |
| Esc | Luk den øverste boks; den sidste svarer None |
| F1 | Hjælp: den valgte posts `help_topic` |

Et klik vælger det, knappen slippes over; et tryk uden for alle bokse lukker popuppen.

## Se også

- [`PopupMenu` i biblioteksreferencen](../../../reference/navml/widgets/menu/popup_menu/popup_menu.md#popupmenu)
- [MenuBox](menu-box.md), [ContextMenu](context-menu.md), [MenuBar](menu-bar.md)
- [Vinduer og menuer](../10-windows-and-menus.md)
