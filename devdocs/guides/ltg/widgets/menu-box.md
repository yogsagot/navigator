<!-- source: ca7062c22550 -->
# MenuBox

Vīna attaiseita izvieļne: īrokstu stuobs rūmeitī, vīns nu jim izvālāts, zeimāts tai, kai jū zeimej Turbo Vision `TMenuBox.Draw`. [MenuBar](menu-bar.md) jū nūlaiž zam sova paroksta, i [PopupMenu](popup-menu.md) jū attaisa kur nabejs; `MenuBox` ir tys, kū jī zeimej, i sovu taustenu jam nav.

![Izvieļnis lūdzeņš ar viersrokstu „Edit”, ūtrais īroksts izvālāts i vīns palāks](../../en/widgets/shots/menu-box.svg)

Lītuotne lūdzeni pati taisa ratai: jei roksta [SubMenu](menu-bar.md#submenu-menuitem-i-menuline) i ļaun joslai voi izlecūšajai izvieļnei jū attaiseit. Taisit jū tīši, kab zeimātu izvieļni, kas tastaturu napajem, pīmāram, prīkšskotu.

## Īzeimēšonā

Kū lūdzeņš ruoda, ir `SubMenu` īraksti; pošu lūdzeni taisa tys, kas jū attaisa:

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

## Python kodā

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

`MenuBox.measure(menu)` ir `(width, height)`, kū aizjem lūdzeņš izvieļnei *menu*: plotuokais īroksts plus seši, juo tausteņs i divi tukšumi, nikod mozuok kai desmit; rinda kotram īrokstam i divys rūmeišam. Lūdzeņš, kas attaiseits zamuoks par tū, ritynojās, ar `▲` i `▼` iz rūmeiša tur, kur īraksti ir paslāpti.

## Eipašeibys

| Vuords | Nūklusiejums | Kas tys ir |
|---|---|---|
| `menu` | `None` | Ruodeituo `SubMenu`; konstruktora pyrmais arguments. |
| `current` | `-1` | Izvālātais īroksts, indekss `entries()`; -1, ka nivīna. |
| `title` | `""` | Paroksts viersejuo rūmeiša vydā; lūdzeņš paplašynojās, kab jū īteiptu. |
| `footer` | `""` | Paroksts apakšejuo rūmeiša vydā. |
| `behind` | `None` | Lūgreiks, kura skotupunkts izškir, kuri īraksti ir pīejami. |
| `shadow` | `True` | Jis met Turbo Vision ēnu. |

Īroksts ir palāks, kod jis ir `disabled` voi kod nikas nu `behind` navar izpyldeit juo komandu; īslāgts puorslēdzs ir atzeimāts ar `√`. Juo daļys stilu lopai: `MenuBox::item` i `MenuBox::hotkey`, kotra ar `:selected` i `:disabled`.

## Tausteni

Nivīna: josla voi izlecūšuo izvieļne, kas jū attaiseja, puorvītoj `current` i izavieļ. `step(delta)`, `move(delta)` i `page(delta)` ir tys, ar kū jī jū puorvītoj, izlaižūt atdaleituojus.

## Verīs ari

- [`MenuBox` bibliotekys rūkysgruomotā](../../../reference/navml/widgets/menu/menu_box/menu_box.md#menubox)
- [MenuBar](menu-bar.md), [PopupMenu](popup-menu.md), [ContextMenu](context-menu.md)
- [Lūgi i izvieļnis](../10-windows-and-menus.md)
