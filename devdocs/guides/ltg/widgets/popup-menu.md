<!-- source: 2dc25dfcc489 -->
# PopupMenu

Izvieļnis lūdzeņš, attaiseits pats par sevi, kur nabejs, kas atbiļd ar izavielātū īrokstu: Turbo Vision `TMenuPopup`, tys, kū DOS Navigator paleide, kab pīduovuotu disku burtus viersā panelim. Jis dorbojās kai dialogs: `execute()` atgrīž izavielātū `MenuItem` voi None, ka nūspīsts Esc.

![Izlecūšuo izvieļne ar viersrokstu „Go to”, blokus attaiseita juos apakšizvieļne Recent](../../en/widgets/shots/popup-menu.svg)

Juos īrokstim komandys navajag: izlecūšuo izvieļne atbiļd ar īrokstu, i izsaucējs ar jū dora, kū vajag. Īroksts, kas tūmār nūsauc komandu, ir palāks, cikom nikas tuos navar izpyldeit.

## Īzeimēšonā

Īraksti ir `SubMenu`, deklarāta kai kura nabejs izvieļne; izlecūšū izvieļni taisa i paleid nu Python:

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

## Python kodā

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

Paleidit jū nu uzdavuma, kū paleid apstruoduotuojs, nikod nagaidit apstruoduotuojā ar `await`, i nūlasit atbiļdi:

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

## Eipašeibys

Vysys ir konstruktora: `PopupMenu(menu, x, y, *, ...)`.

| Arguments | Nūklusiejums | Kas tys ir |
|---|---|---|
| `menu` | tukša `SubMenu` | Īraksti. |
| `x`, `y` | `0`, `0` | Lūdzeņa kreisais viersejais styurs ekranā; puorvītuots atpakaļ iz ekrana, ka naīteiptu. |
| `current` | `-1` | Īroksts, kas izavielāts, kod jis attaisuos; -1 nūzeimoj pyrmū, kuru var izvielētīs. |
| `title`, `footer` | `""` | Paraksti lūdzeņa viersejā i apakšejā rūmeitī. |
| `behind` | `None` | Lūgreiks, kura skotupunkts izškir, voi īraksta komanda ir pīejama. |
| `keys` | `()` | Tausteni, kas aiztaisa lūdzeni iz izavielātuo īraksta; `pressed` soka, kurs, `selected` — kur. |
| `buttons` | `("left",)` | Pelis pogys, kas izavieļ; konteksta izvieļne pīlik `"right"`. |
| `submenu` | `None` | `(index, current)`: pyrmuo lūdzeņa apakšizvieļne, kū attaiseit tyuleņ, i juos īroksts, kū izvielētīs. |
| `hints` | `()` | Kū taustenu josla soka, cikom jei ir atvārta, kai puori `(label, caption)`. |
| `help_topic` | `""` | Kū F1 ruoda, kod izavielātais īroksts nanūsauc nivīnys temys. |

Piec aiztaiseišonys `selected` ir īraksta, kas beja izavielāts, indekss, i `pressed` ir tausteņs nu `keys`, kas jū aiztaiseja, voi None. Lūdzeņš, kas augstuoks par ekranu, teik apgrīzts leidz ekrana augstumam i ritynojās.

## Tausteni

| Tausteņs | Kū dora |
|---|---|
| Up, Down, Home, End | Puorsavītuot, izlaižūt atdaleituojus i puorejūt nu gola iz suoku |
| PgUp, PgDn | Lūdzeņa augstums, kod jis ritynojās |
| Enter, atzeimātais burts | Izavielēt; apakšizvieļne attaisuos blokus sovam īrokstam |
| Right, Left | Attaiseit izavielātū apakšizvieļni; aiztaiseit viersejū lūdzeni |
| Esc | Aiztaiseit viersejū lūdzeni; pādejais atbiļd None |
| F1 | Paleigs: izavielātuo īraksta `help_topic` |

Klikšķs izavieļ tū, iz kuo poga teik atlaista; nūspīsšona uorpus vysim lūdzenim aiztaisa izlecūšū izvieļni.

## Verīs ari

- [`PopupMenu` bibliotekys rūkysgruomotā](../../../reference/navml/widgets/menu/popup_menu/popup_menu.md#popupmenu)
- [MenuBox](menu-box.md), [ContextMenu](context-menu.md), [MenuBar](menu-bar.md)
- [Lūgi i izvieļnis](../10-windows-and-menus.md)
