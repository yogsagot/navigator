<!-- source: 2dc25dfcc489 -->
# PopupMenu

Një kuti menyje e hapur më vete, kudo, që përgjigjet me zërin e zgjedhur: `TMenuPopup` i Turbo Vision, ajo që
ekzekutonte DOS Navigator për të ofruar shkronjat e disqeve mbi një panel. Ekzekutohet siç ekzekutohet një kuti
dialogu: `execute()` kthen `MenuItem` e zgjedhur, ose None për Esc.

![Një meny kërcyese me titullin «Go to», me nënmenynë e saj Recent të hapur pranë](../../en/widgets/shots/popup-menu.svg)

Zërat e saj nuk kanë nevojë për komandë: menyja kërcyese përgjigjet me zërin, dhe thirrësi vepron mbi të. Një zë që
emërton një komandë është gri sa kohë që asgjë nuk mund ta ekzekutojë.

## Në shënjim

Zërat janë një `SubMenu`, i deklaruar si çdo meny; menyja kërcyese krijohet dhe ekzekutohet nga Python:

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

## Në Python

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

Ekzekutojeni nga një detyrë që e nis trajtuesi, kurrë duke e pritur (await) brenda trajtuesit, dhe lexoni përgjigjen:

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

## Vetitë

Të gjitha janë të konstruktorit: `PopupMenu(menu, x, y, *, ...)`.

| Argumenti | Parazgjedhja | Çfarë është |
|---|---|---|
| `menu` | një `SubMenu` bosh | Zërat. |
| `x`, `y` | `0`, `0` | Këndi i sipërm i majtë i kutisë në ekran; zhvendoset përsëri brenda tij nëse nuk do të nxinte. |
| `current` | `-1` | Zëri i përzgjedhur kur hapet; -1 për të parin që mund të përzgjidhet. |
| `title`, `footer` | `""` | Titujt në kornizën e sipërme dhe të poshtme të kutisë. |
| `behind` | `None` | Widget-i pikëpamja e të cilit vendos nëse komanda e një zëri është e aktivizuar. |
| `keys` | `()` | Tastet që e mbyllin kutinë mbi zërin e përzgjedhur; `pressed` thotë cili, `selected` ku. |
| `buttons` | `("left",)` | Butonat e miut që zgjedhin; një meny konteksti shton `"right"`. |
| `submenu` | `None` | `(index, current)`: një nënmeny e kutisë së parë që hapet menjëherë, dhe zëri i saj që përzgjidhet. |
| `hints` | `()` | Çfarë thotë shiriti i tasteve sa kohë që ajo është e hapur, si çifte `(label, caption)`. |
| `help_topic` | `""` | Çfarë tregon F1 kur zëri i përzgjedhur nuk emërton asnjë temë. |

Pasi mbyllet, `selected` është indeksi i zërit që ishte i përzgjedhur dhe `pressed` tasti nga `keys` që e mbylli, ose
None. Një kuti më e lartë se ekrani pritet sa ai dhe lëviz.

## Tastet

| Tasti | Çfarë bën |
|---|---|
| Up, Down, Home, End | Lëvizje, duke kapërcyer ndarësit dhe duke u kthyer nga fillimi |
| PgUp, PgDn | Sa lartësia e kutisë, kur ajo lëviz |
| Enter, shkronja e shënuar | Zgjedh; një nënmeny hapet pranë zërit të saj |
| Right, Left | Hap nënmenynë e përzgjedhur; mbyll kutinë e sipërme |
| Esc | Mbyll kutinë e sipërme; e fundit përgjigjet me None |
| F1 | Ndihma: `help_topic` i zërit të përzgjedhur |

Një klikim zgjedh atë mbi të cilin lëshohet butoni; një shtypje jashtë çdo kutie e mbyll menynë kërcyese.

## Shihni edhe

- [`PopupMenu` në referencën e bibliotekës](../../../reference/navml/widgets/menu/popup_menu/popup_menu.md#popupmenu)
- [MenuBox](menu-box.md), [ContextMenu](context-menu.md), [MenuBar](menu-bar.md)
- [Dritaret dhe menytë](../10-windows-and-menus.md)
