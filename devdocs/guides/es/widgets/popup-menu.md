<!-- source: 2dc25dfcc489 -->
# PopupMenu

Un cuadro de menú abierto por sí solo, en cualquier sitio, que responde con la entrada elegida: el `TMenuPopup` de
Turbo Vision, lo que DOS Navigator ejecutaba para ofrecer las letras de unidad sobre un panel. Se ejecuta como un
cuadro de diálogo: `execute()` devuelve el `MenuItem` elegido, o None con Esc.

![Un menú emergente titulado "Go to" con su submenú Recent abierto al lado](../../en/widgets/shots/popup-menu.svg)

Sus entradas no necesitan comando: el menú emergente responde con el elemento y quien lo llamó actúa en
consecuencia. Un elemento que sí nombra un comando aparece en gris mientras nada pueda ejecutarlo.

## En el marcado

Las entradas son un `SubMenu`, declarado como cualquier menú; el menú emergente se crea y se ejecuta desde Python:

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

Se ejecuta desde una tarea que el manejador inicia, nunca esperándolo dentro del manejador, y se lee la respuesta:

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

## Propiedades

Todas son del constructor: `PopupMenu(menu, x, y, *, ...)`.

| Argumento | Predeterminado | Qué es |
|---|---|---|
| `menu` | un `SubMenu` vacío | Las entradas. |
| `x`, `y` | `0`, `0` | La esquina superior izquierda del cuadro en la pantalla; se devuelve a ella si no cabría. |
| `current` | `-1` | La entrada seleccionada al abrirse; -1 para la primera que pueda estarlo. |
| `title`, `footer` | `""` | Rótulos en el marco superior e inferior del cuadro. |
| `behind` | `None` | El widget desde cuyo punto de vista se decide si el comando de una entrada está activado. |
| `keys` | `()` | Teclas que cierran el cuadro sobre la entrada seleccionada; `pressed` dice cuál, `selected` dónde. |
| `buttons` | `("left",)` | Los botones del ratón que eligen; un menú contextual añade `"right"`. |
| `submenu` | `None` | `(index, current)`: un submenú del primer cuadro que se abre de inmediato, y la entrada que se selecciona en él. |
| `hints` | `()` | Lo que dice la barra de teclas mientras está abierto, como pares `(label, caption)`. |
| `help_topic` | `""` | Lo que muestra F1 cuando la entrada seleccionada no nombra ningún tema. |

Tras cerrarse, `selected` es el índice de la entrada que estaba seleccionada y `pressed` la tecla de `keys` que lo
cerró, o None. Un cuadro más alto que la pantalla se recorta a ella y se desplaza.

## Teclas

| Tecla | Qué hace |
|---|---|
| Up, Down, Home, End | Moverse, saltándose los separadores y dando la vuelta |
| PgUp, PgDn | La altura de un cuadro, cuando se desplaza |
| Enter, la letra marcada | Elegir; un submenú se abre junto a su entrada |
| Right, Left | Abrir el submenú seleccionado; cerrar el cuadro superior |
| Esc | Cerrar el cuadro superior; el último responde None |
| F1 | Ayuda: el `help_topic` de la entrada seleccionada |

Un clic elige aquello sobre lo que se suelta; una pulsación fuera de todos los cuadros cierra el menú emergente.

## Véase también

- [`PopupMenu` en la referencia de la biblioteca](../../../reference/navml/widgets/menu/popup_menu/popup_menu.md#popupmenu)
- [MenuBox](menu-box.md), [ContextMenu](context-menu.md), [MenuBar](menu-bar.md)
- [Ventanas y menús](../10-windows-and-menus.md)
