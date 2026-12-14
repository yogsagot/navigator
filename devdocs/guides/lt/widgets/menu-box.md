<!-- source: ca7062c22550 -->
# MenuBox

Vienas atvertas meniu: įrašų stulpelis rėmelyje, kuriame vienas įrašas pažymėtas, piešiamas taip, kaip jį piešia
Turbo Vision `TMenuBox.Draw`. [MenuBar](menu-bar.md) išskleidžia jį po savo antrašte, o [PopupMenu](popup-menu.md)
atveria bet kur; `MenuBox` yra tai, ką jie piešia, ir savų klavišų jis nepriima.

![Meniu langelis pavadinimu „Edit“, antrasis įrašas pažymėtas, vienas papilkintas](../../en/widgets/shots/menu-box.svg)

Programa retai pati kuria langelį: ji parašo [SubMenu](menu-bar.md#submenu-menuitem-ir-menuline) ir leidžia jį
atverti juostai ar iškylančiajam meniu. Sukurkite jį tiesiogiai, kai norite nupiešti meniu, kuris nepriima
klaviatūros, pavyzdžiui, peržiūrą.

## Žymėjime

Tai, ką rodo langelis, yra `SubMenu` įrašai; patį langelį sukuria tas, kas jį atveria:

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

## Python kalba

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

`MenuBox.measure(menu)` yra `(width, height)`, kurį užima langelis meniu *menu*: plačiausias įrašas plius šeši, jo
klavišas ir du tarpai, niekada ne mažiau nei dešimt; po eilutę įrašui ir dvi rėmeliui. Už tai trumpesnis atvertas
langelis slenka, o ten, kur įrašai paslėpti, jo rėmelyje rodomi `▲` ir `▼`.

## Savybės

| Pavadinimas | Numatytoji reikšmė | Kas tai yra |
|---|---|---|
| `menu` | `None` | Rodomas `SubMenu`; pirmasis konstruktoriaus argumentas. |
| `current` | `-1` | Pažymėtas įrašas, indeksas į `entries()`; -1, jei nėra. |
| `title` | `""` | Antraštė viršutinio rėmelio viduryje; langelis paplatėja, kad ji tilptų. |
| `footer` | `""` | Antraštė apatinio rėmelio viduryje. |
| `behind` | `None` | Valdiklis, kurio požiūriu sprendžiama, kurie įrašai įjungti. |
| `shadow` | `True` | Meta Turbo Vision šešėlį. |

Įrašas papilkinamas, kai jis yra `disabled` arba niekas iš `behind` negali vykdyti jo komandos; įjungtas
perjungiamasis įrašas pažymimas `√`. Jo dalys stilių lapui: `MenuBox::item` ir `MenuBox::hotkey`, kiekviena su
`:selected` ir `:disabled`.

## Klavišai

Nėra: `current` perkelia ir pasirenka jį atvėrusi juosta ar iškylantysis meniu. `step(delta)`, `move(delta)` ir
`page(delta)` – tai būdai, kuriais jie jį perkelia, praleisdami skirtukus.

## Taip pat žr.

- [`MenuBox` bibliotekos žinyne](../../../reference/navml/widgets/menu/menu_box/menu_box.md#menubox)
- [MenuBar](menu-bar.md), [PopupMenu](popup-menu.md), [ContextMenu](context-menu.md)
- [Langai ir meniu](../10-windows-and-menus.md)
