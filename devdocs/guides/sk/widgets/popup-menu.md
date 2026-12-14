<!-- source: 2dc25dfcc489 -->
# PopupMenu

Rámček ponuky otvorený samostatne, kdekoľvek, ktorý odpovedá vybranou položkou: `TMenuPopup` z Turbo Vision, ktorým
DOS Navigator ponúkal písmená jednotiek nad panelom. Beží ako dialógové okno: `execute()` vráti vybraný `MenuItem`,
alebo None pri Esc.

![Vyskakovacia ponuka s titulkom „Go to“ a vedľa nej otvorenou podponukou Recent](../../en/widgets/shots/popup-menu.svg)

Jej položky nepotrebujú príkaz: vyskakovacia ponuka odpovedá položkou a volajúci podľa nej koná. Položka, ktorá
príkaz uvádza, je zošedená, kým ho nič nedokáže spustiť.

## V značkovaní

Položky sú `SubMenu`, deklarované ako každá ponuka; vyskakovacia ponuka sa vytvára a spúšťa z Pythonu:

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

## V Pythone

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

Spustite ju z úlohy, ktorú obsluha spustí, nikdy na ňu nečakajte vo vnútri obsluhy, a prečítajte odpoveď:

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

Všetky patria konštruktoru: `PopupMenu(menu, x, y, *, ...)`.

| Argument | Predvolená hodnota | Čo to je |
|---|---|---|
| `menu` | prázdne `SubMenu` | Položky. |
| `x`, `y` | `0`, `0` | Ľavý horný roh rámčeka na obrazovke; ak by sa nezmestil, posunie sa späť na ňu. |
| `current` | `-1` | Položka vybraná pri otvorení; -1 pre prvú, ktorá môže byť vybraná. |
| `title`, `footer` | `""` | Popisy v hornom a dolnom okraji rámčeka. |
| `behind` | `None` | Widget, z ktorého pohľadu sa rozhoduje, či je príkaz položky povolený. |
| `keys` | `()` | Klávesy, ktoré zavrú rámček na vybranej položke; `pressed` hovorí ktorý, `selected` kde. |
| `buttons` | `("left",)` | Tlačidlá myši, ktoré vyberajú; kontextová ponuka pridáva `"right"`. |
| `submenu` | `None` | `(index, current)`: podponuka prvého rámčeka, ktorá sa otvorí hneď, a jej položka, ktorá sa vyberie. |
| `hints` | `()` | Čo hovorí lišta klávesov, kým je ponuka otvorená, ako dvojice `(label, caption)`. |
| `help_topic` | `""` | Čo ukáže F1, keď vybraná položka neuvádza žiadnu tému. |

Po zatvorení je `selected` index položky, ktorá bola vybraná, a `pressed` kláves z `keys`, ktorý ju zavrel, alebo
None. Rámček vyšší ako obrazovka sa na ňu oreže a roluje.

## Klávesy

| Kláves | Čo robí |
|---|---|
| Up, Down, Home, End | Pohyb s preskakovaním oddeľovačov a s prechodom dokola |
| PgUp, PgDn | O výšku rámčeka, keď roluje |
| Enter, vyznačené písmeno | Výber; podponuka sa otvorí vedľa svojej položky |
| Right, Left | Otvorí vybranú podponuku; zavrie horný rámček |
| Esc | Zavrie horný rámček; posledný odpovie None |
| F1 | Pomoc: `help_topic` vybranej položky |

Kliknutie vyberie to, na čom sa tlačidlo uvoľní; stlačenie mimo všetkých rámčekov vyskakovaciu ponuku zavrie.

## Pozri tiež

- [`PopupMenu` v referenčnej príručke knižnice](../../../reference/navml/widgets/menu/popup_menu/popup_menu.md#popupmenu)
- [MenuBox](menu-box.md), [ContextMenu](context-menu.md), [MenuBar](menu-bar.md)
- [Okná a ponuky](../10-windows-and-menus.md)
