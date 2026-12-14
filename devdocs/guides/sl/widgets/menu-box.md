<!-- source: ca7062c22550 -->
# MenuBox

En odprt meni: stolpec vnosov v okvirju, od katerih je eden izbran, izrisan tako, kot ga izriše `TMenuBox.Draw` iz
Turbo Visiona. [MenuBar](menu-bar.md) ga spusti pod svojim napisom, [PopupMenu](popup-menu.md) pa ga odpre kjer koli;
`MenuBox` je tisto, kar izrišeta, in sam ne sprejema nobenih tipk.

![Okvir menija z naslovom „Edit“, izbran drugi vnos, eden siv](../../en/widgets/shots/menu-box.svg)

Aplikacija le redko sama naredi okvir menija: napiše [SubMenu](menu-bar.md#submenu-menuitem-in-menuline) in ga
prepusti menijski vrstici ali pojavnemu meniju, da ga odpre. Neposredno ga naredite, ko želite izrisati meni, ki ne
prevzame tipkovnice, na primer predogled.

## V oznakah

Kar okvir prikazuje, so vnosi gradnika `SubMenu`; sam okvir naredi tisti, ki ga odpre:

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

`MenuBox.measure(menu)` je `(width, height)`, ki ga zasede okvir za *menu*: najširši vnos plus šest, njegova tipka in
dva presledka, nikoli manj kot deset; po ena vrstica za vnos in dve za okvir. Okvir, odprt nižji od tega, se drsi, z
`▲` in `▼` na okvirju tam, kjer so vnosi skriti.

## Lastnosti

| Ime | Privzeto | Kaj je |
|---|---|---|
| `menu` | `None` | Prikazani `SubMenu`; prvi argument konstruktorja. |
| `current` | `-1` | Izbrani vnos, indeks v `entries()`; -1, če ni izbran noben. |
| `title` | `""` | Napis na sredini zgornjega roba okvirja; okvir se razširi, da ga sprejme. |
| `footer` | `""` | Napis na sredini spodnjega roba okvirja. |
| `behind` | `None` | Gradnik, z vidika katerega se odloča, kateri vnosi so omogočeni. |
| `shadow` | `True` | Meče senco kot v Turbo Visionu. |

Vnos je siv, kadar je `disabled` ali kadar njegovega ukaza z vidika `behind` ne more izvesti nič; vklopljeno
stikalo je obkljukano z `√`. Njegovi deli za slogovno datoteko: `MenuBox::item` in `MenuBox::hotkey`, vsak s
`:selected` in `:disabled`.

## Tipke

Nobenih: menijska vrstica ali pojavni meni, ki ga je odprl, premika `current` in izbira. `step(delta)`, `move(delta)`
in `page(delta)` so načini, kako ga premikata, pri čemer preskočita ločilne črte.

## Glejte tudi

- [`MenuBox` v referenčnem priročniku knjižnice](../../../reference/navml/widgets/menu/menu_box/menu_box.md#menubox)
- [MenuBar](menu-bar.md), [PopupMenu](popup-menu.md), [ContextMenu](context-menu.md)
- [Okna in meniji](../10-windows-and-menus.md)
