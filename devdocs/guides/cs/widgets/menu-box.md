<!-- source: ca7062c22550 -->
# MenuBox

Jedna otevřená nabídka: orámovaný sloupec položek, z nichž jedna je vybraná, vykreslený tak, jak jej vykresluje
`TMenuBox.Draw` z Turbo Vision. [MenuBar](menu-bar.md) jej rozbalí pod svým popiskem a [PopupMenu](popup-menu.md)
jej otevře kdekoli; `MenuBox` je to, co vykreslují, a sám žádné klávesy nepřijímá.

![Okno nabídky s titulkem „Edit“, druhá položka vybraná a jedna zašedlá](../../en/widgets/shots/menu-box.svg)

Aplikace okno nabídky sama vytváří jen zřídka: zapíše [SubMenu](menu-bar.md#submenu-menuitem-a-menuline) a nechá
je otevřít lištu nebo vyskakovací nabídku. Přímo jej vytvořte k vykreslení nabídky, která nepřebírá klávesnici,
například náhledu.

## Ve značkování

To, co okno nabídky ukazuje, jsou položky `SubMenu`; samotné okno vytváří ten, kdo jej otevírá:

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

## V Pythonu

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

`MenuBox.measure(menu)` je `(width, height)`, které zabere okno pro *menu*: nejširší položka plus šest, její klávesa
a dvě mezery, nikdy méně než deset; jeden řádek na položku a dva pro rámeček. Okno otevřené nižší než to se posouvá,
s `▲` a `▼` na rámečku tam, kde jsou položky skryté.

## Vlastnosti

| Jméno | Výchozí | Co to je |
|---|---|---|
| `menu` | `None` | Zobrazená `SubMenu`; první argument konstruktoru. |
| `current` | `-1` | Vybraná položka, index do `entries()`; -1 pro žádnou. |
| `title` | `""` | Popisek vystředěný v horním rámečku; okno se rozšíří, aby se vešel. |
| `footer` | `""` | Popisek vystředěný v dolním rámečku. |
| `behind` | `None` | Widget, z jehož pohledu se rozhoduje, které položky jsou povolené. |
| `shadow` | `True` | Vrhá stín Turbo Vision. |

Položka je zašedlá, když je `disabled` nebo když z `behind` nic nedokáže spustit její příkaz; zapnutý přepínač je
zaškrtnutý `√`. Jeho části pro šablonu stylů: `MenuBox::item` a `MenuBox::hotkey`, každá s `:selected` a
`:disabled`.

## Klávesy

Žádné: `current` posouvá a volbu provádí lišta nebo vyskakovací nabídka, která jej otevřela. `step(delta)`,
`move(delta)` a `page(delta)` jsou to, čím jej posouvají, s přeskakováním oddělovačů.

## Viz také

- [`MenuBox` v referenční příručce knihovny](../../../reference/navml/widgets/menu/menu_box/menu_box.md#menubox)
- [MenuBar](menu-bar.md), [PopupMenu](popup-menu.md), [ContextMenu](context-menu.md)
- [Okna a nabídky](../10-windows-and-menus.md)
