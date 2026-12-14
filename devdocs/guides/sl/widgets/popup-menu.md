<!-- source: 2dc25dfcc489 -->
# PopupMenu

Okvir menija, odprt sam zase kjer koli, ki odgovori z izbranim vnosom: `TMenuPopup` iz Turbo Visiona, s katerim je
DOS Navigator nad ploščo ponudil črke pogonov. Teče tako kot pogovorno okno: `execute()` vrne izbrani `MenuItem` ali
None ob tipki Esc.

![Pojavni meni z naslovom „Go to“ in ob njem odprtim podmenijem Recent](../../en/widgets/shots/popup-menu.svg)

Njegovi vnosi ne potrebujejo ukaza: pojavni meni odgovori z elementom in klicatelj ukrepa po njem. Element, ki ukaz
navaja, je siv, dokler ga nič ne more izvesti.

## V oznakah

Vnosi so `SubMenu`, deklariran kot vsak meni; pojavni meni se naredi in zažene iz Pythona:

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

Zaženite ga iz opravila, ki ga zažene obravnavalnik, nikoli ga ne čakajte (await) znotraj obravnavalnika, in preberite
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

## Lastnosti

Vse so argumenti konstruktorja: `PopupMenu(menu, x, y, *, ...)`.

| Argument | Privzeto | Kaj je |
|---|---|---|
| `menu` | prazen `SubMenu` | Vnosi. |
| `x`, `y` | `0`, `0` | Zgornji levi kot okvirja na zaslonu; premakne se nazaj nanj, če ne bi šel nanj. |
| `current` | `-1` | Vnos, izbran ob odprtju; -1 za prvega, ki je lahko izbran. |
| `title`, `footer` | `""` | Napisa na zgornjem in spodnjem robu okvirja. |
| `behind` | `None` | Gradnik, z vidika katerega se odloča, ali je ukaz vnosa omogočen. |
| `keys` | `()` | Tipke, ki zaprejo okvir na izbranem vnosu; `pressed` pove katera, `selected` kje. |
| `buttons` | `("left",)` | Gumbi miške, ki izbirajo; kontekstni meni doda `"right"`. |
| `submenu` | `None` | `(index, current)`: podmeni prvega okvirja, ki se odpre takoj, in njegov vnos, ki naj bo izbran. |
| `hints` | `()` | Kaj kaže vrstica tipk, dokler je odprt, kot pari `(label, caption)`. |
| `help_topic` | `""` | Kaj pokaže F1, ko izbrani vnos ne navaja nobene teme. |

Ko se zapre, je `selected` indeks vnosa, ki je bil izbran, `pressed` pa tipka iz `keys`, ki ga je zaprla, ali None.
Okvir, višji od zaslona, se prireže nanj in se drsi.

## Tipke

| Tipka | Kaj naredi |
|---|---|
| Up, Down, Home, End | Premikanje, s preskakovanjem ločilnih črt in s skokom z enega konca na drugega |
| PgUp, PgDn | Za višino okvirja, kadar se drsi |
| Enter, označena črka | Izbira; podmeni se odpre ob svojem vnosu |
| Right, Left | Odpre izbrani podmeni; zapre zgornji okvir |
| Esc | Zapre zgornji okvir; zadnji odgovori z None |
| F1 | Pomoč: `help_topic` izbranega vnosa |

Klik izbere tisto, nad čimer se gumb spusti; pritisk zunaj vseh okvirjev zapre pojavni meni.

## Glejte tudi

- [`PopupMenu` v referenčnem priročniku knjižnice](../../../reference/navml/widgets/menu/popup_menu/popup_menu.md#popupmenu)
- [MenuBox](menu-box.md), [ContextMenu](context-menu.md), [MenuBar](menu-bar.md)
- [Okna in meniji](../10-windows-and-menus.md)
