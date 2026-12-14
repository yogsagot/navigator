<!-- source: ca7062c22550 -->
# MenuBox

Jedna otvorená ponuka: orámovaný stĺpec položiek, z ktorých je jedna vybraná, vykreslený tak, ako ho vykresľuje
`TMenuBox.Draw` z Turbo Vision. [MenuBar](menu-bar.md) ho rozbalí pod svojím popisom a [PopupMenu](popup-menu.md)
ho otvorí kdekoľvek; `MenuBox` je to, čo vykresľujú, a sám nemá žiadne klávesy.

![Rámček ponuky s titulkom „Edit“, druhá položka vybraná a jedna zošedená](../../en/widgets/shots/menu-box.svg)

Aplikácia rámček sama vytvára len zriedka: napíše [SubMenu](menu-bar.md#submenu-menuitem-a-menuline) a nechá ho
otvoriť lištou alebo vyskakovacou ponukou. Priamo ho vytvorte, ak chcete vykresliť ponuku, ktorá neprijíma
klávesnicu, napríklad náhľad.

## V značkovaní

To, čo rámček ukazuje, sú položky `SubMenu`; samotný rámček vytvára ten, kto ho otvára:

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

## V Pythone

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

`MenuBox.measure(menu)` je `(width, height)`, ktoré zaberie rámček pre *menu*: najširšia položka plus šesť, jej
kláves a dve medzery, nikdy menej ako desať; riadok na položku a dva pre rámček. Rámček otvorený nižší, než je toto,
roluje, so znakmi `▲` a `▼` na okraji tam, kde sú položky skryté.

## Vlastnosti

| Názov | Predvolená hodnota | Čo to je |
|---|---|---|
| `menu` | `None` | Zobrazené `SubMenu`; prvý argument konštruktora. |
| `current` | `-1` | Vybraná položka, index do `entries()`; -1 pre žiadnu. |
| `title` | `""` | Popis vycentrovaný v hornom okraji rámčeka; rámček sa rozšíri, aby sa doň zmestil. |
| `footer` | `""` | Popis vycentrovaný v dolnom okraji rámčeka. |
| `behind` | `None` | Widget, z ktorého pohľadu sa rozhoduje, ktoré položky sú povolené. |
| `shadow` | `True` | Vrhá tieň ako v Turbo Vision. |

Položka je zošedená, keď je `disabled` alebo keď jej príkaz z `behind` nič nedokáže spustiť; zapnutý prepínač je
zaškrtnutý `√`. Jeho časti pre šablónu štýlov: `MenuBox::item` a `MenuBox::hotkey`, každá s `:selected` a
`:disabled`.

## Klávesy

Žiadne: lišta alebo vyskakovacia ponuka, ktorá ho otvorila, posúva `current` a vyberá. `step(delta)`, `move(delta)`
a `page(delta)` sú spôsoby, ako ho posúvajú, pričom preskakujú oddeľovače.

## Pozri tiež

- [`MenuBox` v referenčnej príručke knižnice](../../../reference/navml/widgets/menu/menu_box/menu_box.md#menubox)
- [MenuBar](menu-bar.md), [PopupMenu](popup-menu.md), [ContextMenu](context-menu.md)
- [Okná a ponuky](../10-windows-and-menus.md)
