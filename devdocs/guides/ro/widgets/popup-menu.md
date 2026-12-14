<!-- source: 2dc25dfcc489 -->
# PopupMenu

O casetă de meniu deschisă de sine stătător, oriunde, care răspunde cu intrarea aleasă: `TMenuPopup` din Turbo Vision,
ceea ce rula DOS Navigator pentru a oferi literele unităților peste un panou. Rulează așa cum rulează o casetă de
dialog: `execute()` întoarce `MenuItem` ales sau None pentru Esc.

![Un meniu pop-up cu titlul „Go to”, cu submeniul său Recent deschis alături](../../en/widgets/shots/popup-menu.svg)

Intrările sale nu au nevoie de comandă: meniul pop-up răspunde cu elementul, iar apelantul acționează în consecință.
Un element care numește totuși o comandă apare gri cât timp nimic nu o poate rula.

## În marcaj

Intrările sunt un `SubMenu`, declarat ca orice meniu; meniul pop-up este creat și rulat din Python:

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

## În Python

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

Rulați-l dintr-un task pe care îl pornește handlerul, niciodată așteptat (await) în interiorul handlerului, și citiți
răspunsul:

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

## Proprietăți

Toate sunt ale constructorului: `PopupMenu(menu, x, y, *, ...)`.

| Argument | Implicit | Ce este |
|---|---|---|
| `menu` | un `SubMenu` gol | Intrările. |
| `x`, `y` | `0`, `0` | Colțul din stânga sus al casetei pe ecran; mutat înapoi pe ecran dacă nu ar încăpea. |
| `current` | `-1` | Intrarea selectată la deschidere; -1 pentru prima care poate fi selectată. |
| `title`, `footer` | `""` | Titluri în cadrul de sus și în cel de jos al casetei. |
| `behind` | `None` | Widgetul din al cărui punct de vedere se decide dacă o comandă a unei intrări este activată. |
| `keys` | `()` | Taste care închid caseta pe intrarea selectată; `pressed` spune care, `selected` unde. |
| `buttons` | `("left",)` | Butoanele mouse-ului care aleg; un meniu contextual adaugă `"right"`. |
| `submenu` | `None` | `(index, current)`: un submeniu al primei casete de deschis imediat și intrarea lui de selectat. |
| `hints` | `()` | Ce spune bara de taste cât timp este deschis, ca perechi `(label, caption)`. |
| `help_topic` | `""` | Ce arată F1 când intrarea selectată nu numește niciun subiect. |

După ce se închide, `selected` este indexul intrării care era selectată, iar `pressed` tasta din `keys` care l-a
închis sau None. O casetă mai înaltă decât ecranul este tăiată la înălțimea lui și se derulează.

## Taste

| Tastă | Ce face |
|---|---|
| Up, Down, Home, End | Mutare, sărind peste separatoare și reluând de la capăt |
| PgUp, PgDn | Înălțimea unei casete, când aceasta se derulează |
| Enter, litera marcată | Alege; un submeniu se deschide lângă intrarea sa |
| Right, Left | Deschide submeniul selectat; închide caseta de deasupra |
| Esc | Închide caseta de deasupra; ultima răspunde None |
| F1 | Ajutor: `help_topic` al intrării selectate |

Un clic alege elementul pe care este eliberat butonul; o apăsare în afara oricărei casete închide meniul pop-up.

## Vedeți și

- [`PopupMenu` în referința bibliotecii](../../../reference/navml/widgets/menu/popup_menu/popup_menu.md#popupmenu)
- [MenuBox](menu-box.md), [ContextMenu](context-menu.md), [MenuBar](menu-bar.md)
- [Ferestre și meniuri](../10-windows-and-menus.md)
