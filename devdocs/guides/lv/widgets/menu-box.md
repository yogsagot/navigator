<!-- source: ca7062c22550 -->
# MenuBox

Viena atvērta izvēlne: ierāmēta ierakstu kolonna, kurā viens ieraksts ir iezīmēts, zīmēta tā, kā to zīmē Turbo Vision
`TMenuBox.Draw`. [MenuBar](menu-bar.md) to nolaiž zem sava uzraksta, un [PopupMenu](popup-menu.md) to atver jebkur;
`MenuBox` ir tas, ko tie zīmē, un pats savu taustiņu tam nav.

![Izvēlnes lodziņš ar virsrakstu "Rediģēt", otrais ieraksts iezīmēts un viens pelēks](../../en/widgets/shots/menu-box.svg)

Lietotne lodziņu pati veido reti: tā uzraksta [SubMenu](menu-bar.md#submenu-menuitem-un-menuline) un ļauj joslai vai
uznirstošajai izvēlnei to atvērt. Veidojiet to tieši, lai uzzīmētu izvēlni, kas nesaņem tastatūru, piemēram,
priekšskatījumu.

## Iezīmēšanā

Ko lodziņš rāda, ir `SubMenu` ieraksti; pašu lodziņu veido tas, kas to atver:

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

`MenuBox.measure(menu)` ir `(width, height)`, ko aizņem lodziņš izvēlnei *menu*: platākais ieraksts plus seši, tā
taustiņš un divas atstarpes, nekad ne mazāk par desmit; rinda katram ierakstam un divas rāmim. Lodziņš, kas atvērts
īsāks par to, ritinās, ar `▲` un `▼` rāmī tur, kur ieraksti ir paslēpti.

## Īpašības

| Nosaukums | Noklusējums | Kas tas ir |
|---|---|---|
| `menu` | `None` | Parādītā `SubMenu`; konstruktora pirmais arguments. |
| `current` | `-1` | Iezīmētais ieraksts, indekss `entries()`; -1, ja neviena. |
| `title` | `""` | Uzraksts augšējā rāmja vidū; lodziņš paplašinās, lai to ietvertu. |
| `footer` | `""` | Uzraksts apakšējā rāmja vidū. |
| `behind` | `None` | Logrīks, no kura skatpunkta tiek lemts, kuri ieraksti ir iespējoti. |
| `shadow` | `True` | Tas met Turbo Vision ēnu. |

Ieraksts ir pelēks, ja tas ir `disabled` vai ja tā komandu no `behind` nekas nevar izpildīt; ieslēgts pārslēdzējs ir
atzīmēts ar `√`. Tā daļas stila lapai: `MenuBox::item` un `MenuBox::hotkey`, katra ar `:selected` un `:disabled`.

## Taustiņi

Nav: `current` pārvieto un izvēlas josla vai uznirstošā izvēlne, kas to atvēra. `step(delta)`, `move(delta)` un
`page(delta)` ir tas, ar ko tās to pārvieto, izlaižot atdalītājus.

## Skatīt arī

- [`MenuBox` bibliotēkas rokasgrāmatā](../../../reference/navml/widgets/menu/menu_box/menu_box.md#menubox)
- [MenuBar](menu-bar.md), [PopupMenu](popup-menu.md), [ContextMenu](context-menu.md)
- [Logi un izvēlnes](../10-windows-and-menus.md)
