<!-- source: 7ab097e11283 -->
# Window

Una ventana con marco sobre un [Desktop](desktop.md) que el usuario puede arrastrar, redimensionar, ampliar y cerrar: el `TWindow` de Turbo Vision. Las ventanas se superponen; la de arriba es la activa y tiene el teclado.

![Una ventana titulada "Bookmarks" que contiene una lista](../../en/widgets/shots/window.svg)

## En el marcado

```nml
from navml.commands import CloseWindow
from navml.widgets.dialog.list_viewer import ListViewer
from navml.widgets.window import Window

#: A list of bookmarks, in a window of its own.
BookmarkWindow(Window):
    title: "Bookmarks"
    help_topic: "bookmarks.md"
    x = 10
    y = 3
    width = 40
    height = 12
    min_width: 24
    first_focus: list

    keys:
        escape: CloseWindow

    ListViewer:
        id: list
        framed: False
        anchors:
            fill: 1
```

El rectángulo es estado: arrastrar, redimensionar y ampliar asignan `x`, `y`, `width` y `height`, así que se les dan valores iniciales con `=`, nunca con un enlace.

## En Python

<!-- shot: 50x12 -->
```python
from navml.widgets.dialog.list_viewer import ListViewer
from navml.widgets.window import Window


def example() -> Window:
    window = Window(title="Bookmarks", x=5, y=1, width=40, height=10, min_width=24)
    places = ListViewer(parent=window, framed=False)
    places.pin_edges(left=1, right=1, top=1, bottom=1)   # markup's `anchors: fill: 1`
    places.items = ["/home/user", "/etc", "/var/log", "/srv/backup", "/tmp"]
    window.first_focus = places
    return window
```

Una ventana se muestra abriéndola en un escritorio, que la numera, la pone encima y le da el teclado:

```python
from navml.widgets import Desktop, Window

desktop = Desktop()
notes = desktop.open(Window(title="Notes", x=2, y=1, width=30, height=10))
notes.move_to(4, 2)       # kept on the desktop
notes.resize_to(36, 12)   # kept above min_width and min_height
notes.toggle_zoom()       # fill the desktop, or go back
notes.close()             # off the desktop; the next one is activated
```

## Propiedades

| Propiedad | Predeterminado | Qué es |
|---|---|---|
| `title` | `""` | Se muestra centrado en el borde superior. |
| `number` | `0` | Su lugar en Win+1 .. Win+9 y en la tira de ventanas; se lo da el escritorio. |
| `closable` | `True` | Si se pinta el icono `[■]` y la cierra. |
| `zoomable` | `True` | Si se pinta el icono `[↑]` y un doble clic en el título la amplía. |
| `resizable` | `True` | Si la esquina inferior derecha es un asidero. |
| `tileable` | `True` | Si *Ventana > Mosaico* y *Cascada* la colocan. |
| `min_width`, `min_height` | `16`, `6` | Lo más pequeña que puede dejarla un redimensionado. |
| `zoomed` | `False` | Si llena todo el escritorio; lo alterna `toggle_zoom()`, nunca se enlaza. |
| `first_focus` | `None` | El control al que va el teclado cada vez que se activa. |
| `local_menu` | `None` | El menú que abren sobre ella un clic derecho o Shift+F10; véase [ContextMenu](context-menu.md). |
| `help_topic` | `""` | Lo que muestra F1 mientras está activa. |

Una ventana que tiene algo que perder responde `True` desde `must_ask()` y pregunta en `ask_to_close()`; el icono de cierre, Ctrl+F4, *Cerrar todo* y salir pasan por ellos.

## Teclas

Las teclas del escritorio actúan sobre la ventana activa:

| Tecla | Qué hace |
|---|---|
| Ctrl+F5 | Tamaño y posición: las flechas mueven, Shift+flechas redimensionan, Enter conserva, Esc deshace |
| Alt+Z | Amplía, o vuelve atrás |
| F9, Shift+F9 | La ventana siguiente o anterior |
| Ctrl+F4 | Cierra |
| Alt+0 | La lista de ventanas ([WindowManagerDialog](window-manager-dialog.md)) |
| Alt+Shift+F1 .. F9 | La ventana de ese número |

Arrastrar el título la mueve, arrastrar el asidero la redimensiona y un clic en `[■]` la cierra.

## Véase también

- [`Window` en la referencia de la biblioteca](../../../reference/navml/widgets/window/window.md#window)
- [Desktop](desktop.md), [WindowStrip](window-strip.md), [WindowManagerDialog](window-manager-dialog.md)
- [Ventanas y menús](../10-windows-and-menus.md)
