<!-- source: 2dc25dfcc489 -->
# PopupMenu

Okno nabídky otevřené samostatně, kdekoli, které odpoví zvolenou položkou: `TMenuPopup` z Turbo Vision, to, co DOS
Navigator spouštěl, aby nad panelem nabídl písmena jednotek. Běží jako dialogové okno: `execute()` vrátí zvolenou
`MenuItem`, nebo None při Esc.

![Vyskakovací nabídka s titulkem „Go to“ a vedle ní otevřenou podnabídkou Recent](../../en/widgets/shots/popup-menu.svg)

Její položky nepotřebují příkaz: vyskakovací nabídka odpoví položkou a volající podle ní jedná. Položka, která
příkaz jmenuje, je zašedlá, dokud jej nic nedokáže spustit.

## Ve značkování

Položky jsou `SubMenu` deklarovaná jako každá nabídka; vyskakovací nabídka se vytváří a spouští z Pythonu:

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

## V Pythonu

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

Spusťte ji z úlohy, kterou obsluha zahájí, nikdy na ni nečekejte uvnitř obsluhy, a přečtěte odpověď:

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

## Vlastnosti

Všechny patří konstruktoru: `PopupMenu(menu, x, y, *, ...)`.

| Argument | Výchozí | Co to je |
|---|---|---|
| `menu` | prázdná `SubMenu` | Položky. |
| `x`, `y` | `0`, `0` | Levý horní roh okna na obrazovce; posune se zpět na ni, pokud by se nevešlo. |
| `current` | `-1` | Položka vybraná při otevření; -1 pro první, kterou vybrat lze. |
| `title`, `footer` | `""` | Popisky v horním a dolním rámečku okna. |
| `behind` | `None` | Widget, z jehož pohledu se rozhoduje, zda je příkaz položky povolen. |
| `keys` | `()` | Klávesy, které zavřou okno na vybrané položce; `pressed` říká kterou, `selected` kde. |
| `buttons` | `("left",)` | Tlačítka myši, která volí; místní nabídka přidává `"right"`. |
| `submenu` | `None` | `(index, current)`: podnabídka prvního okna, která se má hned otevřít, a její položka k výběru. |
| `hints` | `()` | Co říká řádek kláves, dokud je otevřená, jako dvojice `(label, caption)`. |
| `help_topic` | `""` | Co ukáže F1, když vybraná položka nejmenuje žádné téma. |

Po zavření je `selected` index položky, která byla vybraná, a `pressed` klávesa z `keys`, která ji zavřela, nebo
None. Okno vyšší než obrazovka se na ni zkrátí a posouvá se.

## Klávesy

| Klávesa | Co dělá |
|---|---|
| Up, Down, Home, End | Pohyb s přeskakováním oddělovačů a dokola |
| PgUp, PgDn | O výšku okna, když se posouvá |
| Enter, označené písmeno | Zvolí; podnabídka se otevře vedle své položky |
| Right, Left | Otevře vybranou podnabídku; zavře horní okno |
| Esc | Zavře horní okno; poslední odpoví None |
| F1 | Nápověda: `help_topic` vybrané položky |

Kliknutí zvolí to, nad čím se tlačítko uvolní; stisk mimo všechna okna vyskakovací nabídku zavře.

## Viz také

- [`PopupMenu` v referenční příručce knihovny](../../../reference/navml/widgets/menu/popup_menu/popup_menu.md#popupmenu)
- [MenuBox](menu-box.md), [ContextMenu](context-menu.md), [MenuBar](menu-bar.md)
- [Okna a nabídky](../10-windows-and-menus.md)
