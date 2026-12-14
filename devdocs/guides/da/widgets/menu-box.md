<!-- source: ca7062c22550 -->
# MenuBox

Én åben menu: en kolonne af poster med ramme, hvoraf én er valgt, tegnet som Turbo Visions `TMenuBox.Draw` tegner
den. En [MenuBar](menu-bar.md) folder en ud under sin tekst, og en [PopupMenu](popup-menu.md) åbner en hvor som
helst; en `MenuBox` er det, de tegner, og den tager ingen taster selv.

![En menuboks med titlen "Edit", den anden post valgt og en grå](../../en/widgets/shots/menu-box.svg)

Et program laver sjældent selv en boks: det skriver [SubMenu](menu-bar.md#submenu-menuitem-og-menuline) og lader en
menulinje eller en popup åbne den. Lav en direkte for at tegne en menu, der ikke tager tastaturet, for eksempel en
forhåndsvisning.

## I markup

Det, en boks viser, er en `SubMenu`s poster; selve boksen laves af den, der åbner den:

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

`MenuBox.measure(menu)` er den `(width, height)`, en boks til *menu* fylder: den bredeste post plus seks, dens tast
og to mellemrum, aldrig under ti; en række pr. post og to til rammen. En boks, der åbnes lavere end det, ruller, med
`▲` og `▼` på rammen, hvor poster er skjult.

## Egenskaber

| Navn | Standard | Hvad det er |
|---|---|---|
| `menu` | `None` | Den viste `SubMenu`; konstruktørens første argument. |
| `current` | `-1` | Den valgte post, et indeks i `entries()`; -1 for ingen. |
| `title` | `""` | En tekst centreret i den øverste ramme; boksen bliver bredere for at rumme den. |
| `footer` | `""` | En tekst centreret i den nederste ramme. |
| `behind` | `None` | Den widget, hvis synspunkt afgør, hvilke poster der er aktiveret. |
| `shadow` | `True` | Den kaster Turbo Visions skygge. |

En post er grå, når den er `disabled`, eller når intet kan køre dens kommando fra `behind`; en slå-til-og-fra-post,
der er slået til, har flueben `√`. Dens dele til et stylesheet: `MenuBox::item` og `MenuBox::hotkey`, hver med
`:selected` og `:disabled`.

## Taster

Ingen: menulinjen eller popuppen, der åbnede den, flytter `current` og vælger. `step(delta)`, `move(delta)` og
`page(delta)` er sådan, de flytter den, og springer skillelinjer over.

## Se også

- [`MenuBox` i biblioteksreferencen](../../../reference/navml/widgets/menu/menu_box/menu_box.md#menubox)
- [MenuBar](menu-bar.md), [PopupMenu](popup-menu.md), [ContextMenu](context-menu.md)
- [Vinduer og menuer](../10-windows-and-menus.md)
