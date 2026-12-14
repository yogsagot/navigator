<!-- source: ca7062c22550 -->
# MenuBox

Üks avatud menüü: raamitud kirjete veerg, millest üks on valitud, joonistatuna nii, nagu Turbo Visioni
`TMenuBox.Draw` seda joonistab. [MenuBar](menu-bar.md) avab selle oma pealdise all ja [PopupMenu](popup-menu.md)
avab selle ükskõik kus; `MenuBox` on see, mida nad joonistavad, ja sellel endal klahve pole.

![Menüükast pealkirjaga „Edit“, teine kirje valitud ja üks hall](../../en/widgets/shots/menu-box.svg)

Rakendus teeb kasti harva ise: see kirjutab [SubMenu](menu-bar.md#submenu-menuitem-ja-menuline) ja laseb menüüribal
või hüpikmenüül selle avada. Tehke see otse, et joonistada menüü, mis klaviatuuri ei võta, näiteks eelvaade.

## Märgistuses

Mida kast näitab, on `SubMenu` kirjed; kasti ennast teeb see, kes selle avab:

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

## Pythonis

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

`MenuBox.measure(menu)` on `(width, height)`, mille kast menüü *menu* jaoks võtab: laiim kirje pluss kuus, selle
klahv ja kaks tühikut, kuid mitte alla kümne; rida iga kirje kohta ja kaks raami jaoks. Sellest madalamana avatud kast
kerib, raamil `▲` ja `▼` seal, kus kirjeid on peidus.

## Omadused

| Nimi | Vaikimisi | Mis see on |
|---|---|---|
| `menu` | `None` | Näidatav `SubMenu`; konstruktori esimene argument. |
| `current` | `-1` | Valitud kirje, indeks loendis `entries()`; -1, kui ühtegi pole. |
| `title` | `""` | Pealdis ülemise raami keskel; kast laieneb, et see ära mahuks. |
| `footer` | `""` | Pealdis alumise raami keskel. |
| `behind` | `None` | Vidin, mille vaatepunkt otsustab, millised kirjed on lubatud. |
| `shadow` | `True` | See heidab Turbo Visioni varju. |

Kirje on hall, kui see on `disabled` või kui miski ei saa selle käsku `behind`'ist käivitada; sisse lülitatud lüliti
on märgitud `√`-ga. Selle osad stiililehe jaoks: `MenuBox::item` ja `MenuBox::hotkey`, kumbki olekutega `:selected`
ja `:disabled`.

## Klahvid

Puuduvad: menüüriba või hüpikmenüü, mis selle avas, liigutab `current`'i ja valib. `step(delta)`, `move(delta)` ja
`page(delta)` on see, kuidas nad seda liigutavad, eraldajaid vahele jättes.

## Vaata ka

- [`MenuBox` teegi teatmikus](../../../reference/navml/widgets/menu/menu_box/menu_box.md#menubox)
- [MenuBar](menu-bar.md), [PopupMenu](popup-menu.md), [ContextMenu](context-menu.md)
- [Aknad ja menüüd](../10-windows-and-menus.md)
