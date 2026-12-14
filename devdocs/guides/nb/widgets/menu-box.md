<!-- source: ca7062c22550 -->
# MenuBox

Én åpen meny: en kolonne med oppføringer i en ramme, med én av dem valgt, tegnet slik Turbo Visions `TMenuBox.Draw` tegner den. En [MenuBar](menu-bar.md) folder ut en under teksten sin, og en [PopupMenu](popup-menu.md) åpner en hvor som helst; en `MenuBox` er det de tegner, og den tar ingen taster selv.

![En menyboks med tittelen «Edit», der den andre oppføringen er valgt og én er grå](../../en/widgets/shots/menu-box.svg)

Et program lager sjelden en boks selv: det skriver [SubMenu](menu-bar.md#submenu-menuitem-og-menuline) og lar en menylinje eller en popup åpne den. Lag en direkte for å tegne en meny som ikke tar tastaturet, for eksempel en forhåndsvisning.

## I markering

Det en boks viser, er oppføringene i en `SubMenu`; selve boksen lages av den som åpner den:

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

`MenuBox.measure(menu)` er `(width, height)` en boks for *menu* tar: den bredeste oppføringen pluss seks, tasten og to mellomrom, aldri under ti; én rad per oppføring og to for rammen. En boks som åpnes lavere enn det, ruller, med `▲` og `▼` på rammen der oppføringer er skjult.

## Egenskaper

| Navn | Standard | Hva det er |
|---|---|---|
| `menu` | `None` | `SubMenu` som vises; konstruktørens første argument. |
| `current` | `-1` | Den valgte oppføringen, en indeks i `entries()`; -1 for ingen. |
| `title` | `""` | En tekst midtstilt i den øverste rammen; boksen blir bredere for å få plass til den. |
| `footer` | `""` | En tekst midtstilt i den nederste rammen. |
| `behind` | `None` | Widgeten hvis ståsted avgjør hvilke oppføringer som er aktivert. |
| `shadow` | `True` | Den kaster Turbo Visions skygge. |

En oppføring er grå når den er `disabled` eller ingenting kan kjøre kommandoen dens fra `behind`; en veksler som er på, er krysset av med `√`. Delene for et stilark: `MenuBox::item` og `MenuBox::hotkey`, hver med `:selected` og `:disabled`.

## Taster

Ingen: menylinjen eller popupen som åpnet den, flytter `current` og velger. `step(delta)`, `move(delta)` og `page(delta)` er hvordan de flytter den, forbi skillelinjene.

## Se også

- [`MenuBox` i bibliotekreferansen](../../../reference/navml/widgets/menu/menu_box/menu_box.md#menubox)
- [MenuBar](menu-bar.md), [PopupMenu](popup-menu.md), [ContextMenu](context-menu.md)
- [Vinduer og menyer](../10-windows-and-menus.md)
