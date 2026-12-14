<!-- source: 2dc25dfcc489 -->
# PopupMenu

En menyboks åpnet for seg selv, hvor som helst, som svarer med oppføringen som ble valgt: Turbo Visions `TMenuPopup`, det DOS Navigator kjørte for å tilby stasjonsbokstavene over et panel. Den kjører slik en dialogboks gjør: `execute()` returnerer `MenuItem` som ble valgt, eller None ved Esc.

![En popup med tittelen «Go to» med undermenyen Recent åpen ved siden av](../../en/widgets/shots/popup-menu.svg)

Oppføringene trenger ingen kommando: popupen svarer med menyvalget, og den som kalte den, handler ut fra det. Et menyvalg som faktisk angir en kommando, er grått så lenge ingenting kan kjøre den.

## I markering

Oppføringene er en `SubMenu`, deklarert som enhver meny; popupen lages og kjøres fra Python:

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

Kjør den fra en oppgave behandleren starter, aldri med await inne i behandleren, og les svaret:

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

## Egenskaper

Alle er konstruktørens: `PopupMenu(menu, x, y, *, ...)`.

| Argument | Standard | Hva det er |
|---|---|---|
| `menu` | en tom `SubMenu` | Oppføringene. |
| `x`, `y` | `0`, `0` | Boksens øvre venstre hjørne på skjermen; flyttes tilbake på den hvis den ikke får plass. |
| `current` | `-1` | Oppføringen som er valgt når den åpnes; -1 for den første som kan være det. |
| `title`, `footer` | `""` | Tekster i boksens øverste og nederste ramme. |
| `behind` | `None` | Widgeten hvis ståsted avgjør om en oppførings kommando er aktivert. |
| `keys` | `()` | Taster som lukker boksen på den valgte oppføringen; `pressed` sier hvilken, `selected` hvor. |
| `buttons` | `("left",)` | Museknappene som velger; en kontekstmeny legger til `"right"`. |
| `submenu` | `None` | `(index, current)`: en undermeny i den første boksen som skal åpnes med en gang, og oppføringen i den som skal velges. |
| `hints` | `()` | Hva tastelinjen sier mens den er oppe, som par `(label, caption)`. |
| `help_topic` | `""` | Hva F1 viser når den valgte oppføringen ikke angir noe emne. |

Etter at den er lukket, er `selected` indeksen til oppføringen som var valgt, og `pressed` tasten fra `keys` som lukket den, eller None. En boks som er høyere enn skjermen, kuttes til den og ruller.

## Taster

| Tast | Hva den gjør |
|---|---|
| Up, Down, Home, End | Flytt, forbi skillelinjene og rundt fra ende til ende |
| PgUp, PgDn | En boks' høyde, når den ruller |
| Enter, den markerte bokstaven | Velg; en undermeny åpnes ved siden av oppføringen sin |
| Right, Left | Åpne den valgte undermenyen; lukk den øverste boksen |
| Esc | Lukk den øverste boksen; den siste svarer None |
| F1 | Hjelp: den valgte oppføringens `help_topic` |

Et klikk velger det knappen slippes på; et trykk utenfor alle boksene lukker popupen.

## Se også

- [`PopupMenu` i bibliotekreferansen](../../../reference/navml/widgets/menu/popup_menu/popup_menu.md#popupmenu)
- [MenuBox](menu-box.md), [ContextMenu](context-menu.md), [MenuBar](menu-bar.md)
- [Vinduer og menyer](../10-windows-and-menus.md)
