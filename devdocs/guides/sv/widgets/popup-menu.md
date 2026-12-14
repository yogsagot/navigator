<!-- source: 2dc25dfcc489 -->
# PopupMenu

En menyruta som öppnas för sig själv, var som helst, och svarar med den valda posten: Turbo Visions `TMenuPopup`,
det som DOS Navigator körde för att erbjuda enhetsbokstäverna över en panel. Den körs som en dialogruta: `execute()`
returnerar det valda `MenuItem`, eller None för Esc.

![Ett popupfönster med titeln ”Go to” och dess undermeny Recent öppen bredvid](../../en/widgets/shots/popup-menu.svg)

Dess poster behöver inget kommando: popupfönstret svarar med menyalternativet, och anroparen agerar på det. Ett
alternativ som anger ett kommando är gråat medan ingenting kan köra det.

## I märkspråket

Posterna är en `SubMenu`, deklarerad som vilken meny som helst; popupfönstret skapas och körs från Python:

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

Kör det från en uppgift som hanteraren startar, aldrig inväntat inuti hanteraren, och läs svaret:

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

Alla hör till konstruktorn: `PopupMenu(menu, x, y, *, ...)`.

| Argument | Standard | Vad det är |
|---|---|---|
| `menu` | en tom `SubMenu` | Posterna. |
| `x`, `y` | `0`, `0` | Rutans övre vänstra hörn på skärmen; flyttas tillbaka in på den om den inte skulle få plats. |
| `current` | `-1` | Posten som är vald när den öppnas; -1 för den första som kan vara det. |
| `title`, `footer` | `""` | Rubriker i rutans övre och nedre ram. |
| `behind` | `None` | Den widget vars synvinkel avgör om en posts kommando är aktiverat. |
| `keys` | `()` | Tangenter som stänger rutan på den valda posten; `pressed` säger vilken, `selected` var. |
| `buttons` | `("left",)` | Musknapparna som väljer; en snabbmeny lägger till `"right"`. |
| `submenu` | `None` | `(index, current)`: en undermeny i den första rutan som öppnas direkt, och dess post att välja. |
| `hints` | `()` | Vad tangentraden säger medan den är uppe, som par `(label, caption)`. |
| `help_topic` | `""` | Vad F1 visar när den valda posten inte anger något ämne. |

När den har stängts är `selected` index för den post som var vald och `pressed` den tangent ur `keys` som stängde
den, eller None. En ruta som är högre än skärmen kapas till den och rullar.

## Tangenter

| Tangent | Vad den gör |
|---|---|
| Up, Down, Home, End | Flytta, med avgränsarna överhoppade och runt från slutet till början |
| PgUp, PgDn | En rutas höjd, när den rullar |
| Enter, den markerade bokstaven | Välj; en undermeny öppnas bredvid sin post |
| Right, Left | Öppna den valda undermenyn; stäng den översta rutan |
| Esc | Stäng den översta rutan; den sista svarar None |
| F1 | Hjälp: den valda postens `help_topic` |

Ett klick väljer det som knappen släpps över; ett tryck utanför alla rutor stänger popupfönstret.

## Se även

- [`PopupMenu` i biblioteksreferensen](../../../reference/navml/widgets/menu/popup_menu/popup_menu.md#popupmenu)
- [MenuBox](menu-box.md), [ContextMenu](context-menu.md), [MenuBar](menu-bar.md)
- [Fönster och menyer](../10-windows-and-menus.md)
