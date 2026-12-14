<!-- source: 2dc25dfcc489 -->
# PopupMenu

Okvir izbornika otvoren samostalno, bilo gdje, koji odgovara odabranom stavkom: `TMenuPopup` iz Turbo Visiona, ono što
je DOS Navigator pokretao da ponudi slova pogona preko ploče. Radi kao dijaloški okvir: `execute()` vraća odabrani
`MenuItem` ili None za Esc.

![Skočni izbornik s naslovom „Go to“ i otvorenim podizbornikom Recent pokraj njega](../../en/widgets/shots/popup-menu.svg)

Njegovim stavkama nije potrebna naredba: skočni izbornik odgovara stavkom, a pozivatelj postupa prema njoj. Stavka
koja ipak navodi naredbu zasivljena je dok je ništa ne može izvršiti.

## U označavanju

Stavke su `SubMenu`, deklariran kao svaki izbornik; skočni izbornik stvara se i pokreće iz Pythona:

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

## U Pythonu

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

Pokrenite ga iz zadatka koji rukovatelj pokreće, nikad ga ne čekajući (await) unutar rukovatelja, i pročitajte
odgovor:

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

## Svojstva

Sva su argumenti konstruktora: `PopupMenu(menu, x, y, *, ...)`.

| Argument | Zadano | Što je |
|---|---|---|
| `menu` | prazan `SubMenu` | Stavke. |
| `x`, `y` | `0`, `0` | Gornji lijevi kut okvira na zaslonu; vraća se na zaslon ako ne bi stao. |
| `current` | `-1` | Stavka odabrana pri otvaranju; -1 za prvu koja to može biti. |
| `title`, `footer` | `""` | Natpisi u gornjem i donjem rubu okvira. |
| `behind` | `None` | Widget čije gledište odlučuje je li naredba stavke omogućena. |
| `keys` | `()` | Tipke koje zatvaraju okvir na odabranoj stavci; `pressed` kaže koja, `selected` gdje. |
| `buttons` | `("left",)` | Tipke miša koje biraju; kontekstni izbornik dodaje `"right"`. |
| `submenu` | `None` | `(index, current)`: podizbornik prvog okvira koji se odmah otvara i njegova stavka koja se odabire. |
| `hints` | `()` | Što traka tipki prikazuje dok je otvoren, kao parovi `(label, caption)`. |
| `help_topic` | `""` | Što F1 prikazuje kad odabrana stavka ne navodi temu. |

Nakon zatvaranja, `selected` je indeks stavke koja je bila odabrana, a `pressed` tipka iz `keys` koja ga je zatvorila,
ili None. Okvir viši od zaslona skraćuje se na zaslon i pomiče.

## Tipke

| Tipka | Što radi |
|---|---|
| Up, Down, Home, End | Pomicanje, preskačući razdjelnike i kružno |
| PgUp, PgDn | Za visinu okvira, kad se pomiče |
| Enter, označeno slovo | Bira; podizbornik se otvara pokraj svoje stavke |
| Right, Left | Otvara odabrani podizbornik; zatvara gornji okvir |
| Esc | Zatvara gornji okvir; posljednji odgovara s None |
| F1 | Pomoć: `help_topic` odabrane stavke |

Klik bira ono iznad čega se tipka miša otpusti; pritisak izvan svih okvira zatvara skočni izbornik.

## Vidi također

- [`PopupMenu` u referentnom priručniku knjižnice](../../../reference/navml/widgets/menu/popup_menu/popup_menu.md#popupmenu)
- [MenuBox](menu-box.md), [ContextMenu](context-menu.md), [MenuBar](menu-bar.md)
- [Prozori i izbornici](../10-windows-and-menus.md)
