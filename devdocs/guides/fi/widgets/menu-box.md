<!-- source: ca7062c22550 -->
# MenuBox

Yksi avoin valikko: kehystetty kohtien sarake, josta yksi on valittuna, piirrettynä niin kuin Turbo Visionin
`TMenuBox.Draw` sen piirtää. [MenuBar](menu-bar.md) avaa sellaisen tekstinsä alle ja [PopupMenu](popup-menu.md) avaa
sellaisen mihin tahansa; `MenuBox` on se, minkä ne piirtävät, eikä se ota omia näppäimiä.

![Valikkoruutu otsikolla "Edit", toinen kohta valittuna ja yksi harmaana](../../en/widgets/shots/menu-box.svg)

Sovellus tekee ruudun harvoin itse: se kirjoittaa [SubMenu](menu-bar.md#submenu-menuitem-ja-menuline)-valikon ja
antaa valikkorivin tai ponnahdusvalikon avata sen. Tee sellainen suoraan piirtääksesi valikon, joka ei ota
näppäimistöä, kuten esikatselun.

## Merkintäkielellä

Ruudun sisältö on `SubMenu`-valikon kohdat; itse ruudun tekee se, joka sen avaa:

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

## Pythonilla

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

`MenuBox.measure(menu)` on `(width, height)`, jonka *menu*-valikon ruutu vie: levein kohta plus kuusi, sen näppäin ja
kaksi välilyöntiä, ei koskaan alle kymmenen; rivi kohtaa kohden ja kaksi kehykselle. Tätä matalammaksi avattu ruutu
vierittyy, ja sen kehyksessä on `▲` ja `▼` siellä, missä kohtia on piilossa.

## Ominaisuudet

| Nimi | Oletus | Mikä se on |
|---|---|---|
| `menu` | `None` | Näytettävä `SubMenu`; konstruktorin ensimmäinen argumentti. |
| `current` | `-1` | Valittu kohta, indeksi `entries()`-luetteloon; -1, kun mitään ei ole valittu. |
| `title` | `""` | Yläkehykseen keskitetty teksti; ruutu levenee mahtuakseen sen. |
| `footer` | `""` | Alakehykseen keskitetty teksti. |
| `behind` | `None` | Widget, jonka näkökulmasta ratkaistaan, mitkä kohdat ovat käytössä. |
| `shadow` | `True` | Se luo Turbo Visionin varjon. |

Kohta on harmaa, kun se on `disabled` tai mikään ei voi suorittaa sen komentoa `behind`-widgetistä käsin; päällä
oleva valitsin merkitään `√`. Sen osat tyylitiedostolle: `MenuBox::item` ja `MenuBox::hotkey`, kumpikin tiloilla
`:selected` ja `:disabled`.

## Näppäimet

Ei mitään: sen avannut valikkorivi tai ponnahdusvalikko siirtää `current`-arvoa ja valitsee. `step(delta)`,
`move(delta)` ja `page(delta)` ovat keinot, joilla ne siirtävät sitä erottimet ohittaen.

## Katso myös

- [`MenuBox` kirjastoviitteessä](../../../reference/navml/widgets/menu/menu_box/menu_box.md#menubox)
- [MenuBar](menu-bar.md), [PopupMenu](popup-menu.md), [ContextMenu](context-menu.md)
- [Ikkunat ja valikot](../10-windows-and-menus.md)
