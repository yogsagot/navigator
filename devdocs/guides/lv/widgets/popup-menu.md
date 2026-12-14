<!-- source: 2dc25dfcc489 -->
# PopupMenu

Izvēlnes lodziņš, kas atvērts patstāvīgi, jebkur, un atbild ar izvēlēto ierakstu: Turbo Vision `TMenuPopup`, ko DOS
Navigator palaida, lai piedāvātu disku burtus virs paneļa. Tas darbojas kā dialogs: `execute()` atgriež izvēlēto
`MenuItem` vai None, ja nospiests Esc.

![Uznirstošā izvēlne ar virsrakstu "Pāriet", blakus atvērta tās apakšizvēlne Nesenie](../../en/widgets/shots/popup-menu.svg)

Tās ierakstiem komanda nav vajadzīga: uznirstošā izvēlne atbild ar vienumu, un izsaucējs rīkojas pēc tā. Vienums,
kas tomēr nosauc komandu, ir pelēks, kamēr nekas to nevar izpildīt.

## Iezīmēšanā

Ieraksti ir `SubMenu`, deklarēta kā jebkura izvēlne; uznirstošo izvēlni veido un palaiž no Python:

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

Palaidiet to no uzdevuma, ko sāk apstrādātājs, nekad negaidot to apstrādātājā, un nolasiet atbildi:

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

## Īpašības

Visas ir konstruktora: `PopupMenu(menu, x, y, *, ...)`.

| Arguments | Noklusējums | Kas tas ir |
|---|---|---|
| `menu` | tukša `SubMenu` | Ieraksti. |
| `x`, `y` | `0`, `0` | Lodziņa augšējais kreisais stūris ekrānā; tiek pārvietots atpakaļ uz ekrāna, ja tas neietilptu. |
| `current` | `-1` | Ieraksts, kas iezīmēts atverot; -1 nozīmē pirmo, kuru var iezīmēt. |
| `title`, `footer` | `""` | Uzraksti lodziņa augšējā un apakšējā rāmī. |
| `behind` | `None` | Logrīks, no kura skatpunkta tiek lemts, vai ieraksta komanda ir iespējota. |
| `keys` | `()` | Taustiņi, kas aizver lodziņu uz iezīmētā ieraksta; `pressed` saka, kurš, `selected` -- kur. |
| `buttons` | `("left",)` | Peles pogas, kas izvēlas; konteksta izvēlne pievieno `"right"`. |
| `submenu` | `None` | `(index, current)`: pirmā lodziņa apakšizvēlne, ko atvērt uzreiz, un tās iezīmējamais ieraksts. |
| `hints` | `()` | Ko saka taustiņu josla, kamēr tā ir atvērta, kā pāri `(label, caption)`. |
| `help_topic` | `""` | Ko rāda F1, ja iezīmētais ieraksts nenosauc tēmu. |

Pēc aizvēršanas `selected` ir ieraksta indekss, kas bija iezīmēts, un `pressed` -- `keys` taustiņš, kas to aizvēra,
vai None. Lodziņš, kas augstāks par ekrānu, tiek apgriezts līdz tam un ritinās.

## Taustiņi

| Taustiņš | Ko tas dara |
|---|---|
| Up, Down, Home, End | Pārvietojas, izlaižot atdalītājus un no beigām pārejot uz sākumu |
| PgUp, PgDn | Par lodziņa augstumu, ja tas ritinās |
| Enter, atzīmētais burts | Izvēlas; apakšizvēlne atveras blakus savam ierakstam |
| Right, Left | Atver iezīmēto apakšizvēlni; aizver augšējo lodziņu |
| Esc | Aizver augšējo lodziņu; pēdējais atbild ar None |
| F1 | Palīdzība: iezīmētā ieraksta `help_topic` |

Klikšķis izvēlas to, uz kā poga tiek atlaista; nospiešana ārpus visiem lodziņiem aizver uznirstošo izvēlni.

## Skatīt arī

- [`PopupMenu` bibliotēkas rokasgrāmatā](../../../reference/navml/widgets/menu/popup_menu/popup_menu.md#popupmenu)
- [MenuBox](menu-box.md), [ContextMenu](context-menu.md), [MenuBar](menu-bar.md)
- [Logi un izvēlnes](../10-windows-and-menus.md)
