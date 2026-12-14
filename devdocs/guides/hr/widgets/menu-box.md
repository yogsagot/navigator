<!-- source: ca7062c22550 -->
# MenuBox

Jedan otvoreni izbornik: uokviren stupac stavki od kojih je jedna odabrana, iscrtan onako kako ga iscrtava
`TMenuBox.Draw` iz Turbo Visiona. [MenuBar](menu-bar.md) ga spušta ispod svojeg natpisa, a [PopupMenu](popup-menu.md)
ga otvara bilo gdje; `MenuBox` je ono što oni iscrtavaju i nema vlastitih tipki.

![Okvir izbornika s naslovom „Edit“, s odabranom drugom stavkom i jednom zasivljenom](../../en/widgets/shots/menu-box.svg)

Aplikacija rijetko sama stvara okvir: piše [SubMenu](menu-bar.md#submenu-menuitem-i-menuline) i pušta da ga otvori
traka ili skočni izbornik. Stvorite ga izravno da biste iscrtali izbornik koji ne prima tipkovnicu, primjerice
pretpregled.

## U označavanju

Ono što okvir prikazuje su stavke izbornika `SubMenu`; sam okvir stvara onaj tko ga otvara:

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

## U Pythonu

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

`MenuBox.measure(menu)` je `(width, height)` koji zauzima okvir za *menu*: najšira stavka plus šest, njezina tipka i
dva razmaka, nikad manje od deset; jedan redak po stavci i dva za okvir. Okvir otvoren niži od toga pomiče se, sa `▲`
i `▼` na okviru ondje gdje su stavke skrivene.

## Svojstva

| Naziv | Zadano | Što je |
|---|---|---|
| `menu` | `None` | Prikazani `SubMenu`; prvi argument konstruktora. |
| `current` | `-1` | Odabrana stavka, indeks u `entries()`; -1 kad nijedna. |
| `title` | `""` | Natpis centriran u gornjem rubu okvira; okvir se proširuje da ga primi. |
| `footer` | `""` | Natpis centriran u donjem rubu okvira. |
| `behind` | `None` | Widget čije gledište odlučuje koje su stavke omogućene. |
| `shadow` | `True` | Baca sjenu iz Turbo Visiona. |

Stavka je zasivljena kad je `disabled` ili kad ništa ne može izvršiti njezinu naredbu iz `behind`; uključeni
preklopnik označen je kvačicom `√`. Njezini dijelovi za stilsku tablicu: `MenuBox::item` i `MenuBox::hotkey`, svaki
sa `:selected` i `:disabled`.

## Tipke

Nema ih: traka ili skočni izbornik koji ga je otvorio pomiče `current` i bira. `step(delta)`, `move(delta)` i
`page(delta)` način su na koji ga pomiču, preskačući razdjelnike.

## Vidi također

- [`MenuBox` u referentnom priručniku knjižnice](../../../reference/navml/widgets/menu/menu_box/menu_box.md#menubox)
- [MenuBar](menu-bar.md), [PopupMenu](popup-menu.md), [ContextMenu](context-menu.md)
- [Prozori i izbornici](../10-windows-and-menus.md)
