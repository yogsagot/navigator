<!-- source: ca7062c22550 -->
# MenuBox

Un menu aperto: una colonna di voci con cornice, una delle quali selezionata, disegnata come la disegna
`TMenuBox.Draw` di Turbo Vision. Un [MenuBar](menu-bar.md) ne fa scendere uno sotto la sua didascalia e un
[PopupMenu](popup-menu.md) ne apre uno in qualsiasi punto; un `MenuBox` è ciò che disegnano, e non riceve tasti
propri.

![Un riquadro di menu intitolato "Edit", con la seconda voce selezionata e una in grigio](../../en/widgets/shots/menu-box.svg)

Un'applicazione raramente crea da sé un riquadro: scrive il [SubMenu](menu-bar.md#submenu-menuitem-e-menuline) e
lascia che una barra o un popup lo apra. Creane uno direttamente per disegnare un menu che non prende la tastiera,
come un'anteprima.

## Nel markup

Ciò che un riquadro mostra sono le voci di un `SubMenu`; il riquadro stesso lo crea chi lo apre:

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

## In Python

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

`MenuBox.measure(menu)` è la `(width, height)` che occupa un riquadro per *menu*: la voce più larga più sei, il suo
tasto e due spazi, mai meno di dieci; una riga per voce e due per la cornice. Un riquadro aperto più basso di così
scorre, con `▲` e `▼` sulla cornice dove ci sono voci nascoste.

## Proprietà

| Nome | Predefinito | Che cos'è |
|---|---|---|
| `menu` | `None` | Il `SubMenu` mostrato; il primo argomento del costruttore. |
| `current` | `-1` | La voce selezionata, un indice in `entries()`; -1 per nessuna. |
| `title` | `""` | Una didascalia centrata nella cornice superiore; il riquadro si allarga per contenerla. |
| `footer` | `""` | Una didascalia centrata nella cornice inferiore. |
| `behind` | `None` | Il widget dal cui punto di vista si decide quali voci sono abilitate. |
| `shadow` | `True` | Proietta l'ombra di Turbo Vision. |

Una voce è in grigio quando è `disabled` o quando nulla può eseguirne il comando da `behind`; un interruttore attivo è
spuntato con `√`. Le sue parti per un foglio di stile: `MenuBox::item` e `MenuBox::hotkey`, ciascuna con `:selected`
e `:disabled`.

## Tasti

Nessuno: è la barra o il popup che l'ha aperto a spostare `current` e a scegliere. `step(delta)`, `move(delta)` e
`page(delta)` sono i modi in cui lo spostano, saltando i separatori.

## Vedi anche

- [`MenuBox` nel riferimento della libreria](../../../reference/navml/widgets/menu/menu_box/menu_box.md#menubox)
- [MenuBar](menu-bar.md), [PopupMenu](popup-menu.md), [ContextMenu](context-menu.md)
- [Finestre e menu](../10-windows-and-menus.md)
