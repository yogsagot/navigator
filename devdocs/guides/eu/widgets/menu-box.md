<!-- source: ca7062c22550 -->
# MenuBox

Irekitako menu bat: sarrera-zutabe markodun bat, horietako bat hautatuta, Turbo Vision-en `TMenuBox.Draw` metodoak
margotzen duen bezala margotua. [MenuBar](menu-bar.md) batek bere etiketaren azpian zabaltzen du bat, eta
[PopupMenu](popup-menu.md) batek edonon irekitzen du; `MenuBox` bat da horiek margotzen dutena, eta ez du bere
teklarik hartzen.

![«Edit» izenburuko menu-koadro bat, bigarren sarrera hautatuta eta bat grisez](../../en/widgets/shots/menu-box.svg)

Aplikazio batek gutxitan sortzen du koadro bat berak: [SubMenu](menu-bar.md#submenu-menuitem-eta-menuline) idazten du
eta barra edo laster-menu bati uzten dio irekitzen. Sortu bat zuzenean teklatua hartzen ez duen menu bat margotzeko,
aurrebista bat adibidez.

## Markaketan

Koadro batek erakusten duena `SubMenu` baten sarrerak dira; koadroa bera irekitzen duenak sortzen du:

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

## Pythonen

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

`MenuBox.measure(menu)` *menu* baten koadroak hartzen duen `(width, height)` da: sarrerarik zabalena gehi sei, bere
tekla eta bi zuriune, inoiz ez hamar baino gutxiago; errenkada bat sarrera bakoitzeko eta bi markoarentzat. Hori baino
laburrago irekitako koadro batek korritu egiten du, `▲` eta `▼` ikurrak markoan dituela sarrerak ezkutatuta dauden
lekuetan.

## Propietateak

| Izena | Lehenetsia | Zer den |
|---|---|---|
| `menu` | `None` | Erakusten den `SubMenu`; eraikitzailearen lehen argumentua. |
| `current` | `-1` | Hautatutako sarrera, `entries()` zerrendako indize bat; -1 bat ere ez badago. |
| `title` | `""` | Goiko markoan erdiratutako etiketa; koadroa zabaldu egiten da hura sartzeko. |
| `footer` | `""` | Beheko markoan erdiratutako etiketa. |
| `behind` | `None` | Zein sarrera gaituta dauden bere ikuspuntutik erabakitzen duen widgeta. |
| `shadow` | `True` | Turbo Vision-en itzala botatzen du. |

Sarrera bat grisez ageri da `disabled` denean edo `behind` widgetetik ezerk ezin duenean bere komandoa exekutatu;
aktibatuta dagoen aukera bat `√` ikurrarekin markatzen da. Estilo-orri baterako zatiak: `MenuBox::item` eta
`MenuBox::hotkey`, bakoitza `:selected` eta `:disabled` egoerekin.

## Teklak

Bat ere ez: ireki duen barrak edo laster-menuak mugitzen du `current` eta aukeratzen du. `step(delta)`, `move(delta)`
eta `page(delta)` dira hura mugitzeko erabiltzen dituztenak, bereizleak saltatuz.

## Ikusi hauek ere

- [`MenuBox` liburutegiaren erreferentzian](../../../reference/navml/widgets/menu/menu_box/menu_box.md#menubox)
- [MenuBar](menu-bar.md), [PopupMenu](popup-menu.md), [ContextMenu](context-menu.md)
- [Leihoak eta menuak](../10-windows-and-menus.md)
