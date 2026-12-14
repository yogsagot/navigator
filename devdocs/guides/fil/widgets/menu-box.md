<!-- source: ca7062c22550 -->
# MenuBox

Isang bukas na menu: isang column ng mga entry na may frame at may isang napili, pinipinta gaya ng pagpinta ng
`TMenuBox.Draw` ng Turbo Vision. Nagbababa ang [MenuBar](menu-bar.md) ng isa sa ilalim ng caption nito at nagbubukas
ang [PopupMenu](popup-menu.md) ng isa kahit saan; ang `MenuBox` ang pinipinta nila, at wala itong sariling mga key.

![Isang kahon ng menu na may pamagat na "Edit", napili ang ikalawang entry at kulay-abo ang isa](../../en/widgets/shots/menu-box.svg)

Bihirang gumawa ng kahon ang isang application mismo: isinusulat nito ang
[SubMenu](menu-bar.md#submenu-menuitem-at-menuline) at hinahayaang buksan ito ng isang bar o popup. Gumawa ng isa
nang direkta para mag-paint ng menu na hindi tumatanggap ng keyboard, gaya ng preview.

## Sa markup

Ang ipinapakita ng kahon ay ang mga entry ng isang `SubMenu`; ang kahon mismo ay ginagawa ng sinumang nagbubukas nito:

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

## Sa Python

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

Ang `MenuBox.measure(menu)` ay ang `(width, height)` na kinukuha ng kahon para sa *menu*: ang pinakamalapad na entry
dagdag ang anim, ang key nito at dalawang espasyo, hindi kailanman bababa sa sampu; isang hilera bawat entry at
dalawa para sa frame. Nag-i-scroll ang kahong binuksan nang mas maikli roon, na may `▲` at `▼` sa frame nito kung
saan may nakatagong mga entry.

## Mga property

| Pangalan | Default | Ano ito |
|---|---|---|
| `menu` | `None` | Ang `SubMenu` na ipinapakita; ang unang argument ng constructor. |
| `current` | `-1` | Ang napiling entry, isang index sa `entries()`; -1 kung wala. |
| `title` | `""` | Isang caption na nakagitna sa itaas na frame; lumalapad ang kahon para magkasya ito. |
| `footer` | `""` | Isang caption na nakagitna sa ibabang frame. |
| `behind` | `None` | Ang widget na ang pananaw ang nagpapasya kung aling mga entry ang naka-enable. |
| `shadow` | `True` | Naglalabas ito ng anino ng Turbo Vision. |

Kulay-abo ang isang entry kapag `disabled` ito o walang makapagpapatakbo ng utos nito mula sa `behind`; minamarkahan
ng `√` ang toggle na naka-on. Ang mga part nito para sa stylesheet: `MenuBox::item` at `MenuBox::hotkey`, bawat isa
na may `:selected` at `:disabled`.

## Mga key

Wala: ang bar o popup na nagbukas nito ang naggagalaw ng `current` at pumipili. Ang `step(delta)`, `move(delta)` at
`page(delta)` ang paraan ng paggalaw nila rito, nilalaktawan ang mga linya.

## Tingnan din

- [`MenuBox` sa sanggunian ng library](../../../reference/navml/widgets/menu/menu_box/menu_box.md#menubox)
- [MenuBar](menu-bar.md), [PopupMenu](popup-menu.md), [ContextMenu](context-menu.md)
- [Mga window at menu](../10-windows-and-menus.md)
