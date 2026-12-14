<!-- source: 2dc25dfcc489 -->
# PopupMenu

Un quadre de menú obert per si sol, a qualsevol lloc, que respon amb l'entrada triada: el `TMenuPopup` de Turbo
Vision, el que DOS Navigator executava per oferir les lletres d'unitat sobre un plafó. S'executa com un quadre de
diàleg: `execute()` retorna el `MenuItem` triat, o None per a Esc.

![Un menú emergent titulat «Go to» amb el seu submenú Recent obert al costat](../../en/widgets/shots/popup-menu.svg)

Les seves entrades no necessiten cap ordre: el menú emergent respon amb l'entrada, i qui el crida actua en
conseqüència. Una entrada que sí que indica una ordre es mostra en gris mentre res no la pot executar.

## En marcatge

Les entrades són un `SubMenu`, declarat com qualsevol menú; el menú emergent es crea i s'executa des de Python:

```nml
from navml.widgets.menu.menu_item import MenuItem
from navml.widgets.menu.menu_line import MenuLine
from navml.widgets.menu.sub_menu import SubMenu

#: Where Go to can take a panel.
GoToMenu(SubMenu):
    text: "Go to"
    footer: "Ins add"
    MenuItem: text='~1~ /home/user'
    MenuItem: text='~2~ /etc'
    MenuItem: text='~3~ /var/log'
    MenuLine:
    SubMenu: text='~R~ecent'
        id: recent
        MenuItem: text='/srv/backup'
        MenuItem: text='/tmp'
```

## En Python

<!-- shot: 50x12 -->
```python
from navml.widgets.menu.popup_menu import PopupMenu
from navml.widgets.menu.sub_menu import SubMenu


def example() -> PopupMenu:
    menu = SubMenu()
    for key, path in enumerate(("/home/user", "/etc", "/var/log"), 1):
        menu.add_item(f"~{key}~ {path}")
    menu.add_line()
    recent = menu.add_submenu("~R~ecent")
    recent.add_item("/srv/backup")
    recent.add_item("/tmp")
    # The box's corner at 4, 1; Recent (entry 4) opened, its first entry selected.
    return PopupMenu(menu, 4, 1, title="Go to", submenu=(4, 0))
```

Executeu-lo des d'una tasca que el gestor engega, mai esperat (await) dins del gestor, i llegiu la resposta:

```python
from navml.widgets.menu.popup_menu import PopupMenu


async def go_to(app, menu, panel) -> None:
    popup = PopupMenu(menu, 4, 1, title="Go to", keys=("insert",))
    chosen = await popup.execute(app)
    if popup.pressed == "insert":
        ...                                    # Ins closed it on popup.selected
    elif chosen is not None:
        panel.path = chosen.text.split(" ", 1)[-1]
```

## Propietats

Totes són del constructor: `PopupMenu(menu, x, y, *, ...)`.

| Argument | Per defecte | Què és |
|---|---|---|
| `menu` | un `SubMenu` buit | Les entrades. |
| `x`, `y` | `0`, `0` | La cantonada superior esquerra del quadre a la pantalla; es torna a posar dins si no hi cabria. |
| `current` | `-1` | L'entrada seleccionada en obrir-se; -1 per a la primera que ho pugui estar. |
| `title`, `footer` | `""` | Rètols als marcs superior i inferior del quadre. |
| `behind` | `None` | El giny des del punt de vista del qual es decideix si l'ordre d'una entrada està activada. |
| `keys` | `()` | Tecles que tanquen el quadre sobre l'entrada seleccionada; `pressed` diu quina, `selected` on. |
| `buttons` | `("left",)` | Els botons del ratolí que trien; un menú contextual hi afegeix `"right"`. |
| `submenu` | `None` | `(index, current)`: un submenú del primer quadre que s'obre de seguida, i l'entrada que s'hi selecciona. |
| `hints` | `()` | Què diu la barra de tecles mentre és obert, com a parells `(label, caption)`. |
| `help_topic` | `""` | Què mostra F1 quan l'entrada seleccionada no indica cap tema. |

Quan es tanca, `selected` és l'índex de l'entrada que estava seleccionada i `pressed` la tecla de `keys` que l'ha
tancat, o None. Un quadre més alt que la pantalla s'hi retalla i es desplaça.

## Tecles

| Tecla | Què fa |
|---|---|
| Up, Down, Home, End | Es mou, saltant els separadors i tornant a començar |
| PgUp, PgDn | L'alçada d'un quadre, quan es desplaça |
| Enter, la lletra marcada | Tria; un submenú s'obre al costat de la seva entrada |
| Right, Left | Obre el submenú seleccionat; tanca el quadre superior |
| Esc | Tanca el quadre superior; l'últim respon None |
| F1 | Ajuda: el `help_topic` de l'entrada seleccionada |

Un clic tria allò sobre què es deixa anar el botó; prémer fora de tots els quadres tanca el menú emergent.

## Vegeu també

- [`PopupMenu` a la referència de la biblioteca](../../../reference/navml/widgets/menu/popup_menu/popup_menu.md#popupmenu)
- [MenuBox](menu-box.md), [ContextMenu](context-menu.md), [MenuBar](menu-bar.md)
- [Finestres i menús](../10-windows-and-menus.md)
