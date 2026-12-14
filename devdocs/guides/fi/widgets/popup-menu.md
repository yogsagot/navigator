<!-- source: 2dc25dfcc489 -->
# PopupMenu

Valikkoruutu, joka avataan omana itsenään mihin tahansa ja joka vastaa valitulla kohdalla: Turbo Visionin
`TMenuPopup`, jolla DOS Navigator tarjosi asemakirjaimet paneelin päällä. Se suoritetaan kuten valintaikkuna:
`execute()` palauttaa valitun `MenuItem`-kohdan, tai None, kun painetaan Esc.

![Ponnahdusvalikko otsikolla "Go to", sen Recent-alivalikko avattuna vieressä](../../en/widgets/shots/popup-menu.svg)

Sen kohdat eivät tarvitse komentoa: ponnahdusvalikko vastaa kohdalla, ja kutsuja toimii sen mukaan. Komennon nimeävä
kohta on harmaa niin kauan kuin mikään ei voi suorittaa sitä.

## Merkintäkielellä

Kohdat ovat `SubMenu`, joka esitellään kuten mikä tahansa valikko; ponnahdusvalikko tehdään ja suoritetaan
Pythonista:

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

## Pythonilla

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

Suorita se tehtävästä, jonka käsittelijä käynnistää, ei koskaan odotettuna käsittelijän sisällä, ja lue vastaus:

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

## Ominaisuudet

Kaikki ovat konstruktorin: `PopupMenu(menu, x, y, *, ...)`.

| Argumentti | Oletus | Mikä se on |
|---|---|---|
| `menu` | tyhjä `SubMenu` | Kohdat. |
| `x`, `y` | `0`, `0` | Ruudun vasen yläkulma näytöllä; siirretään takaisin näytölle, jos se ei mahtuisi. |
| `current` | `-1` | Avattaessa valittu kohta; -1 ensimmäiselle, joka voi olla valittuna. |
| `title`, `footer` | `""` | Tekstit ruudun ylä- ja alakehyksessä. |
| `behind` | `None` | Widget, jonka näkökulmasta ratkaistaan, onko kohdan komento käytössä. |
| `keys` | `()` | Näppäimet, jotka sulkevat ruudun valitun kohdan kohdalla; `pressed` kertoo mikä, `selected` missä. |
| `buttons` | `("left",)` | Hiiren painikkeet, jotka valitsevat; pikavalikko lisää `"right"`. |
| `submenu` | `None` | `(index, current)`: ensimmäisen ruudun alivalikko, joka avataan heti, ja sen valittava kohta. |
| `hints` | `()` | Mitä näppäinrivillä lukee, kun se on auki, `(label, caption)`-pareina. |
| `help_topic` | `""` | Mitä F1 näyttää, kun valittu kohta ei nimeä aihetta. |

Sulkeutumisen jälkeen `selected` on valittuna olleen kohdan indeksi ja `pressed` se `keys`-näppäin, joka sulki sen,
tai None. Näyttöä korkeampi ruutu lyhennetään näytön kokoiseksi ja vierittyy.

## Näppäimet

| Näppäin | Mitä se tekee |
|---|---|
| Up, Down, Home, End | Liikkuu erottimet ohittaen ja reunalta ympäri kiertäen |
| PgUp, PgDn | Ruudun korkeuden verran, kun se vierittyy |
| Enter, merkitty kirjain | Valitsee; alivalikko avautuu kohtansa viereen |
| Right, Left | Avaa valitun alivalikon; sulkee ylimmän ruudun |
| Esc | Sulkee ylimmän ruudun; viimeinen vastaa None |
| F1 | Ohje: valitun kohdan `help_topic` |

Napsautus valitsee sen, minkä päällä painike vapautetaan; painallus kaikkien ruutujen ulkopuolella sulkee
ponnahdusvalikon.

## Katso myös

- [`PopupMenu` kirjastoviitteessä](../../../reference/navml/widgets/menu/popup_menu/popup_menu.md#popupmenu)
- [MenuBox](menu-box.md), [ContextMenu](context-menu.md), [MenuBar](menu-bar.md)
- [Ikkunat ja valikot](../10-windows-and-menus.md)
