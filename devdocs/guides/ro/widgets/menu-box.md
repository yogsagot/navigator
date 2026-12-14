<!-- source: ca7062c22550 -->
# MenuBox

Un meniu deschis: o coloană încadrată de intrări, dintre care una este selectată, desenată așa cum o desenează
`TMenuBox.Draw` din Turbo Vision. Un [MenuBar](menu-bar.md) desfășoară una sub titlul său, iar un
[PopupMenu](popup-menu.md) deschide una oriunde; un `MenuBox` este ceea ce desenează ele și nu primește taste proprii.

![O casetă de meniu cu titlul „Edit”, cu a doua intrare selectată și una gri](../../en/widgets/shots/menu-box.svg)

O aplicație creează rareori ea însăși o casetă: scrie [SubMenu](menu-bar.md#submenu-menuitem-și-menuline) și lasă o
bară sau un meniu pop-up să îl deschidă. Creați una direct pentru a desena un meniu care nu primește tastatura, de
exemplu o previzualizare.

## În marcaj

Ce arată o casetă sunt intrările unui `SubMenu`; caseta însăși este creată de cel care o deschide:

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

## În Python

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

`MenuBox.measure(menu)` este perechea `(width, height)` pe care o ocupă o casetă pentru *menu*: cea mai lată intrare
plus șase, tasta ei și două spații, niciodată sub zece; câte un rând pentru fiecare intrare și două pentru cadru. O
casetă deschisă mai scundă decât atât se derulează, cu `▲` și `▼` pe cadru acolo unde sunt intrări ascunse.

## Proprietăți

| Nume | Implicit | Ce este |
|---|---|---|
| `menu` | `None` | `SubMenu` afișat; primul argument al constructorului. |
| `current` | `-1` | Intrarea selectată, un index în `entries()`; -1 pentru niciuna. |
| `title` | `""` | Un titlu centrat în cadrul de sus; caseta se lărgește pentru a-l cuprinde. |
| `footer` | `""` | Un titlu centrat în cadrul de jos. |
| `behind` | `None` | Widgetul din al cărui punct de vedere se decide ce intrări sunt activate. |
| `shadow` | `True` | Aruncă umbra din Turbo Vision. |

O intrare apare gri când este `disabled` sau când nimic nu îi poate rula comanda din `behind`; o comutare activă este
bifată cu `√`. Părțile sale pentru o foaie de stil: `MenuBox::item` și `MenuBox::hotkey`, fiecare cu `:selected` și
`:disabled`.

## Taste

Niciuna: bara sau meniul pop-up care a deschis-o mută `current` și alege. `step(delta)`, `move(delta)` și
`page(delta)` sunt metodele prin care o mută, sărind peste separatoare.

## Vedeți și

- [`MenuBox` în referința bibliotecii](../../../reference/navml/widgets/menu/menu_box/menu_box.md#menubox)
- [MenuBar](menu-bar.md), [PopupMenu](popup-menu.md), [ContextMenu](context-menu.md)
- [Ferestre și meniuri](../10-windows-and-menus.md)
