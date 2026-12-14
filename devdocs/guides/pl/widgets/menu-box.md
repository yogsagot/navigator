<!-- source: ca7062c22550 -->
# MenuBox

Jedno otwarte menu: kolumna pozycji w ramce, z jedną z nich zaznaczoną, rysowana tak, jak rysuje ją
`TMenuBox.Draw` z Turbo Vision. [MenuBar](menu-bar.md) rozwija je pod swoim podpisem, a [PopupMenu](popup-menu.md)
otwiera je w dowolnym miejscu; `MenuBox` jest tym, co one rysują, i nie obsługuje żadnych własnych klawiszy.

![Okienko menu z tytułem „Edit”, druga pozycja zaznaczona, jedna wyszarzona](../../en/widgets/shots/menu-box.svg)

Aplikacja rzadko sama tworzy okienko menu: pisze [SubMenu](menu-bar.md#submenu-menuitem-i-menuline) i pozwala
otworzyć je paskowi albo okienku podręcznemu. Bezpośrednio tworzy się je, żeby narysować menu, które nie przejmuje
klawiatury, na przykład podgląd.

## W znacznikach

Okienko pokazuje pozycje `SubMenu`; samo okienko tworzy ten, kto je otwiera:

```nml
from navml.widgets.dialog.commands import ClipboardCopy, ClipboardCut, ClipboardPaste
from navml.widgets.menu.menu_item import MenuItem
from navml.widgets.menu.menu_line import MenuLine
from navml.widgets.menu.sub_menu import SubMenu

#: The entries an Edit box shows.
EditMenu(SubMenu):
    text: "~E~dit"
    MenuItem: text='Cu~t~', command=ClipboardCut
    MenuItem: text='~C~opy', command=ClipboardCopy
    MenuItem: text='~P~aste', command=ClipboardPaste
```

## W Pythonie

<!-- shot: 32x10 -->
```python
from navml.widgets.dialog.commands import ClipboardCopy, ClipboardCut, ClipboardPaste, SelectAll
from navml.widgets.menu.menu_box import MenuBox
from navml.widgets.menu.sub_menu import SubMenu


def example() -> MenuBox:
    menu = SubMenu(text="~E~dit")
    menu.add_item("Cu~t~", ClipboardCut, key="Shift-Del")
    menu.add_item("~C~opy", ClipboardCopy, key="Ctrl-Ins")
    menu.add_item("~P~aste", ClipboardPaste, key="Shift-Ins").disabled = True
    menu.add_line()
    menu.add_item("Select ~a~ll", SelectAll)
    box = MenuBox(menu, title="Edit")
    width, height = MenuBox.measure(menu, title="Edit")
    box.pin_rect(2, 1, width, height)    # a box keeps the size it is opened with
    box.current = 1
    return box
```

`MenuBox.measure(menu)` to `(width, height)`, jakie zajmuje okienko dla *menu*: najszersza pozycja plus sześć, jej
klawisz i dwie spacje, nigdy mniej niż dziesięć; wiersz na każdą pozycję i dwa na ramkę. Okienko otwarte jako niższe
przewija się, z `▲` i `▼` na ramce tam, gdzie pozycje są ukryte.

## Właściwości

| Nazwa | Domyślnie | Co to jest |
|---|---|---|
| `menu` | `None` | Pokazywane `SubMenu`; pierwszy argument konstruktora. |
| `current` | `-1` | Zaznaczona pozycja, indeks w `entries()`; -1, gdy żadna. |
| `title` | `""` | Podpis wyśrodkowany w górnej krawędzi ramki; okienko poszerza się, żeby go zmieścić. |
| `footer` | `""` | Podpis wyśrodkowany w dolnej krawędzi ramki. |
| `behind` | `None` | Widżet, z którego punktu widzenia rozstrzyga się, które pozycje są włączone. |
| `shadow` | `True` | Rzuca cień Turbo Vision. |

Pozycja jest wyszarzona, gdy jest `disabled` albo gdy nic nie potrafi wykonać jej polecenia z perspektywy `behind`;
włączony przełącznik jest zaznaczony `√`. Jego części dla arkusza stylów: `MenuBox::item` i `MenuBox::hotkey`, każda
z `:selected` i `:disabled`.

## Klawisze

Brak: to pasek albo okienko podręczne, które je otworzyło, przesuwa `current` i wybiera. `step(delta)`,
`move(delta)` i `page(delta)` służą im do przesuwania, z pomijaniem separatorów.

## Zobacz też

- [`MenuBox` w dokumentacji biblioteki](../../../reference/navml/widgets/menu/menu_box/menu_box.md#menubox)
- [MenuBar](menu-bar.md), [PopupMenu](popup-menu.md), [ContextMenu](context-menu.md)
- [Okna i menu](../10-windows-and-menus.md)
