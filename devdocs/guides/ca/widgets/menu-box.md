<!-- source: ca7062c22550 -->
# MenuBox

Un menú obert: una columna d'entrades amb marc, amb una d'elles seleccionada, pintada com la pinta el
`TMenuBox.Draw` de Turbo Vision. Una [MenuBar](menu-bar.md) en desplega un sota el seu rètol i un
[PopupMenu](popup-menu.md) n'obre un a qualsevol lloc; un `MenuBox` és el que pinten, i no pren cap tecla pròpia.

![Un quadre de menú titulat «Edit», amb la segona entrada seleccionada i una en gris](../../en/widgets/shots/menu-box.svg)

Una aplicació rarament crea un quadre ella mateixa: escriu el [SubMenu](menu-bar.md#submenu-menuitem-i-menuline) i
deixa que una barra o un menú emergent l'obri. Creeu-ne un directament per pintar un menú que no pren el teclat, com
ara una previsualització.

## En marcatge

El que mostra un quadre són les entrades d'un `SubMenu`; el quadre mateix el crea qui l'obre:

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

## En Python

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

`MenuBox.measure(menu)` és la `(width, height)` que ocupa un quadre per a *menu*: l'entrada més ampla més sis, la
seva tecla i dos espais, mai menys de deu; una fila per entrada i dues per al marc. Un quadre obert més baix que això
es desplaça, amb `▲` i `▼` al marc on hi ha entrades amagades.

## Propietats

| Nom | Per defecte | Què és |
|---|---|---|
| `menu` | `None` | El `SubMenu` que es mostra; el primer argument del constructor. |
| `current` | `-1` | L'entrada seleccionada, un índex a `entries()`; -1 per a cap. |
| `title` | `""` | Un rètol centrat al marc superior; el quadre s'eixampla per contenir-lo. |
| `footer` | `""` | Un rètol centrat al marc inferior. |
| `behind` | `None` | El giny des del punt de vista del qual es decideix quines entrades estan activades. |
| `shadow` | `True` | Fa l'ombra de Turbo Vision. |

Una entrada es mostra en gris quan està `disabled` o quan res no pot executar la seva ordre des de `behind`; una
opció que està activada es marca amb `√`. Les seves parts per a un full d'estils: `MenuBox::item` i
`MenuBox::hotkey`, cadascuna amb `:selected` i `:disabled`.

## Tecles

Cap: la barra o el menú emergent que l'ha obert mou `current` i tria. `step(delta)`, `move(delta)` i `page(delta)`
són com el mouen, saltant els separadors.

## Vegeu també

- [`MenuBox` a la referència de la biblioteca](../../../reference/navml/widgets/menu/menu_box/menu_box.md#menubox)
- [MenuBar](menu-bar.md), [PopupMenu](popup-menu.md), [ContextMenu](context-menu.md)
- [Finestres i menús](../10-windows-and-menus.md)
