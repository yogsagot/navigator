<!-- source: 2dc25dfcc489 -->
# PopupMenu

Valmyndarkassi opnaður einn og sér, hvar sem er, sem svarar með atriðinu sem var valið: `TMenuPopup` Turbo Vision,
það sem DOS Navigator keyrði til að bjóða drifstafina yfir spjaldi. Hann keyrir eins og svargluggi: `execute()`
skilar `MenuItem` sem var valið, eða None fyrir Esc.

![Sprettivalmynd með titlinum „Go to“ og undirvalmyndina Recent opna við hliðina](../../en/widgets/shots/popup-menu.svg)

Atriði hennar þurfa enga skipun: sprettivalmyndin svarar með atriðinu og sá sem kallaði bregst við því. Atriði sem
nefnir skipun er gráað meðan ekkert getur keyrt hana.

## Í ívafi

Atriðin eru `SubMenu`, lýst eins og hverri annarri valmynd; sprettivalmyndin er búin til og keyrð úr Python:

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

## Í Python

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

Keyrðu hana úr verki sem meðhöndlarinn ræsir, aldrei með bið inni í meðhöndlaranum, og lestu svarið:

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

## Eiginleikar

Allir tilheyra smiðnum: `PopupMenu(menu, x, y, *, ...)`.

| Viðfang | Sjálfgefið | Hvað það er |
|---|---|---|
| `menu` | tóm `SubMenu` | Atriðin. |
| `x`, `y` | `0`, `0` | Efra vinstra horn kassans á skjánum; fært aftur inn á hann ef hann kæmist ekki fyrir. |
| `current` | `-1` | Atriðið sem er valið þegar hún opnast; -1 fyrir það fyrsta sem getur verið það. |
| `title`, `footer` | `""` | Yfirskriftir í efri og neðri ramma kassans. |
| `behind` | `None` | Viðmótshlutinn sem ræður, frá sínum sjónarhóli, hvort skipun atriðis er virk. |
| `keys` | `()` | Lyklar sem loka kassanum á atriðinu sem er valið; `pressed` segir hvaða lykill, `selected` hvar. |
| `buttons` | `("left",)` | Músarhnapparnir sem velja; samhengisvalmynd bætir við `"right"`. |
| `submenu` | `None` | `(index, current)`: undirvalmynd fyrsta kassans sem opnast strax, og atriði hennar sem á að velja. |
| `hints` | `()` | Hvað lyklastikan segir meðan hún er uppi, sem pör `(label, caption)`. |
| `help_topic` | `""` | Hvað F1 sýnir þegar valið atriði nefnir ekkert efni. |

Eftir að hún lokast er `selected` vísir atriðisins sem var valið og `pressed` sá lykill úr `keys` sem lokaði henni,
eða None. Kassi sem er hærri en skjárinn er styttur að honum og skrunar.

## Lyklar

| Lykill | Hvað hann gerir |
|---|---|
| Up, Down, Home, End | Færir, sleppir skillínum og fer hringinn |
| PgUp, PgDn | Hæð kassans, þegar hann skrunar |
| Enter, merkti stafurinn | Velur; undirvalmynd opnast við hlið atriðis síns |
| Right, Left | Opnar valda undirvalmynd; lokar efsta kassanum |
| Esc | Lokar efsta kassanum; sá síðasti svarar None |
| F1 | Hjálp: `help_topic` valda atriðisins |

Smellur velur það sem músarhnappnum er sleppt yfir; ýting utan allra kassa lokar sprettivalmyndinni.

## Sjá einnig

- [`PopupMenu` í uppflettiriti forritasafns](../../../reference/navml/widgets/menu/popup_menu/popup_menu.md#popupmenu)
- [MenuBox](menu-box.md), [ContextMenu](context-menu.md), [MenuBar](menu-bar.md)
- [Gluggar og valmyndir](../10-windows-and-menus.md)
