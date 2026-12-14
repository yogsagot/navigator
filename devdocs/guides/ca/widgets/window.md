<!-- source: 7ab097e11283 -->
# Window

Una finestra amb marc sobre un [Desktop](desktop.md) que l'usuari pot arrossegar, redimensionar, ampliar i tancar: el
`TWindow` de Turbo Vision. Les finestres se superposen; la de dalt de tot és l'activa i té el teclat.

![Una finestra titulada «Bookmarks» que conté una llista](../../en/widgets/shots/window.svg)

## En marcatge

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

El rectangle és estat: arrossegar, redimensionar i ampliar assignen `x`, `y`, `width` i `height`, de manera que cal
donar-los valors inicials amb `=`, mai amb una vinculació.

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

Una finestra es mostra obrint-la en un escriptori, que la numera, la posa a dalt de tot i li dona el teclat:

```python
from navml.widgets import Desktop, Window

desktop = Desktop()
notes = desktop.open(Window(title="Notes", x=2, y=1, width=30, height=10))
notes.move_to(4, 2)       # kept on the desktop
notes.resize_to(36, 12)   # kept above min_width and min_height
notes.toggle_zoom()       # fill the desktop, or go back
notes.close()             # off the desktop; the next one is activated
```

## Propietats

| Propietat | Per defecte | Què és |
|---|---|---|
| `title` | `""` | Es mostra centrat a la vora superior. |
| `number` | `0` | El seu lloc a Win+1 .. Win+9 i a la franja de finestres; l'hi dona l'escriptori. |
| `closable` | `True` | Si es pinta la icona `[■]` i la tanca. |
| `zoomable` | `True` | Si es pinta la icona `[↑]` i un doble clic sobre el títol l'amplia. |
| `resizable` | `True` | Si la cantonada inferior dreta és una nansa per redimensionar. |
| `tileable` | `True` | Si *Finestra > Mosaic* i *Cascada* la col·loquen. |
| `min_width`, `min_height` | `16`, `6` | El mínim al qual la pot reduir un redimensionament. |
| `zoomed` | `False` | Omple tot l'escriptori; es commuta amb `toggle_zoom()`, mai es vincula. |
| `first_focus` | `None` | El control al qual va el teclat cada vegada que esdevé activa. |
| `local_menu` | `None` | El menú que hi obren un clic amb el botó dret o Shift+F10; vegeu [ContextMenu](context-menu.md). |
| `help_topic` | `""` | El que mostra F1 mentre és activa. |

Una finestra que té alguna cosa a perdre retorna `True` des de `must_ask()` i pregunta a `ask_to_close()`; la icona de
tancament, Ctrl+F4, *Tanca-ho tot* i sortir de l'aplicació hi passen.

## Tecles

Les tecles de l'escriptori actuen sobre la finestra activa:

| Tecla | Què fa |
|---|---|
| Ctrl+F5 | Mida i posició: les fletxes la mouen, Shift+fletxes en canvien la mida, Enter ho conserva, Esc ho desfà |
| Alt+Z | Amplia, o torna enrere |
| F9, Shift+F9 | La finestra següent o l'anterior |
| Ctrl+F4 | Tanca |
| Alt+0 | La llista de finestres ([WindowManagerDialog](window-manager-dialog.md)) |
| Alt+Shift+F1 .. F9 | La finestra d'aquest número |

Arrossegar el títol la mou, arrossegar la nansa la redimensiona, i un clic sobre `[■]` la tanca.

## Vegeu també

- [`Window` a la referència de la biblioteca](../../../reference/navml/widgets/window/window.md#window)
- [Desktop](desktop.md), [WindowStrip](window-strip.md), [WindowManagerDialog](window-manager-dialog.md)
- [Finestres i menús](../10-windows-and-menus.md)
