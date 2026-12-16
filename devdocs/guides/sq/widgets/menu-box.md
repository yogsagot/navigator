<!-- source: ca7062c22550 -->
# MenuBox

Një meny e hapur: një kolonë zërash me kornizë, me njërin prej tyre të përzgjedhur, e vizatuar ashtu siç e vizaton
`TMenuBox.Draw` i Turbo Vision. Një [MenuBar](menu-bar.md) e hap njërën poshtë titullit të vet dhe një
[PopupMenu](popup-menu.md) e hap kudo; një `MenuBox` është ajo që vizatojnë ata, dhe nuk merr asnjë tast të vetin.

![Një kuti menyje me titullin «Edit», me zërin e dytë të përzgjedhur dhe njërin gri](../../en/widgets/shots/menu-box.svg)

Një aplikacion rrallë e krijon vetë një kuti: shkruan [SubMenu](menu-bar.md#submenu-menuitem-dhe-menuline) dhe lë një
shirit ose një meny kërcyese ta hapë. Krijojeni drejtpërdrejt për të vizatuar një meny që nuk merr tastierën, si një
pamje paraprake.

## Në shënjim

Ajo që tregon një kuti janë zërat e një `SubMenu`; vetë kutinë e krijon kushdo që e hap:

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

## Në Python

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

`MenuBox.measure(menu)` është `(width, height)` që zë një kuti për *menu*: zëri më i gjerë plus gjashtë, tasti i tij
dhe dy hapësira, kurrë nën dhjetë; një rresht për çdo zë dhe dy për kornizën. Një kuti e hapur më e shkurtër se kaq
lëviz, me `▲` dhe `▼` në kornizë aty ku ka zëra të fshehur.

## Vetitë

| Emri | Parazgjedhja | Çfarë është |
|---|---|---|
| `menu` | `None` | `SubMenu` që shfaqet; argumenti i parë i konstruktorit. |
| `current` | `-1` | Zëri i përzgjedhur, një indeks në `entries()`; -1 për asnjë. |
| `title` | `""` | Një titull në qendër të kornizës së sipërme; kutia zgjerohet për ta nxënë. |
| `footer` | `""` | Një titull në qendër të kornizës së poshtme. |
| `behind` | `None` | Widget-i pikëpamja e të cilit vendos cilët zëra janë të aktivizuar. |
| `shadow` | `True` | Hedh hijen e Turbo Vision. |

Një zë është gri kur është `disabled` ose kur asgjë nuk mund ta ekzekutojë komandën e tij nga `behind`; një çelës që
është i ndezur shënohet me `√`. Pjesët e tij për një fletë stili: `MenuBox::item` dhe `MenuBox::hotkey`, secila me
`:selected` dhe `:disabled`.

## Tastet

Asnjë: shiriti ose menyja kërcyese që e hapi e lëviz `current` dhe zgjedh. `step(delta)`, `move(delta)` dhe
`page(delta)` janë mënyra si e lëvizin ata, duke kapërcyer ndarësit.

## Shihni edhe

- [`MenuBox` në referencën e bibliotekës](../../../reference/navml/widgets/menu/menu_box/menu_box.md#menubox)
- [MenuBar](menu-bar.md), [PopupMenu](popup-menu.md), [ContextMenu](context-menu.md)
- [Dritaret dhe menytë](../10-windows-and-menus.md)
