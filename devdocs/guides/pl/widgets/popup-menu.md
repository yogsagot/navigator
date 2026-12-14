<!-- source: 2dc25dfcc489 -->
# PopupMenu

Okienko menu otwierane samodzielnie, w dowolnym miejscu, odpowiadające wybraną pozycją: `TMenuPopup` z Turbo Vision,
którym DOS Navigator oferował litery napędów nad panelem. Działa tak jak okno dialogowe: `execute()` zwraca wybrany
`MenuItem` albo None po Esc.

![Okienko podręczne z tytułem „Go to” i otwartym obok podmenu Recent](../../en/widgets/shots/popup-menu.svg)

Jego pozycje nie potrzebują polecenia: okienko podręczne odpowiada pozycją, a wywołujący działa na jej podstawie.
Pozycja, która wskazuje polecenie, jest wyszarzona, dopóki nic nie potrafi go wykonać.

## W znacznikach

Pozycje to `SubMenu`, deklarowane jak każde menu; okienko podręczne tworzy się i uruchamia z poziomu Pythona:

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

## W Pythonie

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

Należy je uruchomić z zadania, które uruchamia procedura obsługi, nigdy nie czekając na nie wewnątrz procedury
obsługi, i odczytać odpowiedź:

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

## Właściwości

Wszystkie są argumentami konstruktora: `PopupMenu(menu, x, y, *, ...)`.

| Argument | Domyślnie | Co to jest |
|---|---|---|
| `menu` | puste `SubMenu` | Pozycje. |
| `x`, `y` | `0`, `0` | Lewy górny róg okienka na ekranie; przesuwany z powrotem na ekran, jeśli by się nie zmieściło. |
| `current` | `-1` | Pozycja zaznaczona po otwarciu; -1 oznacza pierwszą, która może być zaznaczona. |
| `title`, `footer` | `""` | Podpisy w górnej i dolnej krawędzi ramki okienka. |
| `behind` | `None` | Widżet, z którego punktu widzenia rozstrzyga się, czy polecenie pozycji jest włączone. |
| `keys` | `()` | Klawisze zamykające okienko na zaznaczonej pozycji; `pressed` mówi który, a `selected` gdzie. |
| `buttons` | `("left",)` | Przyciski myszy, które wybierają; menu kontekstowe dodaje `"right"`. |
| `submenu` | `None` | `(index, current)`: podmenu pierwszego okienka do natychmiastowego otwarcia i jego pozycja do zaznaczenia. |
| `hints` | `()` | Co mówi pasek klawiszy, dopóki jest otwarte, jako pary `(label, caption)`. |
| `help_topic` | `""` | Co pokazuje F1, gdy zaznaczona pozycja nie wskazuje tematu. |

Po zamknięciu `selected` to indeks pozycji, która była zaznaczona, a `pressed` to klawisz z `keys`, który je zamknął,
albo None. Okienko wyższe niż ekran jest do niego przycinane i się przewija.

## Klawisze

| Klawisz | Co robi |
|---|---|
| Up, Down, Home, End | Ruch z pomijaniem separatorów i zawijaniem |
| PgUp, PgDn | O wysokość okienka, gdy się przewija |
| Enter, wyróżniona litera | Wybiera; podmenu otwiera się obok swojej pozycji |
| Right, Left | Otwiera zaznaczone podmenu; zamyka okienko na wierzchu |
| Esc | Zamyka okienko na wierzchu; ostatnie odpowiada None |
| F1 | Pomoc: `help_topic` zaznaczonej pozycji |

Kliknięcie wybiera to, nad czym przycisk zostaje zwolniony; naciśnięcie poza wszystkimi okienkami zamyka okienko
podręczne.

## Zobacz też

- [`PopupMenu` w dokumentacji biblioteki](../../../reference/navml/widgets/menu/popup_menu/popup_menu.md#popupmenu)
- [MenuBox](menu-box.md), [ContextMenu](context-menu.md), [MenuBar](menu-bar.md)
- [Okna i menu](../10-windows-and-menus.md)
