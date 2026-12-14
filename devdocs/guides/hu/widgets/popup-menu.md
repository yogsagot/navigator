<!-- source: 2dc25dfcc489 -->
# PopupMenu

Önállóan, bárhol megnyitott menüdoboz, amely a választott bejegyzéssel válaszol: a Turbo Vision `TMenuPopup`-ja, az,
amit a DOS Navigator a meghajtóbetűk felkínálására futtatott egy panel fölött. Úgy fut, ahogyan egy párbeszédablak:
az `execute()` a választott `MenuItem`-et adja vissza, Esc esetén pedig None-t.

![Egy „Go to” című felugró menü, mellette nyitva a Recent almenüje](../../en/widgets/shots/popup-menu.svg)

A bejegyzéseinek nincs szükségük parancsra: a felugró menü a menüponttal válaszol, és a hívó cselekszik ennek
alapján. Az a menüpont, amely mégis megnevez egy parancsot, szürke, amíg semmi sem tudja futtatni.

## A jelölőnyelvben

A bejegyzések egy `SubMenu`, amelyet bármely menühöz hasonlóan deklarál; a felugró menüt Pythonból készíti és
futtatja:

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

## Pythonban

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

Futtassa egy olyan feladatból, amelyet a kezelő indít el, sosem a kezelőn belül bevárva, és olvassa ki a választ:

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

## Tulajdonságok

Mindegyik a konstruktoré: `PopupMenu(menu, x, y, *, ...)`.

| Argumentum | Alapérték | Mi ez |
|---|---|---|
| `menu` | egy üres `SubMenu` | A bejegyzések. |
| `x`, `y` | `0`, `0` | A doboz bal felső sarka a képernyőn; visszatolva rá, ha nem férne el. |
| `current` | `-1` | A megnyitáskor kijelölt bejegyzés; -1 az első kijelölhetőhöz. |
| `title`, `footer` | `""` | Feliratok a doboz felső és alsó keretében. |
| `behind` | `None` | A widget, amelynek a szemszögéből eldől, engedélyezett-e egy bejegyzés parancsa. |
| `keys` | `()` | Billentyűk, amelyek a kijelölt bejegyzésen zárják be a dobozt; a `pressed` megmondja, melyik, a `selected`, hogy hol. |
| `buttons` | `("left",)` | Az egérgombok, amelyek választanak; egy helyi menü hozzáadja a `"right"` gombot. |
| `submenu` | `None` | `(index, current)`: az első doboz egy almenüje, amely azonnal megnyílik, és a benne kijelölendő bejegyzés. |
| `hints` | `()` | Amit a billentyűsor mutat, amíg nyitva van, `(label, caption)` párokként. |
| `help_topic` | `""` | Amit az F1 mutat, ha a kijelölt bejegyzés nem nevez meg témát. |

Bezárása után a `selected` a kijelölt bejegyzés indexe, a `pressed` pedig a `keys` közül az a billentyű, amely
bezárta, vagy None. A képernyőnél magasabb doboz arra méretre vágódik, és görget.

## Billentyűk

| Billentyű | Mit csinál |
|---|---|
| Up, Down, Home, End | Mozgás, az elválasztókat átugorva és körbefordulva |
| PgUp, PgDn | Egy dobozmagasságnyi, ha görget |
| Enter, a jelölt betű | Választás; egy almenü a bejegyzése mellett nyílik meg |
| Right, Left | Megnyitja a kijelölt almenüt; bezárja a legfelső dobozt |
| Esc | Bezárja a legfelső dobozt; az utolsó None-nal válaszol |
| F1 | Súgó: a kijelölt bejegyzés `help_topic` témája |

Egy kattintás azt választja, amin felengedik; egy minden dobozon kívüli lenyomás bezárja a felugró menüt.

## Lásd még

- [`PopupMenu` a könyvtári referenciában](../../../reference/navml/widgets/menu/popup_menu/popup_menu.md#popupmenu)
- [MenuBox](menu-box.md), [ContextMenu](context-menu.md), [MenuBar](menu-bar.md)
- [Ablakok és menük](../10-windows-and-menus.md)
