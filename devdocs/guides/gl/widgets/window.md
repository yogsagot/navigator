<!-- source: 7ab097e11283 -->
# Window

Unha xanela con marco nun [Desktop](desktop.md) que o usuario pode arrastrar, redimensionar, ampliar e pechar: o
`TWindow` de Turbo Vision. As xanelas superpóñense; a de máis arriba é a activa e ten o teclado.

![Unha xanela titulada «Bookmarks» cunha lista](../../en/widgets/shots/window.svg)

## En marcado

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

O rectángulo é estado: arrastrar, redimensionar e ampliar asignan `x`, `y`, `width` e `height`, así que déalles
valores iniciais con `=`, nunca cunha vinculación.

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

Unha xanela móstrase abríndoa nun escritorio, que lle dá un número, a pon enriba e lle dá o teclado:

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

| Propiedade | Por defecto | Que é |
|---|---|---|
| `title` | `""` | Móstrase centrado no bordo superior. |
| `number` | `0` | O seu lugar en Win+1 .. Win+9 e na barra de xanelas; dállo o escritorio. |
| `closable` | `True` | Se se pinta a icona `[■]` e a pecha. |
| `zoomable` | `True` | Se se pinta a icona `[↑]` e un dobre clic no título a amplía. |
| `resizable` | `True` | Se a esquina inferior dereita é un tirador. |
| `tileable` | `True` | Se *Xanela > Mosaico* e *Fervenza* a colocan. |
| `min_width`, `min_height` | `16`, `6` | O máis pequena que a pode deixar un redimensionamento. |
| `zoomed` | `False` | Enchendo todo o escritorio; altérnase con `toggle_zoom()`, nunca se vincula. |
| `first_focus` | `None` | O control ao que vai o teclado cada vez que se activa. |
| `local_menu` | `None` | O menú que abre sobre ela un clic co botón dereito ou Shift+F10; vexa [ContextMenu](context-menu.md). |
| `help_topic` | `""` | O que mostra F1 mentres está activa. |

Unha xanela con algo que perder devolve `True` desde `must_ask()` e pregunta en `ask_to_close()`; a icona de peche,
Ctrl+F4, *Pechar todo* e saír pasan por eles.

## Teclas

As teclas do escritorio actúan sobre a xanela activa:

| Tecla | Que fai |
|---|---|
| Ctrl+F5 | Tamaño e posición: as frechas moven, Shift+frechas cambian o tamaño, Enter conserva, Esc desfai |
| Alt+Z | Amplía, ou volve atrás |
| F9, Shift+F9 | A xanela seguinte ou a anterior |
| Ctrl+F4 | Pecha |
| Alt+0 | A lista de xanelas ([WindowManagerDialog](window-manager-dialog.md)) |
| Alt+Shift+F1 .. F9 | A xanela dese número |

Arrastrar o título móvea, arrastrar o tirador redimensiónaa, un clic en `[■]` péchaa.

## Vexa tamén

- [`Window` na referencia da biblioteca](../../../reference/navml/widgets/window/window.md#window)
- [Desktop](desktop.md), [WindowStrip](window-strip.md), [WindowManagerDialog](window-manager-dialog.md)
- [Xanelas e menús](../10-windows-and-menus.md)
