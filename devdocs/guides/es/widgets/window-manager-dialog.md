<!-- source: 52603f794f43 -->
# WindowManagerDialog

*Ventana > Lista* (Alt+0): el *Administrador de ventanas* de DOS Navigator. Lista las ventanas de un
[Desktop](desktop.md), la superior primero, en un [WindowList](window-list.md); Aceptar responde con la ventana bajo
el cursor, Cerrar cierra esa ventana y sigue abierto mientras quede alguna.

![El Windows Manager listando tres ventanas](../../en/widgets/shots/window-manager-dialog.svg)

El escritorio lo abre por sí mismo para el comando `WindowManager` (Alt+0, Win+0) y trae al frente la ventana
elegida, así que una aplicación normalmente no necesita nada más que la tecla.

## En el marcado

Un documento deriva de él para cambiar lo que dice o qué página de ayuda pide su botón Ayuda; en la mitad escrita a
mano la lista es `windows` y los botones `pick`, `shut`, `abandon` y `helper`:

```nml
from navml.widgets.window_manager import WindowManagerDialog

#: The Windows Manager, pointing F1 at the application's own page.
AppWindowManager(WindowManagerDialog):
    title: "Windows"
    help_topic: "windows.md"
```

## En Python

<!-- shot: 74x17 -->
```python
from navml.widgets import Desktop, Window
from navml.widgets.window_manager import WindowManagerDialog


def example() -> WindowManagerDialog:
    desktop = Desktop(width=80, height=23)
    for title in ("Notes", "Log", "Bookmarks"):
        desktop.open(Window(title=title, width=30, height=8))
    return WindowManagerDialog(desktop)
```

Se ejecuta como cualquier cuadro de diálogo, desde una tarea que el manejador inicia, nunca esperándolo dentro del
manejador:

```python
from navml.widgets.window_manager import WindowManagerDialog


async def pick_window(app, desktop) -> None:
    chosen = await WindowManagerDialog(desktop).execute(app)
    if chosen is not None:
        desktop.activate(chosen)
```

## Propiedades

| Nombre | Qué es |
|---|---|
| `desktop` | El escritorio cuyas ventanas se listan; el argumento del constructor. |
| `windows` | El [WindowList](window-list.md). |
| `refresh()` | Vuelve a listar las ventanas visibles del escritorio, la superior primero. |
| `accept()` | La ventana bajo el cursor: la respuesta del cuadro de diálogo. |
| `close_selected()` | Cierra la ventana bajo el cursor, preguntando antes si debe hacerlo. |

Es un [Dialog](dialog.md) de 70 por 14, con todos los rectángulos del original. Cerrar aparece en gris mientras la
ventana bajo el cursor no es `closable`, y el cuadro de diálogo se cierra cuando lo hace la última ventana.

## Teclas

| Tecla | Qué hace |
|---|---|
| Enter, Alt+K | Responde con la ventana bajo el cursor |
| Alt+L | Cierra esa ventana |
| 1 .. 9 | Responde con la ventana de ese número |
| Esc | Cancela |
| Alt+H | Ayuda: el comando `Help` de la aplicación |

## Véase también

- [`WindowManagerDialog` en la referencia de la biblioteca](../../../reference/navml/widgets/window_manager/window_manager.md#windowmanagerdialog)
- [WindowList](window-list.md), [Window](window.md), [Desktop](desktop.md), [Dialog](dialog.md)
- [Ventanas y menús](../10-windows-and-menus.md)
