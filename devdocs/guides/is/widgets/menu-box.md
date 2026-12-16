<!-- source: ca7062c22550 -->
# MenuBox

Ein opin valmynd: dálkur atriða í ramma, eitt þeirra valið, teiknaður eins og `TMenuBox.Draw` Turbo Vision teiknar
hann. [MenuBar](menu-bar.md) fellir einn niður undir yfirskrift sinni og [PopupMenu](popup-menu.md) opnar einn hvar
sem er; `MenuBox` er það sem þau teikna, og hann tekur enga lykla sjálfur.

![Valmyndarkassi með titlinum „Edit“, annað atriðið valið og eitt gráað](../../en/widgets/shots/menu-box.svg)

Forrit býr sjaldan sjálft til kassa: það skrifar [SubMenu](menu-bar.md#submenu-menuitem-og-menuline) og lætur stiku
eða sprettivalmynd opna hann. Búðu einn til beint til að teikna valmynd sem tekur ekki við lyklaborðinu, til dæmis
forskoðun.

## Í ívafi

Það sem kassi sýnir eru atriði `SubMenu`; kassann sjálfan býr sá til sem opnar hann:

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

## Í Python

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

`MenuBox.measure(menu)` er `(width, height)` sem kassi fyrir *menu* tekur: breiðasta atriðið að viðbættum sex,
lykli þess og tveimur bilum, aldrei undir tíu; ein lína á atriði og tvær fyrir rammann. Kassi sem er opnaður lægri
en það skrunar, með `▲` og `▼` á rammanum þar sem atriði eru falin.

## Eiginleikar

| Nafn | Sjálfgefið | Hvað það er |
|---|---|---|
| `menu` | `None` | `SubMenu` sem er sýnd; fyrsta viðfang smiðsins. |
| `current` | `-1` | Atriðið sem er valið, vísir inn í `entries()`; -1 fyrir ekkert. |
| `title` | `""` | Yfirskrift fyrir miðju í efri rammanum; kassinn breikkar til að rúma hana. |
| `footer` | `""` | Yfirskrift fyrir miðju í neðri rammanum. |
| `behind` | `None` | Viðmótshlutinn sem ræður, frá sínum sjónarhóli, hvaða atriði eru virk. |
| `shadow` | `True` | Hann varpar skugga Turbo Vision. |

Atriði er gráað þegar það er `disabled` eða ekkert getur keyrt skipun þess frá `behind`; víxlrofi sem er á fær hakið
`√`. Hlutar hans fyrir stílblað: `MenuBox::item` og `MenuBox::hotkey`, hvor með `:selected` og `:disabled`.

## Lyklar

Engir: stikan eða sprettivalmyndin sem opnaði hann færir `current` og velur. `step(delta)`, `move(delta)` og
`page(delta)` eru hvernig þær færa það, og sleppa skillínum.

## Sjá einnig

- [`MenuBox` í uppflettiriti forritasafns](../../../reference/navml/widgets/menu/menu_box/menu_box.md#menubox)
- [MenuBar](menu-bar.md), [PopupMenu](popup-menu.md), [ContextMenu](context-menu.md)
- [Gluggar og valmyndir](../10-windows-and-menus.md)
