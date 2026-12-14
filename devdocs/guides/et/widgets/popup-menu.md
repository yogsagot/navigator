<!-- source: 2dc25dfcc489 -->
# PopupMenu

Iseseisvalt ükskõik kus avatud menüükast, mis vastab valitud kirjega: Turbo Visioni `TMenuPopup`, see, mille DOS
Navigator käivitas, et pakkuda paneeli kohal kettatähti. See töötab nagu dialoogiaken: `execute()` tagastab valitud
`MenuItem`'i või Esc-i puhul None.

![Hüpikmenüü pealkirjaga „Go to“, mille alammenüü Recent on selle kõrval avatud](../../en/widgets/shots/popup-menu.svg)

Selle kirjed ei vaja käsku: hüpikmenüü vastab menüükäsuga ja kutsuja tegutseb selle järgi. Menüükäsk, mis käsu
nimetab, on hall seni, kuni miski seda käivitada ei saa.

## Märgistuses

Kirjed on `SubMenu`, deklareeritud nagu iga menüü; hüpikmenüü tehakse ja käivitatakse Pythonist:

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

## Pythonis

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

Käivitage see ülesandest, mille käsitleja käivitab, mitte kunagi käsitleja sees oodatuna, ja lugege vastust:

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

## Omadused

Kõik on konstruktori omad: `PopupMenu(menu, x, y, *, ...)`.

| Argument | Vaikimisi | Mis see on |
|---|---|---|
| `menu` | tühi `SubMenu` | Kirjed. |
| `x`, `y` | `0`, `0` | Kasti ülemine vasak nurk ekraanil; nihutatakse ekraanile tagasi, kui see ära ei mahuks. |
| `current` | `-1` | Avanemisel valitud kirje; -1 esimese valitava jaoks. |
| `title`, `footer` | `""` | Pealdised kasti ülemises ja alumises raamis. |
| `behind` | `None` | Vidin, mille vaatepunkt otsustab, kas kirje käsk on lubatud. |
| `keys` | `()` | Klahvid, mis sulgevad kasti valitud kirjel; `pressed` ütleb, milline, `selected` kus. |
| `buttons` | `("left",)` | Hiirenupud, mis valivad; kontekstimenüü lisab `"right"`. |
| `submenu` | `None` | `(index, current)`: esimese kasti alammenüü, mis kohe avada, ja selle valitav kirje. |
| `hints` | `()` | Mida klahviriba ütleb, kuni see on avatud, paaridena `(label, caption)`. |
| `help_topic` | `""` | Mida F1 näitab, kui valitud kirje teemat ei nimeta. |

Pärast sulgumist on `selected` valitud olnud kirje indeks ja `pressed` klahv loendist `keys`, mis selle sulges, või
None. Ekraanist kõrgem kast lõigatakse ekraani järgi ja see kerib.

## Klahvid

| Klahv | Mida see teeb |
|---|---|
| Up, Down, Home, End | Liigub, jättes eraldajad vahele ja jätkates teisest otsast |
| PgUp, PgDn | Kasti kõrguse võrra, kui see kerib |
| Enter, märgitud täht | Valib; alammenüü avaneb oma kirje kõrval |
| Right, Left | Avab valitud alammenüü; sulgeb pealmise kasti |
| Esc | Sulgeb pealmise kasti; viimane vastab None |
| F1 | Abi: valitud kirje `help_topic` |

Klõps valib selle, mille kohal nupp vabastatakse; vajutus väljaspool kõiki kaste sulgeb hüpikmenüü.

## Vaata ka

- [`PopupMenu` teegi teatmikus](../../../reference/navml/widgets/menu/popup_menu/popup_menu.md#popupmenu)
- [MenuBox](menu-box.md), [ContextMenu](context-menu.md), [MenuBar](menu-bar.md)
- [Aknad ja menüüd](../10-windows-and-menus.md)
