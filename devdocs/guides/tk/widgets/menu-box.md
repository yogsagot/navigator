<!-- source: ca7062c22550 -->
# MenuBox

Bir açyk menýu: biri saýlanan elementleriň çarçuwaly sütüni, Turbo Vision-yň `TMenuBox.Draw`-ynyň çyzyşy ýaly
çyzylýar. [MenuBar](menu-bar.md) ony öz ýazgysynyň aşagynda açýar, [PopupMenu](popup-menu.md) bolsa islendik ýerde
açýar; `MenuBox` olaryň çyzýan zadydyr we öz düwmelerini almaýar.

![Sözbaşysy "Edit" bolan menýu gutusy, ikinji element saýlanan we biri çal](../../en/widgets/shots/menu-box.svg)

Programma gutyny özi seýrek döredýär: ol [SubMenu](menu-bar.md#submenu-menuitem-we-menuline)-ny ýazýar we ony
zolagyň ýa-da açylýan menýunyň açmagyna goýberýär. Klawiaturany almaýan menýuny, mysal üçin öňünden görkezilişi,
çyzmak üçin ony gönüden-göni dörediň.

## Belgilemede

Gutynyň görkezýän zady `SubMenu`-nyň elementleridir; gutynyň özüni ony açýan döredýär:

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

## Python-da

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

`MenuBox.measure(menu)` *menu* üçin gutynyň alýan `(width, height)`-idir: iň giň element plus alty, onuň düwmesi we
iki boşluk, hiç haçan ondan az däl; her element üçin bir setir we çarçuwa üçin iki setir. Mundan gysga açylan guty
aýlanýar, elementler gizlenen ýerinde çarçuwasynda `▲` we `▼` bolýar.

## Häsiýetler

| At | Adaty baha | Näme |
|---|---|---|
| `menu` | `None` | Görkezilýän `SubMenu`; konstruktoryň birinji argumenti. |
| `current` | `-1` | Saýlanan element, `entries()`-e indeks; hiç biri üçin -1. |
| `title` | `""` | Ýokarky çarçuwanyň ortasyndaky ýazgy; guty ony sygdyrmak üçin giňelýär. |
| `footer` | `""` | Aşaky çarçuwanyň ortasyndaky ýazgy. |
| `behind` | `None` | Nukdaýnazary haýsy elementleriň açykdygyny çözýän widjet. |
| `shadow` | `True` | Ol Turbo Vision-yň kölegesini taşlaýar. |

Element `disabled` bolanda ýa-da `behind`-den hiç zat onuň buýrugyny işledip bilmeýän wagty çal bolýar; işledilen ýagdaýdaky
açyp-ýapylýan element `√` bilen bellenýär. Stil tablisasy üçin onuň bölekleri: `MenuBox::item` we `MenuBox::hotkey`,
her biri `:selected` we `:disabled` bilen.

## Düwmeler

Ýok: ony açan zolak ýa-da açylýan menýu `current`-i süýşürýär we saýlaýar. Olar ony `step(delta)`, `move(delta)` we
`page(delta)` bilen aýyryjy çyzyklary geçip süýşürýär.

## Şeýle hem serediň

- [`MenuBox` kitaphana salgylanmasynda](../../../reference/navml/widgets/menu/menu_box/menu_box.md#menubox)
- [MenuBar](menu-bar.md), [PopupMenu](popup-menu.md), [ContextMenu](context-menu.md)
- [Penjireler we menýular](../10-windows-and-menus.md)
