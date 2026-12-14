<!-- source: 1c0cf3dcafd1 -->
# Desktop

La capa sobre la que viven las ventanas: el `TDeskTop` de Turbo Vision, sin su fondo. Guarda el orden de las ventanas
(la de arriba tiene el teclado), las numera del 1 al 9 y ejecuta los comandos de ventana: ampliar, siguiente,
cerrar, mosaico, cascada, la lista. Un escritorio no pinta nada por sí mismo, así que lo que haya detrás se ve entre
las ventanas; aquí es el patrón de escritorio de DOS Navigator.

![Dos ventanas superpuestas en un escritorio, la segunda encima y activa](../../en/widgets/shots/desktop.svg)

## En el marcado

Las ventanas declaradas como hijas de un escritorio están en él desde el principio, numeradas en orden; la última
queda encima. Sus rectángulos son estado que cambia el usuario, así que se dan con `=`, nunca enlazados.

```nml
from navml.widgets.desktop import Desktop
from navml.widgets.dialog.list_viewer import ListViewer
from navml.widgets.window import Window

#: Two windows to start with.
Workspace(Desktop):
    Window:
        id: folders
        title: "Folders"
        x = 2
        y = 1
        width = 26
        height = 9

        ListViewer:
            items: ["bin", "docs", "src", "tests"]
            framed: False
            anchors:
                fill: 1

    Window:
        id: notes
        title: "Notes"
        x = 18
        y = 4
        width = 34
        height = 10

        ListViewer:
            items: ["Release on Friday", "Answer the mail", "Back up /srv"]
            framed: False
            anchors:
                fill: 1
```

Coloque el escritorio donde puedan ir las ventanas, normalmente llenando la franja entre una barra de menús y una
barra de teclas; su tamaño lo enlaza quien lo coloca, y cada ventana se devuelve dentro de él cuando se encoge.

## En Python

`open()` añade una ventana encima, la numera y le da el teclado:

<!-- shot: 56x16 -->
```python
from navml.widgets.desktop import Desktop
from navml.widgets.dialog.list_viewer import ListViewer
from navml.widgets.window import Window


def example() -> Desktop:
    desktop = Desktop(width=56, height=16)
    for title, x, y, items in (("Folders", 2, 1, ["bin", "docs", "src", "tests"]),
                               ("Notes", 18, 4, ["Release on Friday", "Answer the mail", "Back up /srv"])):
        window = Window(title=title, x=x, y=y, width=34 if title == "Notes" else 26, height=10)
        lines = ListViewer(parent=window, items=items, framed=False)
        lines.pin_edges(left=1, top=1, right=1, bottom=1)
        desktop.open(window)
    return desktop
```

Después, con la aplicación en marcha:

```python
from navml.widgets.desktop import Desktop
from navml.widgets.window import Window

desktop = Desktop()
notes = desktop.open(Window(title="Notes", x=2, y=1, width=30, height=10))
log = desktop.open(Window(title="Log", x=10, y=4, width=30, height=10))
desktop.active_window          # log: the last opened is on top
desktop.activate(notes)        # bring it forward, with the control that had its keyboard
desktop.window_numbered(1)     # notes: Win+1, or Alt+Shift+F1
desktop.tile()                 # Window > Tile; also cascade() and close_all()
```

## Propiedades y métodos

| Nombre | Qué es |
|---|---|
| `active_window` | La ventana de arriba, que tiene el teclado; `None` en un escritorio vacío. Reactiva. |
| `open_windows` | Las ventanas en el orden en que llegaron, una tupla que se sustituye cuando una se abre o se cierra. Reactiva: enlácese a ella para listarlas. |
| `open(window)` | Pone una ventana encima, la numera y le da el teclado. |
| `activate(window)` | Sube una ventana y le devuelve el control que tuvo el teclado por última vez. |
| `close_window(window)` | Quita una ventana; se activa la siguiente y los números se reordenan sin huecos. |
| `windows()` | Las ventanas, de abajo arriba. |
| `window_numbered(n)` | La ventana con el número *n*, si la hay. |
| `next_window()`, `previous_window()` | Activan la ventana siguiente o la anterior. |
| `tile()`, `cascade()`, `close_all()` | *Ventana > Mosaico*, *Cascada* y *Cerrar todo* de DOS Navigator. |

## Eventos y teclas

| Evento | Cuándo |
|---|---|
| `OpenedEvent` | Se abrió una ventana mientras la aplicación está en marcha. |
| `EmptiedEvent` | Se cerró la última ventana. |

| Tecla | Qué hace |
|---|---|
| Ctrl+F5 | Cambia el tamaño o mueve la ventana activa |
| Alt+Z | Amplía la ventana activa |
| F9, Shift+F9 | La ventana siguiente o la anterior |
| Ctrl+F4 | Cierra la ventana activa |
| Alt+0, Win+0 | La lista de ventanas |
| Win+1 .. Win+9, Alt+Shift+F1 .. F9 | La ventana con ese número |

Las teclas llegan al escritorio después de los hijos de la ventana activa, así que una ventana puede quedarse alguna
para sí.

## Véase también

- [`Desktop` en la referencia de la biblioteca](../../../reference/navml/widgets/desktop/desktop.md#desktop)
- [Window](window.md), [WindowList](window-list.md), [WindowStrip](window-strip.md),
  [WindowManagerDialog](window-manager-dialog.md)
- [Ventanas y menús](../10-windows-and-menus.md)
