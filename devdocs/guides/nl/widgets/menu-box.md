<!-- source: ca7062c22550 -->
# MenuBox

Eén geopend menu: een omkaderde kolom items waarvan er één geselecteerd is, getekend zoals `TMenuBox.Draw` van Turbo
Vision het tekent. Een [MenuBar](menu-bar.md) klapt er een open onder zijn opschrift en een [PopupMenu](popup-menu.md)
opent er een op een willekeurige plek; een `MenuBox` is wat zij tekenen, en het neemt zelf geen toetsen.

![Een menuvak met de titel "Edit", het tweede item geselecteerd en één grijs](../../en/widgets/shots/menu-box.svg)

Een applicatie maakt zelden zelf een vak: ze schrijft het [SubMenu](menu-bar.md#submenu-menuitem-en-menuline) en laat
een balk of een popup het openen. Maak er direct een om een menu te tekenen dat het toetsenbord niet neemt, zoals een
voorbeeldweergave.

## In opmaak

Wat een vak toont zijn de items van een `SubMenu`; het vak zelf wordt gemaakt door wie het opent:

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

`MenuBox.measure(menu)` is de `(width, height)` die een vak voor *menu* inneemt: het breedste item plus zes, zijn
toets en twee spaties, nooit minder dan tien; een rij per item en twee voor het kader. Een vak dat korter wordt
geopend scrolt, met `▲` en `▼` op zijn kader waar items verborgen zijn.

## Eigenschappen

| Naam | Standaard | Wat het is |
|---|---|---|
| `menu` | `None` | Het getoonde `SubMenu`; het eerste argument van de constructor. |
| `current` | `-1` | Het geselecteerde item, een index in `entries()`; -1 voor geen. |
| `title` | `""` | Een opschrift gecentreerd in het bovenste kader; het vak wordt breder om het te bevatten. |
| `footer` | `""` | Een opschrift gecentreerd in het onderste kader. |
| `behind` | `None` | De widget vanuit wiens standpunt wordt bepaald welke items ingeschakeld zijn. |
| `shadow` | `True` | Het werpt de schaduw van Turbo Vision. |

Een item is grijs wanneer het `disabled` is of niets zijn opdracht vanuit `behind` kan uitvoeren; een schakelaar die
aan staat krijgt een vinkje `√`. Zijn delen voor een stylesheet: `MenuBox::item` en `MenuBox::hotkey`, elk met
`:selected` en `:disabled`.

## Toetsen

Geen: de balk of popup die het opende verplaatst `current` en kiest. Met `step(delta)`, `move(delta)` en
`page(delta)` verplaatsen ze het, scheidingslijnen overslaand.

## Zie ook

- [`MenuBox` in de bibliotheekreferentie](../../../reference/navml/widgets/menu/menu_box/menu_box.md#menubox)
- [MenuBar](menu-bar.md), [PopupMenu](popup-menu.md), [ContextMenu](context-menu.md)
- [Vensters en menu's](../10-windows-and-menus.md)
