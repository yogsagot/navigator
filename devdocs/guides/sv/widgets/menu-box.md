<!-- source: ca7062c22550 -->
# MenuBox

En öppen meny: en inramad kolumn av poster där en är vald, ritad som Turbo Visions `TMenuBox.Draw` ritar den. En
[MenuBar](menu-bar.md) fäller ned en under sin rubrik och en [PopupMenu](popup-menu.md) öppnar en var som helst; en
`MenuBox` är det de ritar, och den tar inga egna tangenter.

![En menyruta med titeln ”Edit”, den andra posten vald och en gråad](../../en/widgets/shots/menu-box.svg)

Ett program skapar sällan en ruta själv: det skriver [SubMenu](menu-bar.md#submenu-menuitem-och-menuline) och låter
en menyrad eller ett popupfönster öppna den. Skapa en direkt för att rita en meny som inte tar tangentbordet, till
exempel en förhandsvisning.

## I märkspråket

Det en ruta visar är en `SubMenu`s poster; själva rutan skapas av den som öppnar den:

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

## I Python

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

`MenuBox.measure(menu)` är det `(width, height)` som en ruta för *menu* tar: den bredaste posten plus sex, dess
tangent och två mellanslag, aldrig under tio; en rad per post och två för ramen. En ruta som öppnas lägre än så
rullar, med `▲` och `▼` på ramen där poster är dolda.

## Egenskaper

| Namn | Standard | Vad det är |
|---|---|---|
| `menu` | `None` | Den `SubMenu` som visas; konstruktorns första argument. |
| `current` | `-1` | Den valda posten, ett index i `entries()`; -1 för ingen. |
| `title` | `""` | En rubrik centrerad i den övre ramen; rutan breddas för att rymma den. |
| `footer` | `""` | En rubrik centrerad i den nedre ramen. |
| `behind` | `None` | Den widget vars synvinkel avgör vilka poster som är aktiverade. |
| `shadow` | `True` | Den kastar Turbo Visions skugga. |

En post är gråad när den är `disabled` eller när ingenting kan köra dess kommando från `behind`; en växlare som är på
har bocken `√`. Dess delar för en formatmall: `MenuBox::item` och `MenuBox::hotkey`, var och en med `:selected` och
`:disabled`.

## Tangenter

Inga: menyraden eller popupfönstret som öppnade den flyttar `current` och väljer. `step(delta)`, `move(delta)` och
`page(delta)` är hur de flyttar den, med avgränsarna överhoppade.

## Se även

- [`MenuBox` i biblioteksreferensen](../../../reference/navml/widgets/menu/menu_box/menu_box.md#menubox)
- [MenuBar](menu-bar.md), [PopupMenu](popup-menu.md), [ContextMenu](context-menu.md)
- [Fönster och menyer](../10-windows-and-menus.md)
